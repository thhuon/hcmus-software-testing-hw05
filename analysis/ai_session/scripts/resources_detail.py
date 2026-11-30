#!/usr/bin/env python3
"""Per-second CPU/RSS of the backend around the soak onset and at the end of the soak."""
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
res = [(r['timestamp'][11:19], float(r['cpu_percent']), int(r['rss_kb']) / 1024) for r in csv.DictReader(open('resources/soak_resources.csv'))]
def show(a, b, step=1):
    print(f'{a}–{b}:', ' '.join([f'{t}|{c:.0f}%|{m:.1f}' for t, c, m in res if a <= t <= b][::step]))
show('19:57:10', '19:58:20', 5)
show('19:58:20', '19:58:45')
show('20:05:00', '20:12:30', 30)
show('20:12:10', '20:12:25')
pre = [c for t, c, m in res if '19:57:35' <= t < '19:58:30']
post = [c for t, c, m in res if '19:59:30' <= t < '20:12:14']
print('CPU mean fast regime 19:57:35-19:58:30: %.1f %%; slow regime 19:59:30-20:12:14: %.1f %%' % (sum(pre)/len(pre), sum(post)/len(post)))
