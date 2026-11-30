#!/usr/bin/env python3
"""Details for the regime change: spike collapse point, write capacity in saturated
windows, elapsed histograms of write labels at low concurrency, RSS after the soak."""
import sys, os, statistics, collections, csv, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
from analyze import load, RUNS, LABELS, fmt_ts, pct

WRITES = {'01 Forgot password', '02 Reset password', '03 Login', '07 Checkout'}
data = {k: [r for r in load(p) if r['label'] in LABELS] for k, p in RUNS.items()}

# 1. Spike: per-second throughput / completed writes 75-90 s, cumulative counts
m = data['Spike']; t0 = min(r['ts'] for r in m)
print('Spike per second (by sample END time): completed requests, completed writes, cumulative writes, cumulative orders')
cum_w = cum_o = 0
ends = sorted(m, key=lambda r: r['ts'] + r['el'])
bysec = collections.defaultdict(lambda: [0, 0, 0])
for r in ends:
    s = int((r['ts'] + r['el'] - t0) / 1000)
    bysec[s][0] += 1
    if r['label'] in WRITES: bysec[s][1] += 1
    if r['label'] == '07 Checkout': bysec[s][2] += 1
for s in range(0, 95):
    cum_w += bysec[s][1]; cum_o += bysec[s][2]
    if s >= 74:
        print(f'  t0+{s:3d}s  done {bysec[s][0]:4d}  writes {bysec[s][1]:4d}  cum writes {cum_w:6d}  cum orders {cum_o:5d}')

# Same for stress and soak around 70-80 s
for run in ['Stress', 'Soak']:
    m = data[run]; t0 = min(r['ts'] for r in m)
    cw = co = 0; bs = collections.defaultdict(lambda: [0, 0, 0])
    for r in m:
        s = int((r['ts'] + r['el'] - t0) / 1000)
        bs[s][0] += 1
        if r['label'] in WRITES: bs[s][1] += 1
        if r['label'] == '07 Checkout': bs[s][2] += 1
    print(f'\n{run} per second (by END time):')
    for s in range(0, 90):
        cw += bs[s][1]; co += bs[s][2]
        if s >= 70:
            print(f'  t0+{s:3d}s  done {bs[s][0]:4d}  writes {bs[s][1]:4d}  cum writes {cw:6d}  cum orders {co:5d}')

# 2. write capacity in saturated windows: completed write requests per second
print('\nWrite requests (01+02+03+07) per second in windows (by start time):')
def wrate(run, a, b):
    m = data[run]; t0 = min(r['ts'] for r in m)
    w = [r for r in m if t0 + a * 1000 <= r['ts'] < t0 + b * 1000]
    nw = sum(1 for r in w if r['label'] in WRITES)
    return nw / (b - a), len(w) / (b - a)
for run, a, b, note in [('Stress', 20, 70, 'step 1 before onset (20 thr)'), ('Stress', 100, 160, 'step 2 (40)'),
                        ('Stress', 180, 240, 'step 3 (60)'), ('Stress', 260, 320, 'step 4 (80)'), ('Stress', 340, 400, 'step 5 (100)'),
                        ('Spike', 61, 82, 'burst before collapse (100)'), ('Spike', 84, 90, 'burst after collapse (100)'),
                        ('Spike', 120, 270, 'post-burst (5)'), ('Spike', 10, 60, 'pre-burst (5)'),
                        ('Soak', 20, 75, 'before onset (20)'), ('Soak', 120, 900, 'after onset (20)'), ('Load', 50, 350, 'steady (50)')]:
    wr, rr = wrate(run, a, b)
    print(f'  {run:6s} {a:3d}-{b:3d}s {note:30s} writes/s {wr:6.1f}  requests/s {rr:6.1f}  → mean time budget per write if serialized {1000 / wr:5.1f} ms')

# 3. histogram of write labels, spike post-burst (5 threads) vs pre-burst
m = data['Spike']; t0 = min(r['ts'] for r in m)
for name, a, b in [('pre-burst 10-60 s', 10, 60), ('post-burst 120-270 s', 120, 270)]:
    for lab in ['02 Reset password', '07 Checkout', '01 Forgot password']:
        c = collections.Counter(min(r['el'], 60) for r in m if r['label'] == lab and t0 + a * 1000 <= r['ts'] < t0 + b * 1000)
        print(f'\nSpike {name} {lab} elapsed histogram (ms:count, 60 = >=60):', dict(sorted(c.items())))

# 4. Latency and connect in slow regime — is time spent before first byte?
m = data['Soak']
print('\nSoak: mean Latency/elapsed', statistics.fmean(r['lat'] for r in m), statistics.fmean(r['el'] for r in m))

# 5. RSS after soak: when does it drop?
res = []
with open('resources/soak_resources.csv') as fh:
    for r in csv.DictReader(fh):
        res.append((r['timestamp'], float(r['cpu_percent']), int(r['rss_kb']) / 1024))
prev = None
print('\nRSS changes >= 1 MB after 20:12:14:')
for ts, cpu, rss in res:
    if ts >= '2026-11-30T20:12:10' and prev is not None and abs(rss - prev) >= 1:
        print('  ', ts, f'{prev:.1f} -> {rss:.1f} MB', 'cpu', cpu)
    prev = rss
print('RSS first-minute ramp:', [(ts[11:19], round(rss, 1)) for ts, cpu, rss in res if '19:57:10' <= ts <= '19:58:40'][::5])
print('RSS 20:05-20:12 every 30 s:', [(ts[11:19], round(rss, 1)) for ts, cpu, rss in res if '20:05:00' <= ts <= '20:12:15'][::30])
print('CPU around onset (19:58:20-19:58:45):', [(ts[17:19], cpu) for ts, cpu, rss in res if '19:58:20' <= ts <= '19:58:45'])
