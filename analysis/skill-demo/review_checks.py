#!/usr/bin/env python3
"""Recompute every number of the AI analysis (analysis/skill-demo/ai_analysis.md) from the raw files.
Run from week05/: python3 -I analysis/skill-demo/review_checks.py   (TZ=Asia/Ho_Chi_Minh for local times)"""
import csv, math, statistics as st, datetime as D, collections
J='results/skill-demo/load/23120046_ReadHeavy_Load_20261201.jtl'; R='evidence/skill-demo/resources.csv'
rows=list(csv.DictReader(open(J))); 
for r in rows:
    for k in ('timeStamp','elapsed','Latency','Connect','bytes','allThreads'): r[k]=int(r[k])
T0=min(r['timeStamp'] for r in rows); TEND=max(r['timeStamp']+r['elapsed'] for r in rows)
t=lambda ms:D.datetime.fromtimestamp(ms/1000).strftime('%H:%M:%S.%f')[:-3]
def pct(v,p):  # Commons Math LEGACY (JMeter dashboard)
    v=sorted(v); n=len(v); pos=p/100*(n+1)
    if pos<1: return v[0]
    if pos>=n: return v[-1]
    f=math.floor(pos); return v[f-1]+(pos-f)*(v[f]-v[f-1])
def nr(v,p): v=sorted(v); return v[math.ceil(p/100*len(v))-1]
L1=[r for r in rows if r['label'].startswith('01')]; L2=[r for r in rows if r['label'].startswith('02')]
print('== data checks'); print('labels',len(L1),len(L2),'codes',collections.Counter(r['responseCode'] for r in rows),'success',collections.Counter(r['success'] for r in rows))
per=collections.Counter(r['threadName'] for r in rows); print('threads',len(per),'samples/thread',min(per.values()),max(per.values()))
print('span',t(T0),t(TEND),(TEND-T0)/1000,'s')
f50=min(r['timeStamp'] for r in rows if r['allThreads']==50); print('first allThreads=50',t(f50),(f50-T0)/1000,'s after first')
last=collections.defaultdict(lambda:(0,'')); 
for r in rows:
    if r['timeStamp']>last[r['threadName']][0]: last[r['threadName']]=(r['timeStamp'],r['label'])
print('threads ending on search',sum(1 for v in last.values() if v[1].startswith('01')))
print('== whole run per label (span = own first start..last end)')
for n,L in (('01',L1),('02',L2),('Total',rows)):
    e=[r['elapsed'] for r in L]; s=min(r['timeStamp'] for r in L); en=max(r['timeStamp']+r['elapsed'] for r in L)
    print(n,len(L),'mean',round(st.mean(e),2),'p95',pct(e,95),'p99',pct(e,99),'nr p95/p99',nr(e,95),nr(e,99),'span',(en-s)/1000,'tput',round(len(L)/((en-s)/1000),3),'common-span tput',round(len(L)/((TEND-T0)/1000),3))
print('== steady state from first allThreads=50')
for n,L in (('01',L1),('02',L2),('Total',rows)):
    S=[r for r in L if r['timeStamp']>=f50]; e=[r['elapsed'] for r in S]; en=max(r['timeStamp']+r['elapsed'] for r in S)
    print(n,len(S),'mean',round(st.mean(e),2),'p95',pct(e,95),'p99',pct(e,99),'span',(TEND-f50)/1000,'tput(own end)',round(len(S)/((en-f50)/1000),3),'tput(run end)',round(len(S)/((TEND-f50)/1000),3))
print('== fields'); print('elapsed-Latency max',max(r['elapsed']-r['Latency'] for r in rows),'bytes min/max',min(r['bytes'] for r in rows),max(r['bytes'] for r in rows))
kw=collections.defaultdict(list)
for r in rows: kw[r['URL'].split('3000')[1]].append(r['elapsed'])
m=[st.mean(v) for v in kw.values()]; print('distinct URLs',len(kw),'per-URL mean range',round(min(m),2),round(max(m),2))
print('distinct keywords',len({r['URL'].split('search=')[1] for r in L1}))
# resources
res=[(D.datetime.fromisoformat(x['timestamp']).timestamp(),float(x['cpu_percent']),int(x['rss_kb']),int(x['vsz_kb'])) for x in csv.DictReader(open(R))]
print('== resources rows',len(res),'from',D.datetime.fromtimestamp(res[0][0]).strftime('%H:%M:%S'),'to',D.datetime.fromtimestamp(res[-1][0]).strftime('%H:%M:%S'))
secs=[int(x[0]) for x in res]; c=collections.Counter(secs)
print('duplicated seconds',[D.datetime.fromtimestamp(s).strftime('%H:%M:%S') for s,k in c.items() if k>1],'missing seconds',[D.datetime.fromtimestamp(s).strftime('%H:%M:%S') for s in range(secs[0],secs[-1]) if s not in c])
inrun=[x for x in res if T0/1000<=x[0]<=TEND/1000]; print('cpu mean in run',round(st.mean(x[1] for x in inrun),2),'all rows',round(st.mean(x[1] for x in res),2),'max',max(x[1] for x in res),'seconds at max',[D.datetime.fromtimestamp(x[0]).strftime('%H:%M:%S') for x in res if x[1]==max(y[1] for y in res)])
ss=[x for x in res if f50/1000<=x[0]<=TEND/1000]; print('cpu mean steady',round(st.mean(x[1] for x in ss),2))
print('rss first row MiB',round(res[0][2]/1024,2),'first in run',round(inrun[0][2]/1024,2),'last',round(res[-1][2]/1024,2),'max',round(max(x[2] for x in res)/1024,2),'vsz MiB min/max',round(min(x[3] for x in res)/1024,1),round(max(x[3] for x in res)/1024,1))
print('rss at 04:06:54', [round(x[2]/1024,2) for x in res if D.datetime.fromtimestamp(x[0]).strftime('%H:%M:%S')=='04:06:54'])
def slope(P):
    xs=[p[0] for p in P]; ys=[p[2]/1024 for p in P]; mx,my=st.mean(xs),st.mean(ys)
    return sum((a-mx)*(b-my) for a,b in zip(xs,ys))/sum((a-mx)**2 for a in xs)*60
print('rss slope MiB/min steady',round(slope(ss),2),'whole run',round(slope(inrun),2))
print('rss 04:11:25..33',[(D.datetime.fromtimestamp(x[0]).strftime('%S'),round(x[2]/1024,1)) for x in res if '04:11:25'<=D.datetime.fromtimestamp(x[0]).strftime('%H:%M:%S')<='04:11:34'])
# phases
print('== phases (s after first start, by sample start)')
for a,b in ((50,75),(75,115),(115,130),(130,195),(195,305),(305,348)):
    P=[r for r in rows if a<=(r['timeStamp']-T0)/1000<b]; cpu=[x[1] for x in res if a<=x[0]-T0/1000<b]
    rate=len(P)/(b-a); print(a,b,len(P),'rate',round(rate,2),'mean',round(st.mean(r['elapsed'] for r in P),2),'cpu',round(st.mean(cpu),2),'cpu/req ms',round(st.mean(cpu)*10/rate,2))
w5=collections.defaultdict(list)
for r in rows: w5[int((r['timeStamp']-T0)/1000//5)].append(r['elapsed'])
rates=[len(v)/5 for k,v in w5.items() if 50<=k*5<345]; print('5 s window rate after ramp-up',min(rates),max(rates))
print('5 s p95 window 335-340',round(pct(w5[67],95),1),'max 5 s window p95 in 115-130',max(round(pct(w5[k],95),1) for k in (23,24,25)))
# per-second correlation
ps=collections.defaultdict(list)
for r in rows: ps[(r['timeStamp'])//1000].append(r['elapsed'])
cpu_s={int(x[0]):x[1] for x in res}
pairs=[(st.mean(v),cpu_s[s],len(v)) for s,v in ps.items() if s in cpu_s]
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print('per-second pairs',len(pairs),'r(elapsed,cpu same second)',round(corr([p[0] for p in pairs],[p[1] for p in pairs]),2),'r(elapsed,req/s)',round(corr([p[0] for p in pairs],[p[2] for p in pairs]),2))
pairs1=[(st.mean(v),cpu_s[s+1]) for s,v in ps.items() if s+1 in cpu_s]
print('r(elapsed, cpu of next logged second)',round(corr([p[0] for p in pairs1],[p[1] for p in pairs1]),2))
# stall
print('== stall'); 
for r in sorted(rows,key=lambda r:r['timeStamp']):
    if r['elapsed']>=40: print(t(r['timeStamp']),round((r['timeStamp']-T0)/1000,1),r['threadName'][-5:],r['label'][:2],r['elapsed'],'lat',r['Latency'],'con',r['Connect'],r['URL'].split('3000')[1])
# keep-alive
print('== connections')
byth=collections.defaultdict(list)
for r in rows: byth[r['threadName']].append(r)
bins=collections.Counter(); newc=collections.Counter(); firsts=0
for th,rs in byth.items():
    rs.sort(key=lambda r:r['timeStamp']); firsts+=1
    for a,b in zip(rs,rs[1:]):
        g=(b['timeStamp']-(a['timeStamp']+a['elapsed']))/1000
        k='<1' if g<1 else '1-5' if g<5 else '5-6' if g<6 else '6-8' if g<8 else '>=8'
        bins[k]+=1; newc[k]+=b['Connect']>0
print({k:(newc[k],bins[k]) for k in bins},'first samples',firsts)
N=[r for r in rows if r['Connect']>0]; O=[r for r in rows if r['Connect']==0]
print('new conn',len(N),round(100*len(N)/len(rows),1),'%','search',sum(r['label'].startswith('01') for r in N),'detail',sum(r['label'].startswith('02') for r in N),'mean elapsed new/reused',round(st.mean(r['elapsed'] for r in N),2),round(st.mean(r['elapsed'] for r in O),2),'mean connect new',round(st.mean(r['Connect'] for r in N),2))
f=min(rows,key=lambda r:r['timeStamp']); print('first request',t(f['timeStamp']),f['URL'].split('3000')[1],f['elapsed'],'connect',f['Connect'])
