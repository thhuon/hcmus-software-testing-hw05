#!/usr/bin/env python3
"""Statistics of a JMeter CSV results file (.jtl), computed the way the JMeter HTML dashboard computes them.

Why this script: an AI that reads a .jtl (or its summary) often misreads it (average taken for p95,
setUp samples counted, error rate over the wrong rows, throughput over the wrong time span).
The correct values come from the raw file; this script is the reference for every number in the analysis.

Usage:
  python3 jtl_stats.py RESULTS.jtl [--include REGEX] [--exclude REGEX] [--from SECONDS] [--to SECONDS]
                       [--window SECONDS] [--resources RESOURCES.csv] [--json]

  --include / --exclude  keep / drop sampler labels by regular expression (e.g. --exclude '^00 ' for setUp samples)
  --from / --to          keep only samples that start in [from, to) seconds after the first kept sample start (the
                         same time axis as the --window table), e.g. one step of a stress staircase
  --window               also print throughput, errors and p95 per time window of that many seconds (windows with
                         no sample are listed with 0 req/s; the last window is partial and divided by its real length)
  --resources            also summarise a resource CSV with columns timestamp, cpu_percent, rss_kb; only its rows
                         inside the kept samples' time span are used (first kept sample start to last kept sample
                         end, or the --from / --to range), so a logger started early or stopped late does not
                         change the figures; the rows left out are counted
  --json                 print JSON instead of Markdown tables

Percentiles: the dashboard uses Apache Commons Math `Percentile` (default estimation): position
p * (n + 1) / 100 in the sorted list, linear interpolation between neighbours, clamped to min / max.
This script uses every sample of a label. The dashboard keeps only the last
`jmeter.reportgenerator.statistic_window` values per label (default 20000; -1 = all, Commons Math
DescriptiveStatistics.INFINITE_WINDOW). A label (or the Total row) with more samples has the same
percentiles in both only when the report was generated with -Jjmeter.reportgenerator.statistic_window=-1;
the script prints a warning for such labels.
Throughput per label: samples / (last sample end - first sample start), as the dashboard's "Transactions/s".
"""
import argparse
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime

DASHBOARD_DEFAULT_WINDOW = 20000  # jmeter.reportgenerator.statistic_window default (JMeter 5.6.3)


def percentile(sorted_values, p):
    """Commons Math default estimation (same as the JMeter dashboard)."""
    n = len(sorted_values)
    if n == 0:
        return None
    pos = p * (n + 1) / 100.0
    if pos < 1:
        return float(sorted_values[0])
    if pos >= n:
        return float(sorted_values[-1])
    lower = int(math.floor(pos))
    frac = pos - lower
    lo, hi = sorted_values[lower - 1], sorted_values[lower]
    return lo + frac * (hi - lo)


def load_rows(path, include, exclude):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            label = r["label"]
            if include and not re.search(include, label):
                continue
            if exclude and re.search(exclude, label):
                continue
            msg = (r.get("failureMessage") or "").strip()
            rows.append({
                "label": label,
                "ts": int(r["timeStamp"]),
                "elapsed": int(r["elapsed"]),
                "latency": int(r.get("Latency") or 0),
                "connect": int(r.get("Connect") or 0),
                "code": r.get("responseCode", ""),
                "ok": r.get("success", "").lower() == "true",
                "msg": msg.splitlines()[0][:120] if msg else "",
                "bytes": int(r.get("bytes") or 0),
                "sent": int(r.get("sentBytes") or 0),
                "threads": int(r.get("allThreads") or 0),
            })
    return rows


def label_stats(rows):
    out = {}
    groups = defaultdict(list)
    for r in rows:
        groups[r["label"]].append(r)
    groups["Total"] = rows
    for label, rs in groups.items():
        if not rs:
            continue
        el = sorted(r["elapsed"] for r in rs)
        start = min(r["ts"] for r in rs)
        end = max(r["ts"] + r["elapsed"] for r in rs)
        span = max((end - start) / 1000.0, 0.001)
        errors = sum(1 for r in rs if not r["ok"])
        out[label] = {
            "samples": len(rs),
            "errors": errors,
            "error_pct": round(100.0 * errors / len(rs), 2),
            "avg_ms": round(sum(el) / len(el), 2),
            "min_ms": el[0],
            "max_ms": el[-1],
            "median_ms": round(percentile(el, 50), 2),
            "p90_ms": round(percentile(el, 90), 2),
            "p95_ms": round(percentile(el, 95), 2),
            "p99_ms": round(percentile(el, 99), 2),
            "avg_latency_ms": round(sum(r["latency"] for r in rs) / len(rs), 2),
            "throughput_per_s": round(len(rs) / span, 2),
            "received_kb_per_s": round(sum(r["bytes"] for r in rs) / 1024.0 / span, 2),
            "sent_kb_per_s": round(sum(r["sent"] for r in rs) / 1024.0 / span, 2),
            "first_start": datetime.fromtimestamp(start / 1000).isoformat(timespec="seconds"),
            "last_end": datetime.fromtimestamp(end / 1000).isoformat(timespec="seconds"),
            "max_threads": max(r["threads"] for r in rs),
        }
    return out


def error_table(rows):
    c = Counter((r["label"], r["code"], r["msg"]) for r in rows if not r["ok"])
    return [{"label": k[0], "code": k[1], "message": k[2], "count": v} for k, v in sorted(c.items())]


def windows(rows, seconds, t0=None, t_stop=None):
    """Samples grouped by start time. Every window from the first to the last sample start is listed,
    also a window in which no sample started (the system stopped answering: req/s 0, p95 and threads
    unknown). The last window ends at the last sample end, so its req/s is divided by its real length,
    not by `seconds`, and it is marked partial."""
    if not rows:
        return []
    w = seconds * 1000
    if t0 is None:
        t0 = min(r["ts"] for r in rows)
    first = (min(r["ts"] for r in rows) - t0) // w
    t_end = t_stop if t_stop is not None else max(r["ts"] + r["elapsed"] for r in rows)
    n = (max(r["ts"] for r in rows) - t0) // w + 1
    buckets = {k: {"samples": 0, "errors": 0, "elapsed": [], "threads": 0} for k in range(first, n)}
    for r in rows:
        b = buckets[(r["ts"] - t0) // w]
        b["samples"] += 1
        b["errors"] += 0 if r["ok"] else 1
        b["elapsed"].append(r["elapsed"])
        b["threads"] = max(b["threads"], r["threads"])
    out = []
    for k, b in sorted(buckets.items()):
        span_ms = max(min(w, t_end - (t0 + k * w)), 1)
        el = sorted(b["elapsed"])
        note = "no sample started" if not b["samples"] else ("partial window" if span_ms < w else "")
        out.append({"from_s": k * seconds, "to_s": round((k * w + span_ms) / 1000.0, 1),
                    "threads": b["threads"] if b["samples"] else None,
                    "req_per_s": round(b["samples"] * 1000.0 / span_ms, 2), "errors": b["errors"],
                    "p95_ms": round(percentile(el, 95), 2) if el else None, "note": note})
    return out


def resources(path, lo_ms=None, hi_ms=None):
    t, cpu, rss = [], [], []
    outside = 0
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            ts = datetime.fromisoformat(r["timestamp"]).timestamp()
            if (lo_ms is not None and ts * 1000 < lo_ms) or (hi_ms is not None and ts * 1000 > hi_ms):
                outside += 1
                continue
            t.append(ts)
            cpu.append(float(r["cpu_percent"]))
            rss.append(int(r["rss_kb"]) / 1024.0)
    if not t:
        return {"samples": 0, "rows_outside_run": outside}
    n = len(t)
    mt, mr = sum(t) / n, sum(rss) / n
    var = sum((x - mt) ** 2 for x in t)
    slope = (sum((x - mt) * (y - mr) for x, y in zip(t, rss)) / var * 60.0) if var else 0.0
    return {"samples": n, "rows_outside_run": outside, "duration_s": round(t[-1] - t[0], 1),
            "cpu_avg_pct": round(sum(cpu) / n, 2), "cpu_max_pct": round(max(cpu), 2),
            "rss_first_mb": round(rss[0], 1), "rss_last_mb": round(rss[-1], 1),
            "rss_max_mb": round(max(rss), 1), "rss_trend_mb_per_min": round(slope, 3)}


def md_table(dicts, cols):
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    for d in dicts:
        lines.append("| " + " | ".join("–" if d.get(c) is None else str(d.get(c)) for c in cols) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jtl")
    ap.add_argument("--include")
    ap.add_argument("--exclude")
    ap.add_argument("--from", dest="from_s", type=float)
    ap.add_argument("--to", dest="to_s", type=float)
    ap.add_argument("--window", type=int)
    ap.add_argument("--resources")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    rows = load_rows(a.jtl, a.include, a.exclude)
    if not rows:
        sys.exit("no samples left after the label filter")
    t0 = min(r["ts"] for r in rows)
    if a.from_s is not None or a.to_s is not None:
        lo = t0 + (a.from_s or 0) * 1000
        hi = t0 + a.to_s * 1000 if a.to_s is not None else float("inf")
        rows = [r for r in rows if lo <= r["ts"] < hi]
        if not rows:
            sys.exit("no samples start in the --from / --to range")
    result = {"file": a.jtl, "filter": {"include": a.include, "exclude": a.exclude,
                                        "from_s": a.from_s, "to_s": a.to_s},
              "labels": label_stats(rows), "errors": error_table(rows)}
    if a.window:
        stop = t0 + a.to_s * 1000 if a.to_s is not None else None
        result["windows"] = windows(rows, a.window, t0, stop)
    if a.resources:
        lo = t0 + (a.from_s or 0) * 1000
        hi = t0 + a.to_s * 1000 if a.to_s is not None else max(r["ts"] + r["elapsed"] for r in rows)
        result["resources"] = resources(a.resources, lo, hi)
    over = sorted(k for k, v in result["labels"].items() if v["samples"] > DASHBOARD_DEFAULT_WINDOW)
    result["over_dashboard_window"] = over
    warning = (f"Labels with more than {DASHBOARD_DEFAULT_WINDOW} samples: {', '.join(over)}. Their percentiles here use "
               "every sample; the dashboard gives the same values only if it was generated with "
               "-Jjmeter.reportgenerator.statistic_window=-1 (default: the last 20000 samples).") if over else ""
    if warning:
        print("WARNING: " + warning, file=sys.stderr)

    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return
    print(f"# Statistics of `{a.jtl}`\n")
    print(f"Label filter: include `{a.include}`, exclude `{a.exclude}`. Percentiles and throughput as in the JMeter dashboard.\n")
    if a.from_s is not None or a.to_s is not None:
        print(f"Time range: samples starting {a.from_s or 0} s to {a.to_s if a.to_s is not None else 'end'} s after the first kept sample start.\n")
    if warning:
        print(f"**Warning:** {warning}\n")
    labels = [dict(label=k, **v) for k, v in sorted(result["labels"].items(), key=lambda kv: (kv[0] == "Total", kv[0]))]
    print(md_table(labels, ["label", "samples", "errors", "error_pct", "avg_ms", "min_ms", "max_ms",
                            "median_ms", "p90_ms", "p95_ms", "p99_ms", "throughput_per_s",
                            "received_kb_per_s", "sent_kb_per_s", "max_threads"]))
    t = result["labels"]["Total"]
    print(f"\nRun: {t['first_start']} – {t['last_end']}\n")
    print("## Errors by label, response code and message\n")
    print(md_table(result["errors"], ["label", "code", "message", "count"]) if result["errors"] else "No failed samples.")
    if a.window:
        print(f"\n## Per {a.window} s window\n")
        print(md_table(result["windows"], ["from_s", "to_s", "threads", "req_per_s", "errors", "p95_ms", "note"]))
    if a.resources:
        print("\n## Resources\n")
        print(md_table([result["resources"]], list(result["resources"].keys())))


if __name__ == "__main__":
    main()
