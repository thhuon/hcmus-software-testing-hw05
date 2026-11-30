#!/usr/bin/env python3
"""Do reads wait behind in-flight writes? For each sample in Stress step 5 (340-400 s) and
Soak after onset (120-900 s), count write-label samples (01/02/07) in flight at its start,
and report label latency by bucket. Also: how long after the previous sample of the same
thread does each label start, and does 03 follow 02's response by a fixed gap."""
import sys, os, bisect, statistics, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
from analyze import load, RUNS, LABELS, pct
W = {'01 Forgot password', '02 Reset password', '07 Checkout'}
for run, a, b in [('Stress', 340, 400), ('Soak', 120, 900)]:
    m = [r for r in load(RUNS[run]) if r['label'] in LABELS]; t0 = min(r['ts'] for r in m)
    ws = [r for r in m if r['label'] in W]
    events = sorted([(r['ts'], 1) for r in ws] + [(r['ts'] + r['el'], -1) for r in ws])
    times = [e[0] for e in events]; cum = []; c = 0
    for e in events:
        c += e[1]; cum.append(c)
    def inflight(t):
        i = bisect.bisect_right(times, t) - 1
        return cum[i] if i >= 0 else 0
    sel = [r for r in m if t0 + a * 1000 <= r['ts'] < t0 + b * 1000]
    print(f'\n{run} {a}-{b} s: label → median in-flight 01/02/07 at its start; p50/p95 elapsed')
    for lab in LABELS:
        rs = [r for r in sel if r['label'] == lab]
        inf = sorted(inflight(r['ts'] - 0.5) for r in rs)
        els = sorted(r['el'] for r in rs)
        print(f'  {lab:22s} in-flight writes p50 {pct(inf,50)}  |  elapsed p50 {pct(els,50)} p95 {pct(els,95)}')
    # 04 latency vs in-flight
    rs = [r for r in sel if r['label'] == '04 Search products']
    bk = collections.defaultdict(list)
    for r in rs:
        bk[min(inflight(r['ts'] - 0.5) // 10 * 10, 90)].append(r['el'])
    print('  04 elapsed p50 by in-flight writes bucket:', {k: (len(v), pct(sorted(v), 50)) for k, v in sorted(bk.items())})
