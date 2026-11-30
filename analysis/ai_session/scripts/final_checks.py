#!/usr/bin/env python3
"""Soak trend after the regime change (minutes 2-15) and Connect statistics in the Load run."""
import sys, os, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
from analyze import load, RUNS, LABELS, summarize, window, linreg, pct
m = [r for r in load(RUNS['Soak']) if r['label'] in LABELS]; t0 = min(r['ts'] for r in m)
xs, mean, p95, tp = [], [], [], []
for k in range(2, 15):
    s = summarize(window(m, t0 + k * 60000, t0 + (k + 1) * 60000), 60)
    xs.append(k); mean.append(s['mean']); p95.append(s['p95']); tp.append(s['tput'])
for name, ys in [('mean ms', mean), ('p95 ms', p95), ('throughput req/s', tp)]:
    b, a, r2 = linreg(xs, ys)
    print(f'Soak minutes 2-15 {name}: min {min(ys):.1f} max {max(ys):.1f} slope {b:+.3f}/min R² {r2:.3f}')
l = [r for r in load(RUNS['Load']) if r['label'] in LABELS]
c = sorted(r['conn'] for r in l if r['conn'] > 0)
print(f'Load: {len(c)} of {len(l)} samples opened a new TCP connection; Connect p50 {pct(c,50)} ms, max {c[-1]} ms')
