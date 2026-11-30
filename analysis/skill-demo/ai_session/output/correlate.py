#!/usr/bin/env python3
"""Per-second join of JMeter samples with backend CPU / RSS, and reconnects vs idle gap.
Usage: python3 output/correlate.py  (run from the ai-analysis folder)"""
import csv, collections, statistics, datetime as dt, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = list(csv.DictReader(open(os.path.join(BASE, "results", "23120046_ReadHeavy_Load_20261201.jtl"), encoding="utf-8")))
res = list(csv.DictReader(open(os.path.join(BASE, "resources", "resources.csv"))))
cpu = {int(dt.datetime.fromisoformat(x["timestamp"]).timestamp()): (float(x["cpu_percent"]), int(x["rss_kb"])) for x in res}
sec = collections.defaultdict(list)
for r in rows:
    sec[int(r["timeStamp"]) // 1000].append(int(r["elapsed"]))
# pidstat line at second S reports the interval (S-1, S]
print("sec(local)  n  mean_ms  max_ms  cpu%_same  cpu%_next  rss_MiB")
pairs = []
for s in sorted(sec):
    el = sec[s]; c0 = cpu.get(s, (None, 0)); c1 = cpu.get(s + 1, (None, 0))
    pairs.append((statistics.mean(el), c1[0] if c1[0] is not None else 0, len(el)))
    if max(el) >= 10 or (c1[0] or 0) >= 8:
        print(f"{dt.datetime.fromtimestamp(s).strftime('%H:%M:%S')}  {len(el):2d}  {statistics.mean(el):6.2f}  {max(el):5d}  {c0[0]}  {c1[0]}  {c1[1]/1024:.1f}")
# correlation mean elapsed vs cpu (next second)
xs = [p[0] for p in pairs]; ys = [p[1] for p in pairs]
mx, my = statistics.mean(xs), statistics.mean(ys)
cov = sum((a-mx)*(b-my) for a, b in zip(xs, ys)); r = cov / (sum((a-mx)**2 for a in xs) * sum((b-my)**2 for b in ys)) ** 0.5
print(f"\nPearson r (per-second mean elapsed vs backend CPU %): {r:.2f} over {len(pairs)} s")
ns = [p[2] for p in pairs]; mn = statistics.mean(ns)
r2 = sum((a-mx)*(b-mn) for a, b in zip(xs, ns)) / (sum((a-mx)**2 for a in xs) * sum((b-mn)**2 for b in ns)) ** 0.5
print(f"Pearson r (per-second mean elapsed vs requests in that second): {r2:.2f}")
# reconnects vs idle gap on the same thread
th = collections.defaultdict(list)
for x in rows: th[x["threadName"]].append(x)
bins = collections.defaultdict(lambda: [0, 0])
for v in th.values():
    v.sort(key=lambda x: int(x["timeStamp"]))
    for a, b in zip(v, v[1:]):
        gap = (int(b["timeStamp"]) - int(a["timeStamp"]) - int(a["elapsed"])) / 1000
        k = min(int(gap), 9)
        bins[k][0] += 1; bins[k][1] += int(b["Connect"]) > 0
print("\nIdle gap before a sample (s) -> share of samples with Connect > 0 ms")
for k in sorted(bins):
    n, c = bins[k]; print(f"  {k}-{k+1} s: {c}/{n} = {100*c/n:.1f} %")
# elapsed of samples with vs without connect
w = [int(x["elapsed"]) for x in rows if int(x["Connect"]) > 0]; wo = [int(x["elapsed"]) for x in rows if int(x["Connect"]) == 0]
print(f"\nmean elapsed with Connect>0: {statistics.mean(w):.2f} ms (n={len(w)}), with Connect=0: {statistics.mean(wo):.2f} ms (n={len(wo)})")
print(f"mean Connect when >0: {statistics.mean(int(x['Connect']) for x in rows if int(x['Connect'])>0):.2f} ms")
# 5 s windows: mean elapsed vs mean CPU

# Phases (seconds after the first sample start): request rate, mean elapsed, backend CPU and CPU time per request
t0 = min(int(x["timeStamp"]) for x in rows)
print("\nphase_s       n  req/s  mean_ms  cpu%  cpu_ms_per_req   (cpu_ms_per_req = cpu% x 10 ms / req/s)")
for a, b in [(0, 50), (50, 75), (75, 115), (115, 130), (130, 195), (195, 305), (305, 348)]:
    e = [int(x["elapsed"]) for x in rows if a * 1000 <= int(x["timeStamp"]) - t0 < b * 1000]
    c = [float(x["cpu_percent"]) for x in res if a * 1000 <= dt.datetime.fromisoformat(x["timestamp"]).timestamp() * 1000 - t0 < b * 1000]
    rate = len(e) / (b - a)
    print(f"{a:3d}-{b:3d}  {len(e):5d}  {rate:5.2f}  {statistics.mean(e):7.2f}  {statistics.mean(c):4.2f}  {statistics.mean(c) * 10 / rate:6.2f}")
