#!/usr/bin/env python3
"""Checks of the AI analysis that jtl_stats.py cannot compute (misreading hunt, analysis/ai_analysis_review.md §2).

Run from the week05 folder: python3 analysis/review_checks.py
Two check-run logs are used besides the official ones: results/checks/spike_base_only_control.jtl (base-only control
run of the Spike plan review, spike.md §4.1) and results/checks/soak_load_level_probe.jtl (load-level probe of the
Soak plan review, soak.md §4.1); they are skipped if absent.
"""
import bisect
import csv
import math
import os
import statistics as st

WRITES = ('01', '02', '07')          # labels whose handler waits for an SQLite write commit
WRITE_REQ = ('01', '02', '03', '07')  # the AI's "write requests" (03 = fire-and-forget UPDATE)


def load(path):
    return [r for r in csv.DictReader(open(path)) if not r['label'].startswith('00 ')]


def t0(rows):
    return min(int(r['timeStamp']) for r in rows)


def nearest_rank(values, p):
    v = sorted(values)
    return v[max(0, math.ceil(p / 100 * len(v)) - 1)]


def in_window(rows, start, a, b):
    return [r for r in rows if a * 1000 <= int(r['timeStamp']) - start < b * 1000]


stress = load('results/stress/23120046_Stress_20261130.jtl')
spike = load('results/spike/23120046_Spike_20261130.jtl')
s0, p0 = t0(stress), t0(spike)

print('1. Stress step 5 (340-400 s), 06 Add to cart, p99:')
v = [int(r['elapsed']) for r in in_window(stress, s0, 340, 400) if r['label'][:2] == '06']
print(f'   n = {len(v)}, nearest-rank (the AI method) = {nearest_rank(v, 99)} ms'
      ' (jtl_stats.py / JMeter dashboard method: see the --from 340 --to 400 table)')

print('2. Stress step 5, 04 Search products, writes (01/02/07) in flight at the sample start:')
ev = sorted([(int(r['timeStamp']), 1) for r in stress if r['label'][:2] in WRITES]
            + [(int(r['timeStamp']) + int(r['elapsed']), -1) for r in stress if r['label'][:2] in WRITES])
times, cum, c = [e[0] for e in ev], [], 0
for e in ev:
    c += e[1]
    cum.append(c)


def inflight(t):
    i = bisect.bisect_right(times, t) - 1
    return cum[i] if i >= 0 else 0


s4 = [r for r in in_window(stress, s0, 340, 400) if r['label'][:2] == '04']
zero = [int(r['elapsed']) for r in s4 if inflight(int(r['timeStamp']) - 0.5) == 0]
lt10 = [int(r['elapsed']) for r in s4 if inflight(int(r['timeStamp']) - 0.5) < 10]
print(f'   n = {len(s4)}; exactly 0 in flight: {len(zero)} (p50 {st.median(zero)} ms);'
      f' 0-9 in flight (the AI script bucket "0"): {len(lt10)} (p50 {st.median(lt10)} ms)')

print('3. Write requests (01/02/03/07) before the fast-to-slow change, and in runs without it:')
for name, path, cut in [('Stress official', 'results/stress/23120046_Stress_20261130.jtl', 76),
                        ('Soak official', 'results/soak/23120046_Soak_20261130.jtl', 76),
                        ('Soak review probe, 20 threads 300 s', 'results/checks/soak_load_level_probe.jtl', 103),
                        ('Spike review control, 5 threads 270 s, no change', 'results/checks/spike_base_only_control.jtl', None)]:
    if not os.path.exists(path):
        print(f'   {name}: {path} absent, skipped')
        continue
    rows = load(path)
    start = t0(rows)
    sel = rows if cut is None else in_window(rows, start, 0, cut)
    w = sum(1 for r in sel if r['label'][:2] in WRITE_REQ)
    span = 'whole run' if cut is None else f'before {cut} s'
    print(f'   {name}: {span}: {len(sel)} samples, {w} write requests')

print('4. Spike burst 60-90 s, base threads only vs all threads (nearest-rank p95):')
for name, keep in [('all', lambda r: True), ('base only', lambda r: 'base' in r['threadName'])]:
    v = [int(r['elapsed']) for r in in_window(spike, p0, 60, 90) if keep(r)]
    print(f'   {name}: n = {len(v)}, mean {st.mean(v):.1f} ms, p95 {nearest_rank(v, 95)} ms')

print('5. Soak RSS of the backend, 20:00:33-20:00:50 (evidence/soak/resources.csv):')
rows = [r for r in csv.DictReader(open('evidence/soak/resources.csv'))
        if '2026-11-30T20:00:33' <= r['timestamp'] <= '2026-11-30T20:00:50']
print('   ' + ' | '.join(f"{r['timestamp'][11:19]} {int(r['rss_kb']) / 1024:.1f} MB" for r in rows))
