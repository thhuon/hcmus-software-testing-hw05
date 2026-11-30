#!/usr/bin/env python3
"""Analysis of the four JMeter runs (Load, Stress, Spike, Soak) of the EShop backend.

Standard library only. Run from the folder that contains results/ and resources/:
    python3 output/analyze.py > output/analysis_results.txt

Conventions used everywhere (also stated in output/ai_analysis.md):
  * Response time = the `elapsed` column of the .jtl (ms, from just before the request
    is sent until the last byte of the response is received; includes connect time).
  * Rows kept: labels "01 ..." to "07 ..." only. The setUp rows ("00 setUp ...") are
    excluded from every statistic. No other row is dropped (there are no failed rows).
  * `timeStamp` is the sample START time (JMeter sets it to the start time whatever
    sampleresult.timestamp.start is); sample end = timeStamp + elapsed.
  * Percentiles: nearest-rank method, value at rank ceil(p/100 * n) of the ascending
    sorted elapsed values (1-based). No interpolation.
  * Throughput of a whole run (and of each label in that run) = number of samples /
    (last sample end - first sample start) over the 01-07 rows of that run, in
    requests per second. The same window is used for every label of a run, so the
    per-label throughputs add up to the total.
  * Time windows (phases, bins) select samples by START time; window throughput =
    samples started in the window / window length.
"""
import csv, math, glob, datetime, statistics, collections, os, sys

TZ = datetime.timezone(datetime.timedelta(hours=7))
LABELS = ['01 Forgot password', '02 Reset password', '03 Login', '04 Search products',
          '05 Product detail', '06 Add to cart', '07 Checkout']
RUNS = {
    'Load': 'results/load/23120046_Load_20261129.jtl',
    'Stress': 'results/stress/23120046_Stress_20261130.jtl',
    'Spike': 'results/spike/23120046_Spike_20261130.jtl',
    'Soak': 'results/soak/23120046_Soak_20261130.jtl',
}


def fmt_ts(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, TZ).strftime('%H:%M:%S.%f')[:-3]


def pct(sorted_vals, p):
    """Nearest-rank percentile on an ascending list."""
    if not sorted_vals:
        return float('nan')
    k = max(1, math.ceil(p / 100 * len(sorted_vals)))
    return sorted_vals[k - 1]


def load(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            rows.append({
                'ts': int(r['timeStamp']), 'el': int(r['elapsed']), 'label': r['label'],
                'code': r['responseCode'], 'ok': r['success'] == 'true',
                'fail': r['failureMessage'], 'thread': r['threadName'],
                'grp': int(r['grpThreads']), 'all': int(r['allThreads']),
                'lat': int(r['Latency']), 'conn': int(r['Connect']),
                'bytes': int(r['bytes']),
            })
    return rows


def summarize(samples, window_s):
    els = sorted(s['el'] for s in samples)
    n = len(els)
    errs = [s for s in samples if not s['ok']]
    return {
        'n': n, 'err': len(errs), 'err_pct': 100 * len(errs) / n if n else float('nan'),
        'mean': statistics.fmean(els) if n else float('nan'),
        'min': els[0] if n else float('nan'),
        'p50': pct(els, 50), 'p90': pct(els, 90), 'p95': pct(els, 95), 'p99': pct(els, 99),
        'max': els[-1] if n else float('nan'),
        'tput': n / window_s if window_s > 0 else float('nan'),
        'errs': collections.Counter((s['code'], s['fail']) for s in errs),
    }


HDR = '| Label | Samples | Errors | Error % | Mean (ms) | p50 (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) | Throughput (req/s) |'
SEP = '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'


def row(name, s):
    return (f"| {name} | {s['n']} | {s['err']} | {s['err_pct']:.2f} | {s['mean']:.1f} | {s['p50']} | "
            f"{s['p90']} | {s['p95']} | {s['p99']} | {s['max']} | {s['tput']:.2f} |")


def table(samples, window_s, title=None):
    out = []
    if title:
        out.append(f'\n{title}\n')
    out += [HDR, SEP]
    for lab in LABELS:
        ss = [s for s in samples if s['label'] == lab]
        if ss:
            out.append(row(lab, summarize(ss, window_s)))
    out.append(row('**TOTAL**', summarize(samples, window_s)))
    return '\n'.join(out)


def window(samples, t_from, t_to):
    return [s for s in samples if t_from <= s['ts'] < t_to]


def binned(samples, t0, t_end, bin_s, labels=None, extra=None):
    """Per-bin throughput, mean, p95, max, errors, max allThreads, per-label p95."""
    out = ['| t from start (s) | Clock | Active threads (max) | Samples | Throughput (req/s) | Errors | Mean (ms) | p95 (ms) | Max (ms) |'
           + ''.join(f' p95 {l[:2]} (ms) |' for l in (labels or [])),
           '|---:|---|---:|---:|---:|---:|---:|---:|---:|' + '---:|' * len(labels or [])]
    t = t0
    while t < t_end:
        ss = window(samples, t, t + bin_s * 1000)
        if ss:
            s = summarize(ss, bin_s)
            line = (f"| {int((t - t0) / 1000)}–{int((t - t0) / 1000) + bin_s} | {fmt_ts(t)[:8]} | {max(x['all'] for x in ss)} | "
                    f"{s['n']} | {s['tput']:.1f} | {s['err']} | {s['mean']:.1f} | {s['p95']} | {s['max']} |")
            for l in (labels or []):
                ls = sorted(x['el'] for x in ss if x['label'] == l)
                line += f" {pct(ls, 95)} |"
            out.append(line)
        t += bin_s * 1000
    return '\n'.join(out)


def main():
    data = {}
    print('# Raw analysis output (generated by output/analyze.py)\n')
    for run, path in RUNS.items():
        rows = load(path)
        meas = [r for r in rows if r['label'] in LABELS]
        setup = [r for r in rows if r['label'] not in LABELS]
        t_first = min(r['ts'] for r in meas)
        t_last_end = max(r['ts'] + r['el'] for r in meas)
        win = (t_last_end - t_first) / 1000
        data[run] = (meas, t_first, t_last_end)
        print(f'\n## {run}  ({path})\n')
        print(f'- rows in file: {len(rows)}; setUp rows excluded: {len(setup)} '
              f'({collections.Counter(r["label"] for r in setup)}); measured rows: {len(meas)}')
        print(f'- setUp: first start {fmt_ts(min(r["ts"] for r in setup))}, last end '
              f'{fmt_ts(max(r["ts"] + r["el"] for r in setup))}; setUp elapsed mean '
              f'{statistics.fmean(r["el"] for r in setup):.1f} ms')
        print(f'- measured window: first 01-07 start {fmt_ts(t_first)} → last 01-07 end '
              f'{fmt_ts(t_last_end)} = {win:.3f} s')
        print(f'- response codes (01-07): {collections.Counter(r["code"] for r in meas)}; '
              f'failed samples: {sum(not r["ok"] for r in meas)}')
        print(f'- distinct measured threads: {len(set(r["thread"] for r in meas))}; '
              f'max allThreads: {max(r["all"] for r in meas)}')
        print(f'- Connect > 0 ms in {sum(r["conn"] > 0 for r in meas)} samples; '
              f'mean (elapsed - Latency) = {statistics.fmean(r["el"] - r["lat"] for r in meas):.2f} ms')
        print(table(meas, win, f'### {run} – whole run (all 01–07 rows, window {win:.3f} s)'))
        # errors detail
        errs = collections.Counter((r['label'], r['code'], r['fail']) for r in meas if not r['ok'])
        print('\nErrors detail:', dict(errs) if errs else 'none (every 01–07 sample has success=true and code 200)')
        # last-iteration drop-off: where each thread's last iteration stopped
        cnt = collections.Counter(r['label'] for r in meas)
        print('\nPer-label sample count drop (threads whose last iteration stopped before this label): ' +
              ', '.join(f'{LABELS[i][:2]}→{LABELS[i + 1][:2]}: {cnt[LABELS[i]] - cnt[LABELS[i + 1]]}'
                        for i in range(6)))
        # per-label think-time-free iteration time
        iters = per_thread_iterations(meas)
        print(f'- complete iterations: {len(iters)}; mean sum of 01–07 elapsed per iteration: '
              f'{statistics.fmean(sum(it) for it in iters):.1f} ms')

    run_specific(data)


def per_thread_iterations(meas):
    by_t = collections.defaultdict(list)
    for r in meas:
        by_t[r['thread']].append(r)
    iters = []
    for t, rs in by_t.items():
        rs.sort(key=lambda r: r['ts'])
        cur = []
        for r in rs:
            if r['label'] == LABELS[0]:
                cur = []
            cur.append(r['el'])
            if r['label'] == LABELS[-1] and len(cur) == 7:
                iters.append(cur)
    return iters


def run_specific(data):
    # ---------------- LOAD ----------------
    meas, t0, tend = data['Load']
    print('\n\n## Load – time series and steady state\n')
    print('t0 = first 01 sample start =', fmt_ts(t0), '; ramp-up 50 s; duration 350 s')
    print(binned(meas, t0, tend, 25, LABELS))
    ss = window(meas, t0 + 50_000, t0 + 350_000)
    print(table(ss, 300, '### Load – steady state: samples started 50–350 s after t0 (50 threads), window 300 s'))
    # halves comparison
    h1 = window(meas, t0 + 50_000, t0 + 200_000)
    h2 = window(meas, t0 + 200_000, t0 + 350_000)
    print(table(h1, 150, '### Load – steady state first half (50–200 s)'))
    print(table(h2, 150, '### Load – steady state second half (200–350 s)'))

    # ---------------- STRESS ----------------
    meas, t0, tend = data['Stress']
    print('\n\n## Stress – staircase\n')
    print('t0 = first 01 sample start =', fmt_ts(t0))
    # verify group starts
    grp_first = collections.defaultdict(lambda: 10 ** 18)
    for r in meas:
        g = r['thread'].rsplit(' ', 1)[0]
        grp_first[g] = min(grp_first[g], r['ts'])
    for g, v in sorted(grp_first.items(), key=lambda kv: kv[1]):
        print(f'- group "{g}" first sample at t0+{(v - t0) / 1000:.2f} s')
    print('\nPer step, hold window = [80(k-1)+20, 80k) s, i.e. 60 s with all threads of the step running.\n')
    print('| Step | Threads | Window (s from t0) | Samples | Throughput (req/s) | Δ throughput vs previous step | Errors | Mean (ms) | p90 (ms) | p95 (ms) | p99 (ms) | Max (ms) |')
    print('|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    prev = None
    steps = {}
    for k in range(1, 6):
        a, b = 80 * (k - 1) + 20, 80 * k
        ss = window(meas, t0 + a * 1000, t0 + b * 1000)
        s = summarize(ss, b - a)
        steps[k] = ss
        d = '' if prev is None else f"{100 * (s['tput'] - prev) / prev:+.1f} %"
        print(f"| {k} | {20 * k} | {a}–{b} | {s['n']} | {s['tput']:.1f} | {d} | {s['err']} | {s['mean']:.1f} | {s['p90']} | {s['p95']} | {s['p99']} | {s['max']} |")
        prev = s['tput']
    for k in range(1, 6):
        print(table(steps[k], 60, f'### Stress step {k} ({20 * k} threads), hold window per label'))
    print('\n### Stress – 10 s bins\n')
    print(binned(meas, t0, tend, 10, LABELS))
    # Little's law check: N = X * (R + Z)
    print('\nLittle-law check per step (N_est = X_iter * (sum R + Z), Z = mean think per iteration 490 ms):')
    for k in range(1, 6):
        ss = steps[k]
        X = sum(1 for r in ss if r['label'] == LABELS[0]) / 60
        R = sum(statistics.fmean(r['el'] for r in ss if r['label'] == l) for l in LABELS) / 1000
        print(f'  step {k}: iterations/s = {X:.2f}, sum of mean RT per iteration = {R * 1000:.1f} ms, N_est = {X * (R + 0.49):.1f} (configured {20 * k})')

    # ---------------- SPIKE ----------------
    meas, t0, tend = data['Spike']
    print('\n\n## Spike\n')
    print('t0 = first 01 sample start =', fmt_ts(t0))
    grp_first = collections.defaultdict(lambda: 10 ** 18)
    grp_last = collections.defaultdict(int)
    for r in meas:
        g = r['thread'].rsplit(' ', 1)[0]
        grp_first[g] = min(grp_first[g], r['ts'])
        grp_last[g] = max(grp_last[g], r['ts'] + r['el'])
    for g in grp_first:
        print(f'- group "{g}": first start t0+{(grp_first[g] - t0) / 1000:.2f} s, last end t0+{(grp_last[g] - t0) / 1000:.2f} s')
    burst_first = min(v for g, v in grp_first.items() if 'burst' in g)
    burst_last = max(v for g, v in grp_last.items() if 'burst' in g)
    phases = [('pre-burst (5 threads, after ramp-up)', 10, 60), ('burst (100 threads)', 60, 90),
              ('post-burst 90–120 s', 90, 120), ('post-burst 120–270 s', 120, 270)]
    for name, a, b in phases:
        print(table(window(meas, t0 + a * 1000, t0 + b * 1000), b - a, f'### Spike – {name}: samples started {a}–{b} s'))
    # base-group-only during the burst (same 5 users)
    base = [r for r in meas if 'base' in r['thread']]
    print(table(window(base, t0 + 60_000, t0 + 90_000), 30, '### Spike – base-group threads only, 60–90 s'))
    print('\n### Spike – 5 s bins\n')
    print(binned(meas, t0, tend, 5, LABELS))
    # recovery
    pre = window(meas, t0 + 10_000, t0 + 60_000)
    pre_s = summarize(pre, 50)
    print(f"\nBaseline (10–60 s): mean {pre_s['mean']:.1f} ms, p95 {pre_s['p95']} ms, throughput {pre_s['tput']:.1f} req/s")
    # 5-s bin baseline variability
    pre_bins = []
    for a in range(10, 60, 5):
        s = summarize(window(meas, t0 + a * 1000, t0 + (a + 5) * 1000), 5)
        pre_bins.append(s)
    print('baseline 5-s bins p95 range: %d–%d ms, mean range %.1f–%.1f ms, tput range %.1f–%.1f req/s' % (
        min(s['p95'] for s in pre_bins), max(s['p95'] for s in pre_bins),
        min(s['mean'] for s in pre_bins), max(s['mean'] for s in pre_bins),
        min(s['tput'] for s in pre_bins), max(s['tput'] for s in pre_bins)))
    print('Recovery search: first 5-s bin from 60 s on, after which every 5-s bin to 270 s has mean and p95 '
          '<= 1.2 x the max baseline-bin value and throughput >= 0.8 x min baseline-bin value')
    lim_p95 = 1.2 * max(s['p95'] for s in pre_bins)
    lim_mean = 1.2 * max(s['mean'] for s in pre_bins)
    lim_tput = 0.8 * min(s['tput'] for s in pre_bins)
    flags = []
    for a in range(60, 270, 5):
        s = summarize(window(meas, t0 + a * 1000, t0 + (a + 5) * 1000), 5)
        okb = s['n'] > 0 and s['p95'] <= lim_p95 and s['mean'] <= lim_mean and s['tput'] >= lim_tput
        flags.append((a, okb, s))
    for i, (a, okb, s) in enumerate(flags):
        if all(f[1] for f in flags[i:]):
            print(f'  -> recovered from bin starting t0+{a} s ({fmt_ts(t0 + a * 1000)}), '
                  f'bin mean {s["mean"]:.1f} ms, p95 {s["p95"]} ms, tput {s["tput"]:.1f} req/s; '
                  f'limits: p95 <= {lim_p95:.0f} ms, mean <= {lim_mean:.1f} ms, tput >= {lim_tput:.1f} req/s')
            break
    print('  bins failing the tolerance after 60 s:', [(a, round(s['mean'], 1), s['p95'], round(s['tput'], 1)) for a, okb, s in flags if not okb])
    # 1-s view around end of burst
    print('\n### Spike – 1 s bins 55–110 s\n')
    print(binned(window(meas, t0 + 55_000, t0 + 110_000), t0 + 55_000, t0 + 110_000, 1))

    # ---------------- SOAK ----------------
    meas, t0, tend = data['Soak']
    print('\n\n## Soak\n')
    print('t0 = first 01 sample start =', fmt_ts(t0), '; run end (last sample end) =', fmt_ts(tend))
    print(binned(meas, t0, tend, 60, LABELS))
    ss = window(meas, t0 + 20_000, t0 + 900_000)
    print(table(ss, 880, '### Soak – steady state: samples started 20–900 s (20 threads), window 880 s'))
    for a, b in [(20, 320), (320, 620), (620, 900)]:
        print(table(window(meas, t0 + a * 1000, t0 + b * 1000), b - a, f'### Soak – {a}–{b} s'))
    # linear trend of per-minute mean / p95
    xs, ym, yp, yt = [], [], [], []
    for m in range(1, 15):
        w = window(meas, t0 + m * 60_000, t0 + (m + 1) * 60_000)
        s = summarize(w, 60)
        xs.append(m); ym.append(s['mean']); yp.append(s['p95']); yt.append(s['tput'])
    print(f'\nper-minute trend minutes 1–14 (after ramp-up): mean RT slope {linreg(xs, ym)[0]:+.3f} ms/min, '
          f'p95 slope {linreg(xs, yp)[0]:+.3f} ms/min, throughput slope {linreg(xs, yt)[0]:+.3f} req/s per min')
    soak_resources(t0, tend, meas)


def linreg(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res / ss_tot if ss_tot else float('nan')
    return b, a, r2


def soak_resources(t0, tend, meas):
    res = []
    with open('resources/soak_resources.csv', newline='') as fh:
        for r in csv.DictReader(fh):
            t = datetime.datetime.fromisoformat(r['timestamp']).timestamp() * 1000
            res.append((t, float(r['cpu_percent']), int(r['rss_kb']), int(r['vsz_kb']), float(r['mem_percent']), r['pid']))
    print('\n### Soak – resources/soak_resources.csv\n')
    print(f'- rows {len(res)}, pids {set(r[5] for r in res)}, from {fmt_ts(res[0][0])} to {fmt_ts(res[-1][0])}')
    gaps = [(res[i][0] - res[i - 1][0]) / 1000 for i in range(1, len(res))]
    print(f'- sampling interval: min {min(gaps)} s, max {max(gaps)} s, count of gaps != 1 s: {sum(g != 1 for g in gaps)}')
    before = [r for r in res if r[0] < t0]
    during = [r for r in res if t0 <= r[0] <= tend]
    after = [r for r in res if r[0] > tend]
    for name, part in [('before run', before), ('during run', during), ('after run', after)]:
        if not part:
            continue
        cpu = sorted(r[1] for r in part)
        rss = [r[2] / 1024 for r in part]
        print(f'- {name}: {len(part)} rows, {fmt_ts(part[0][0])}–{fmt_ts(part[-1][0])}; CPU %: mean {statistics.fmean(cpu):.1f}, '
              f'p50 {pct(cpu, 50)}, p95 {pct(cpu, 95)}, max {cpu[-1]}; RSS MB: first {rss[0]:.1f}, min {min(rss):.1f}, '
              f'max {max(rss):.1f}, last {rss[-1]:.1f}; VSZ MB max {max(r[3] for r in part) / 1024:.1f}; mem% max {max(r[4] for r in part)}')
    # per-minute
    print('\n| Minute from t0 | CPU % mean | CPU % max | RSS MB mean | RSS MB max | Requests/s (jtl) |')
    print('|---:|---:|---:|---:|---:|---:|')
    for m in range(0, 16):
        a, b = t0 + m * 60_000, t0 + (m + 1) * 60_000
        part = [r for r in res if a <= r[0] < b]
        if not part:
            continue
        n = sum(1 for s in meas if a <= s['ts'] < b)
        print(f'| {m}–{m + 1} | {statistics.fmean(r[1] for r in part):.1f} | {max(r[1] for r in part):.1f} | '
              f'{statistics.fmean(r[2] for r in part) / 1024:.1f} | {max(r[2] for r in part) / 1024:.1f} | {n / ((min(b, tend) - a) / 1000):.1f} |')
    # trend of RSS (MB/min) during steady state
    st = [r for r in res if t0 + 20_000 <= r[0] <= tend]
    xs = [(r[0] - t0) / 60000 for r in st]
    ys = [r[2] / 1024 for r in st]
    b, a, r2 = linreg(xs, ys)
    print(f'\nRSS linear fit over 20 s..end ({len(st)} points): slope {b:+.3f} MB/min, intercept {a:.1f} MB, R² {r2:.3f}')
    for lo, hi in [(20, 320), (320, 620), (620, 900)]:
        st2 = [r for r in res if t0 + lo * 1000 <= r[0] < t0 + hi * 1000]
        b2, a2, r22 = linreg([(r[0] - t0) / 60000 for r in st2], [r[2] / 1024 for r in st2])
        print(f'  window {lo}–{hi} s: slope {b2:+.3f} MB/min (R² {r22:.3f}), RSS mean {statistics.fmean(r[2] for r in st2) / 1024:.1f} MB')
    xs_c = [(r[0] - t0) / 60000 for r in st]
    b, a, r2 = linreg(xs_c, [r[1] for r in st])
    print(f'CPU linear fit over 20 s..end: slope {b:+.3f} %-points/min, R² {r2:.3f}')
    # CPU per request
    reqs = sum(1 for s in meas if t0 + 20_000 <= s['ts'] <= tend)
    cpu_mean = statistics.fmean(r[1] for r in st)
    dur = (tend - t0 - 20_000) / 1000
    print(f'CPU cost: mean {cpu_mean:.1f} % of one core at {reqs / dur:.1f} req/s → {cpu_mean / 100 * 1000 / (reqs / dur):.2f} ms CPU per request')


if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
    main()
