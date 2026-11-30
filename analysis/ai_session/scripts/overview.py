"""Quick overview of each .jtl: labels, response codes, failure messages, threads."""
import csv, sys, collections, glob, datetime
TZ = datetime.timezone(datetime.timedelta(hours=7))
for f in sorted(glob.glob('results/*/*.jtl')):
    rows = list(csv.DictReader(open(f, newline='', encoding='utf-8')))
    print('==', f, len(rows), 'rows')
    c = collections.Counter((r['label'], r['responseCode'], r['success']) for r in rows)
    for k, v in sorted(c.items()): print('  ', k, v)
    fm = collections.Counter((r['label'], r['failureMessage']) for r in rows if r['success'] != 'true')
    for k, v in fm.most_common(30): print('   FAIL', k, v)
    ts = [int(r['timeStamp']) for r in rows]
    ends = [int(r['timeStamp']) + int(r['elapsed']) for r in rows]
    fmt = lambda ms: datetime.datetime.fromtimestamp(ms/1000, TZ).isoformat(timespec='milliseconds')
    print('  first start', fmt(min(ts)), 'last start', fmt(max(ts)), 'last end', fmt(max(ends)))
    print('  sorted by timeStamp?', ts == sorted(ts))
    print('  threads', len(set(r['threadName'] for r in rows)), 'dataType', collections.Counter(r['dataType'] for r in rows))
    print('  maxAllThreads', max(int(r['allThreads']) for r in rows))
