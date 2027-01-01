# Floor statistics by trade-number bucket, outliers beyond -1R, and a session-number -> date map
# (NYSE sessions from 4 Jan 2016; holiday list typed from memory, not taken from the paper).
import sys,datetime as D
pre,tsv=sys.argv[1],sys.argv[2]
YCAL={'img160':(712.25,59.497,771.50,772.00,772.2),'img195':(714.00,59.664,773.50,773.83,774.1)}
y0c,s,m1lo,m1hi,floor_lo=YCAL[pre]
hol='''2016-01-01 2016-01-18 2016-02-15 2016-03-25 2016-05-30 2016-07-04 2016-09-05 2016-11-24 2016-12-26
2017-01-02 2017-01-16 2017-02-20 2017-04-14 2017-05-29 2017-07-04 2017-09-04 2017-11-23 2017-12-25
2018-01-01 2018-01-15 2018-02-19 2018-03-30 2018-05-28 2018-07-04 2018-09-03 2018-11-22 2018-12-05 2018-12-25
2019-01-01 2019-01-21 2019-02-18 2019-04-19 2019-05-27 2019-07-04 2019-09-02 2019-11-28 2019-12-25
2020-01-01 2020-01-20 2020-02-17 2020-04-10 2020-05-25 2020-07-03 2020-09-07 2020-11-26 2020-12-25
2021-01-01 2021-01-18 2021-02-15 2021-04-02 2021-05-31 2021-07-05 2021-09-06 2021-11-25 2021-12-24
2022-01-17 2022-02-21 2022-04-15 2022-05-30 2022-06-20 2022-07-04 2022-09-05 2022-11-24 2022-12-26
2023-01-02 2023-01-16'''.split()
hol=set(hol); days=[]; d=D.date(2016,1,1)
while d<=D.date(2023,2,17):
    if d.weekday()<5 and d.isoformat() not in hol: days.append(d)
    d+=D.timedelta(1)
print(pre,'sessions 2016-01-04..2023-02-17 by this calendar:',len(days))
def date(i): return days[i-1].isoformat() if 1<=i<=len(days) else '?'
rows=[l.rstrip('\n').split('\t') for l in open(tsv)][1:]
T=[dict(i=int(r[0]),cols=r[1],win=int(r[2]),depth=float(r[3]),bot=float(r[4]),R=float(r[5]),endrow=int(r[6]),ef=int(r[7]),mask=int(r[8]),inc=int(r[9])) for r in rows]
fl=[t for t in T if t['bot']>=floor_lo and t['inc']!=9]
print(' floor-or-beyond bars:',len(fl),' -1R level edge coords feasible %.2f..%.2f'%(m1lo+0.5,m1hi+0.5))
print(' bucket(trade#)  dates                      n   median_bot  mean_bot  p90_bot  max_bot | excess beyond -1R (R) using mid cal: median mean p90 max')
mid=(m1lo+m1hi)/2+0.5
for a in range(1,1796,100):
    g=sorted(t['bot'] for t in fl if a<=t['i']<a+100 and t['R']>-1.3)
    if not g: continue
    med=g[len(g)//2]; mean=sum(g)/len(g); p90=g[int(len(g)*0.9)]; mx=g[-1]
    ex=lambda v:(v-mid)/s
    print('  %4d-%4d  %s..%s  %3d  %8.3f  %8.3f  %8.3f  %8.3f | %.4f %.4f %.4f %.4f'%(a,a+99,date(a),date(min(a+99,1795)),len(g),med,mean,p90,mx,ex(med),ex(mean),ex(p90),ex(mx)))
print(' bars more than 1.5 px (%.3fR) below the feasible -1R level:'%(1.5/s))
for t in T:
    if t['bot']>m1hi+0.5+1.5 and t['inc']!=9:
        print('   trade %d (%s) cols %s bottom %.3f -> %.3fR (range %.3f..%.3f) mask=%d inc=%d'%(t['i'],date(t['i']),t['cols'],t['bot'],-(t['bot']-(y0c+0.5))/s,-(t['bot']-(m1hi+0.5))/s-1,-(t['bot']-(m1lo+0.5))/s-1,t['mask'],t['inc']))
for thr in (0.5,1.0,1.5,2.0,3.0,4.0):
    print(' bars with bottom > feasible -1R upper bound + %.1f px (%.4fR): %d'%(thr,thr/s,sum(1 for t in T if t['bot']>m1hi+0.5+thr and t['inc']!=9)))
nn=[t['i'] for t in T if t['depth']==0 and not t['win'] and t['inc']!=9]
print(' no visible bar (|PnL|<~0.03R):',[(i,date(i)) for i in nn])
