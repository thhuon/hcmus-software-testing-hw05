#!/usr/bin/env python3
"""Analyse the Load run: per-label and total p90/p95/p99, error rate, throughput,
time-window series and backend CPU / memory. Standard library only.

Usage: python3 output/analyse.py   (run from the ai-analysis folder)
"""
import csv, math, statistics, collections, datetime as dt, sys, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JTL = os.path.join(BASE, "results", "23120046_ReadHeavy_Load_20261201.jtl")
RES = os.path.join(BASE, "resources", "resources.csv")
TZ = dt.timezone(dt.timedelta(hours=7))

def pct_legacy(sorted_vals, p):
    """Apache Commons Math Percentile, LEGACY estimation (what JMeter's
    dashboard / Aggregate Report use): pos = p/100*(n+1), linear interpolation."""
    n = len(sorted_vals)
    if n == 0: return float("nan")
    pos = p / 100.0 * (n + 1)
    if pos < 1: return float(sorted_vals[0])
    if pos >= n: return float(sorted_vals[-1])
    lo = math.floor(pos); d = pos - lo
    return sorted_vals[lo - 1] + d * (sorted_vals[lo] - sorted_vals[lo - 1])

def pct_nearest(sorted_vals, p):
    """Nearest-rank: smallest value with at least p % of samples <= it."""
    n = len(sorted_vals)
    return float(sorted_vals[max(1, math.ceil(p / 100.0 * n)) - 1])

def fmt_ts(ms):
    return dt.datetime.fromtimestamp(ms / 1000, TZ).strftime("%H:%M:%S.%f")[:-3]

rows = list(csv.DictReader(open(JTL, encoding="utf-8")))
for r in rows:
    r["ts"] = int(r["timeStamp"]); r["el"] = int(r["elapsed"]); r["end"] = r["ts"] + r["el"]
    r["ok"] = r["success"] == "true"
    r["lat"] = int(r["Latency"]); r["con"] = int(r["Connect"]); r["thr"] = int(r["allThreads"])

labels = sorted({r["label"] for r in rows})
t0 = min(r["ts"] for r in rows); t1 = max(r["end"] for r in rows)
print(f"Rows: {len(rows)}  labels: {labels}")
print(f"First sample start {fmt_ts(t0)}  last sample end {fmt_ts(t1)}  span {(t1-t0)/1000:.3f} s")

def summary(name, rs, span_from=None, span_to=None):
    el = sorted(r["el"] for r in rs)
    n = len(el); err = sum(1 for r in rs if not r["ok"])
    a = span_from if span_from is not None else min(r["ts"] for r in rs)
    b = span_to if span_to is not None else max(r["end"] for r in rs)
    span = (b - a) / 1000.0
    return dict(name=name, n=n, err=err, err_pct=100.0 * err / n,
                mean=statistics.mean(el), median=pct_legacy(el, 50),
                p90=pct_legacy(el, 90), p95=pct_legacy(el, 95), p99=pct_legacy(el, 99),
                p95_nr=pct_nearest(el, 95), p99_nr=pct_nearest(el, 99),
                mn=el[0], mx=el[-1], span=span, tput=n / span,
                kb_recv=sum(int(r["bytes"]) for r in rs) / 1024 / span)

def print_table(title, stats):
    print(f"\n== {title} ==")
    print(f"{'label':22} {'n':>5} {'err':>4} {'err%':>6} {'mean':>7} {'p50':>6} {'p90':>6} {'p95':>6} {'p95nr':>6} {'p99':>7} {'p99nr':>6} {'min':>4} {'max':>5} {'span_s':>8} {'req/s':>7} {'KB/s':>6}")
    for s in stats:
        print(f"{s['name']:22} {s['n']:5d} {s['err']:4d} {s['err_pct']:6.2f} {s['mean']:7.2f} {s['median']:6.1f} {s['p90']:6.1f} {s['p95']:6.1f} {s['p95_nr']:6.0f} {s['p99']:7.2f} {s['p99_nr']:6.0f} {s['mn']:4d} {s['mx']:5d} {s['span']:8.3f} {s['tput']:7.3f} {s['kb_recv']:6.2f}")

# 1) Whole run, JMeter-dashboard style: per label its own first start .. last end; total = all rows
by = {l: [r for r in rows if r["label"] == l] for l in labels}
print_table("Whole run (each label: own first start..last end; total: first start..last end)",
            [summary(l, by[l]) for l in labels] + [summary("TOTAL", rows)])
# same, all labels over the common run span
print_table("Whole run, every label over the common span",
            [summary(l, by[l], t0, t1) for l in labels] + [summary("TOTAL", rows, t0, t1)])

# 2) Steady state: from the first sample with allThreads == 50 to the end of the run
full = min(r["ts"] for r in rows if r["thr"] == max(x["thr"] for x in rows))
ss = [r for r in rows if r["ts"] >= full]
end_ss = max(r["end"] for r in ss)
print(f"\nSteady state starts at {fmt_ts(full)} (first sample with allThreads={max(r['thr'] for r in rows)}), "
      f"{(full-t0)/1000:.1f} s after the first sample")
print_table("Steady state (start of 50 threads .. last end)",
            [summary(l, [r for r in ss if r['label']==l], full, end_ss) for l in labels] + [summary("TOTAL", ss, full, end_ss)])

# 3) Window series (5 s, aligned to t0)
W = 5000
win = collections.defaultdict(list)
for r in rows: win[(r["ts"] - t0) // W].append(r)
print("\n== 5 s windows (bucket by sample start) ==")
print(f"{'win':>4} {'t_s':>6} {'thr':>4} {'n':>4} {'req/s':>6} {'mean':>6} {'p95':>6} {'max':>5} {'err':>3}")
for k in sorted(win):
    rs = win[k]; el = sorted(r["el"] for r in rs)
    print(f"{k:4d} {k*5:6d} {max(r['thr'] for r in rs):4d} {len(rs):4d} {len(rs)/5:6.1f} {statistics.mean(el):6.2f} {pct_legacy(el,95):6.1f} {el[-1]:5d} {sum(1 for r in rs if not r['ok']):3d}")

# 4) Slow samples, connect time, latency vs elapsed, response sizes
print("\n== Slowest 15 samples ==")
for r in sorted(rows, key=lambda r: -r["el"])[:15]:
    print(f"{fmt_ts(r['ts'])} +{(r['ts']-t0)/1000:7.2f}s {r['label']:18} el={r['el']:4d} lat={r['lat']:4d} con={r['con']:3d} thr={r['thr']:2d} {r['threadName'][-6:]} {r['URL']}")
for l in labels:
    rs = by[l]
    print(f"\n{l}: connect>0 in {sum(1 for r in rs if r['con']>0)} rows; elapsed-latency max {max(r['el']-r['lat'] for r in rs)} ms; "
          f"bytes min/max {min(int(r['bytes']) for r in rs)}/{max(int(r['bytes']) for r in rs)}")
    hist = collections.Counter(min(r["el"], 20) for r in rs)
    print("  elapsed histogram (ms, 20 = >=20):", dict(sorted(hist.items())))
# first-sample (cold start) effect
print("\n== First 10 samples ==")
for r in rows[:10]:
    print(f"+{(r['ts']-t0)/1000:6.2f}s {r['label']:18} el={r['el']} con={r['con']} thr={r['thr']}")
# per search keyword
print("\n== 01 Search products by URL ==")
g = collections.defaultdict(list)
for r in by["01 Search products"]: g[r["URL"]].append(r["el"])
for u, el in sorted(g.items()):
    el.sort(); print(f"  {u:70} n={len(el):4d} mean={statistics.mean(el):5.2f} p95={pct_legacy(el,95):5.1f} max={el[-1]:3d} bytes={collections.Counter(int(r['bytes']) for r in by['01 Search products'] if r['URL']==u).most_common(1)[0][0]}")
print("\n== 02 Product detail by URL ==")
g = collections.defaultdict(list)
for r in by["02 Product detail"]: g[r["URL"]].append(r["el"])
for u, el in sorted(g.items()):
    el.sort(); print(f"  {u:50} n={len(el):4d} mean={statistics.mean(el):5.2f} p95={pct_legacy(el,95):5.1f} max={el[-1]:3d}")

# iterations: count searches without a following detail
threads = collections.defaultdict(list)
for r in rows: threads[r["threadName"]].append(r)
print(f"\nThreads seen: {len(threads)}; samples per thread min/max: "
      f"{min(len(v) for v in threads.values())}/{max(len(v) for v in threads.values())}")

# 5) Resources
res = list(csv.DictReader(open(RES)))
for x in res:
    x["t"] = dt.datetime.fromisoformat(x["timestamp"]).timestamp() * 1000
    x["cpu"] = float(x["cpu_percent"]); x["rss"] = int(x["rss_kb"])
during = [x for x in res if t0 - 1000 <= x["t"] <= t1 + 1000]
print(f"\n== Resources: {len(res)} rows, {res[0]['timestamp']} .. {res[-1]['timestamp']}; {len(during)} rows during the run ==")
cpus = sorted(x["cpu"] for x in during)
print(f"CPU during run: mean {statistics.mean(cpus):.2f} %  p95 {pct_legacy(cpus,95):.2f} %  max {cpus[-1]:.2f} %  (of one core)")
ssr = [x for x in during if x["t"] >= full]
print(f"CPU steady state: mean {statistics.mean(x['cpu'] for x in ssr):.2f} %  max {max(x['cpu'] for x in ssr):.2f} %")
print(f"RSS: before {res[0]['rss']/1024:.1f} MiB, first in run {during[0]['rss']/1024:.1f} MiB, "
      f"max {max(x['rss'] for x in res)/1024:.1f} MiB, last {res[-1]['rss']/1024:.1f} MiB")
pids = {x["pid"] for x in res}; print("PIDs:", pids)
# RSS trend in steady state: linear regression slope
xs = [(x["t"] - full) / 1000 for x in ssr]; ys = [x["rss"] / 1024 for x in ssr]
mx, my = statistics.mean(xs), statistics.mean(ys)
slope = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
print(f"RSS slope in steady state: {slope*60:.3f} MiB/min over {xs[-1]-xs[0]:.0f} s")
print("\nRSS / CPU every 15 s:")
for x in res[::15]:
    print(f"  {x['timestamp'][11:19]}  cpu {x['cpu']:6.2f} %  rss {x['rss']/1024:6.1f} MiB  vsz {int(x['vsz_kb'])/1024:7.1f} MiB")
