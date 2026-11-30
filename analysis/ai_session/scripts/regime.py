#!/usr/bin/env python3
"""Locate the fast→slow regime change in each run and count the work done before it.

A 'write' request is one whose handler commits an SQLite write transaction:
01 (UPDATE users), 02 (UPDATE users), 03 (fire-and-forget UPDATE users), 07 (INSERT orders).
Onset = first 1-s bin (by sample start) from which the 10-s rolling median of the per-second
median elapsed of the write labels 01/02/07 stays >= 10 ms (vs ~4 ms in the fast regime)
until the end of the run's measured load."""
import sys, os, statistics, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
from analyze import load, RUNS, LABELS, fmt_ts, pct

WRITES = {'01 Forgot password', '02 Reset password', '03 Login', '07 Checkout'}
W3 = ['01 Forgot password', '02 Reset password', '07 Checkout']
for run, path in RUNS.items():
    meas = [r for r in load(path) if r['label'] in LABELS]
    t0 = min(r['ts'] for r in meas)
    tend = max(r['ts'] for r in meas)
    nsec = int((tend - t0) / 1000) + 1
    per = collections.defaultdict(list)
    for r in meas:
        if r['label'] in W3:
            per[int((r['ts'] - t0) / 1000)].append(r['el'])
    med = [statistics.median(per[s]) if per[s] else None for s in range(nsec)]
    roll = []
    for s in range(nsec):
        w = [m for m in med[max(0, s - 9):s + 1] if m is not None]
        roll.append(statistics.median(w) if w else None)
    onset = None
    for s in range(nsec):
        if all(x is None or x >= 10 for x in roll[s:nsec - 2]) and roll[s] is not None and roll[s] >= 10:
            onset = s; break
    print(f'\n== {run}: t0 {fmt_ts(t0)}')
    if onset is None:
        print('  no sustained regime change (write-label median stays < 10 ms)')
        print('  per-10s write median:', [round(statistics.median([m for m in med[i:i+10] if m is not None]),1) for i in range(0, nsec-10, 10)])
        ws = sum(1 for r in meas if r['label'] in WRITES)
        print(f'  total write requests {ws}, total 07 checkouts (orders inserted) {sum(1 for r in meas if r["label"]=="07 Checkout")}')
        continue
    # back off to the first second of the rolling window that crossed
    first = onset - 9 if onset >= 9 else 0
    # first individual second with median >= 10 within the window
    for s in range(first, onset + 1):
        if med[s] is not None and med[s] >= 10:
            first = s; break
    tt = t0 + first * 1000
    before = [r for r in meas if r['ts'] < tt]
    ws = sum(1 for r in before if r['label'] in WRITES)
    orders = sum(1 for r in before if r['label'] == '07 Checkout')
    th = max(r['all'] for r in meas if tt - 5000 <= r['ts'] < tt + 5000)
    print(f'  first slow second: t0+{first} s ({fmt_ts(tt)}), active threads around it: {th}')
    print(f'  completed before it: {len(before)} requests, {ws} write requests (01+02+03+07), {orders} orders inserted (07)')
    lo = max(0, first - 15); hi = min(nsec, first + 25)
    print('  per-second median elapsed of 01/02/07 (ms) from t0+%d s:' % lo, [med[s] for s in range(lo, hi)])
    fast = [r['el'] for r in meas if r['ts'] < tt and r['label'] in W3 and r['ts'] >= t0 + 10000]
    print(f'  write labels 01/02/07 before onset (from t0+10 s): median {statistics.median(fast)} ms, n={len(fast)}')
    # per label medians before / after (well after) onset
    for lab in LABELS:
        a = sorted(r['el'] for r in meas if lab == r['label'] and t0 + 10000 <= r['ts'] < tt)
        b = sorted(r['el'] for r in meas if lab == r['label'] and r['ts'] >= tt + 30000)
        print(f'   {lab:22s} before: p50 {pct(a,50)} p95 {pct(a,95)} mean {statistics.fmean(a):.1f} | from onset+30 s: p50 {pct(b,50)} p95 {pct(b,95)} mean {statistics.fmean(b):.1f} (n={len(b)})')
