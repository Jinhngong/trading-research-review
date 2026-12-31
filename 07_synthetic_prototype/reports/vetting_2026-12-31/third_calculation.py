"""Third calculation, written from the register's text only: sections 1.1, 2.1-2.4, 4.1-4.3, 4.5, 4.6, 5.2, 5.4.
Complete data with two early closes (bars after them kept). Compared with both programs."""
import os, sys, random, math, collections, multiprocessing as mp
from fractions import Fraction as F
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0]=[P,P+"/tools",P+"/tests"]
import synthetic, importlib
from fixture_format import t2m, m2t
COST={"Gross":("0","0","0"),"S1":("0.01","0.01","0.0035"),"S2":("0.02","0.02","0.0035")}
CAP={"A1":{"M-1x":(1,1),"M-maint-ref":(F("4"),F("3.33"))},"A2":{"M-1x":(1,1),"M-maint-ref":(F("1.33"),F("1.11"))},"B":{"M-1x":(1,1),"M-maint-ref":(F("4"),F("3.33"))}}
def make(seed):
    d=synthetic.dataset(seed,n=40,trouble="none"); r=random.Random(seed)
    for i in r.sample(range(4,38),2): d["calendar"][i][1]="13:00"
    return d
def load(d):
    x=collections.defaultdict(dict)
    for day,t,o,h,l,c,v in d["primary"]: x[day][t2m(t)]=(F(o),F(h),F(l),F(c),v)
    return x
def strat_a(d,x,exec_,thru,lvl,cost,cap,A):
    out=[];tr=[]
    si,ss,c=map(F,COST[cost]) if exec_ else (0,0,F("0.0005"))
    for day,cl in d["calendar"]:
        b=x[day]; last=t2m(cl)-1
        O1=b[570][0];C1=b[574][3];H=max(b[m][1] for m in range(570,575));L=min(b[m][2] for m in range(570,575))
        s=(C1>O1)-(C1<O1); net=F(0)
        def go():
            nonlocal net
            if not s: return
            S=L if s==1 else H
            e=575 if not exec_ else {"E0":575,"E1":576,"E2":577}[lvl]
            pref=C1 if exec_ else b[575][0]; R=s*(pref-S)
            if R<=0: return
            if exec_:
                at=(35*60+(0 if lvl=="E0" else 3) if lvl!="E2" else 36*60+3)+9*3600; feed=0 if lvl=="E0" else 1
                if s==-1 and any(z["date"]==day and (z.get("carried") or sum(int(q)*w for q,w in zip(z["time"].split(":"),(3600,60,1)))+feed<=at) for z in d["ssr"]): return
                if lvl=="E2" and s*(b[575][3]-S)<=0: return
                k=cap[0] if s==1 else cap[1]
            else: k=4
            N=math.floor(min(F("0.01")*A/R,k*A/pref))
            if N<=0: return
            Oe=b[e][0]; Pin=Oe+s*si; real=s*(Oe-S)
            if real<=0:
                eb,Pout,typ=e+1,b[e+1][0]-s*ss,"through_stop"
            else:
                T=Oe+10*s*real; eb=None
                for m in range(e,last+1):
                    o,h,l,cc,_=b[m]
                    st=l<=S if s==1 else h>=S
                    ta=(h>T if s==1 else l<T) if (exec_ or thru) else (h>=T if s==1 else l<=T)
                    if st: eb,Pout,typ=m,(min(S,o) if s==1 else max(S,o))-s*ss,"stop";break
                    if ta: eb,Pout,typ=m,(T if exec_ else (max(T,o) if s==1 else min(T,o))),"target";break
                if eb is None: eb,Pout,typ=last,b[last][3]-s*si,"scheduled"
            net=N*(s*(Pout-Pin)-2*c)
            tr.append((day,s,N,m2t(e),float(Pin),m2t(eb),float(Pout),typ,float(net)))
        go(); out.append((day,float(net),float(net/A))); A+=net
    return out,tr
def strat_b(d,x,kind,rule,vol,adj,lvl,cost,cap,A,first):
    cal=d["calendar"];out=[];tr=[];dc=[];vs=[]
    div={z["ex_date"]:F(z["amount"]) for z in d["dividends"]}
    if kind=="paper": si,c=F("0.001"),F("0.0035")
    else: si,_,c=map(F,COST[cost])
    lastc=[x[q][t2m(k)-1][3] for q,k in cal]
    for i in range(first,len(cal)):
        day,cl=cal[i];b=x[day];end=t2m(cl);O=b[570][0];PC=lastc[i-1]-(div.get(day,0) if adj else 0)
        if vol:
            r=[lastc[j]/lastc[j-1]-1 for j in range(i-14,i)];mu=sum(r)/14;sd=math.sqrt(sum((z-mu)**2 for z in r)/13)
            lev=lambda q:min(float(4 if kind=="paper" else cap[0] if q==1 else cap[1]),0.02/sd)
            N={q:math.floor(float(A)*lev(q)/float(O)+1e-9) for q in(1,-1)}
        else: N={q:math.floor(A/O) for q in(1,-1)}
        vs.append((day,sd if vol else None,float(O),float(PC)))
        pos=0;en=None;net=F(0);pv=F(0);vv=0;m0=570
        def close(m,price):
            nonlocal net
            n=N[pos]; pout=price-pos*si; g=n*(pos*(pout-en[1])-2*c); net+=g
            tr.append((day,pos,n,m2t(en[0]),float(en[1]),m2t(m),float(pout),float(g)))
        for tau in range(600,931,30):
            if tau>=end: break
            while m0<tau:
                o,h,l,cc,v=b[m0]; pv+=(h+l+cc)/3*v; vv+=v; m0+=1
            W=pv/vv;p=b[tau-1][3];mv=[];j=i-1
            while len(mv)<14:
                q,k=cal[j]
                if t2m(k)>tau-1: mv.append(abs(x[q][tau-1][3]/x[q][570][0]-1))
                j-=1
            sg=sum(mv)/14;UB=max(O,PC)*(1+sg);LB=min(O,PC)*(1-sg)
            dc.append((day,m2t(tau),float(p),float(sg),float(UB),float(LB),None if rule=="B0" else float(W),pos))
            if rule=="B0": want=1 if p>UB else -1 if p<LB else pos
            elif rule=="code": want=1 if p>UB and p>W else -1 if p<LB and p<W else 0
            else:
                want=pos;shut=0
                if pos==1 and p<max(UB,W) or pos==-1 and p>min(LB,W): shut=pos;want=0
                if want==0:
                    if p>UB and shut!=1: want=1
                    elif p<LB and shut!=-1: want=-1
            if want!=pos:
                m=tau-1 if kind=="paper" else tau if lvl=="E0" else tau+1; px=p if kind=="paper" else b[m][0]
                if pos: close(m,px)
                pos=want
                if pos: en=(m,px+pos*si)
        if pos: close(end-1,lastc[i])
        out.append((day,float(net),float(net/A)));A+=net
    return out,tr,dc,vs
def near(a,b): return a==b if a is None or b is None or isinstance(a,(str,int)) else abs(a-b)<=1e-6*max(1,abs(a))
def job(seed):
    d=make(seed);x=load(d);cal=[q for q,_ in d["calendar"]];bad=[];n=collections.Counter()
    todo=[]
    for a in("A1","A2"):
        for t in("touch","through"): todo.append((a+"-paper."+t,None,None,None))
        for l in("E0","E1","E2"):
            for c in("Gross","S1","S2"):
                for g in("M-1x","M-maint-ref"): todo.append((a+"-exec",l,c,g))
    todo+=[(s,None,None,None) for s in("B0-paper","B1-paper","B2-paper")]
    todo+=[(s,l,c,g) for s in("B1-exec.text","B1-exec.code","B2-exec.text","B2-exec.code") for l in("E0","E1") for c in("Gross","S1") for g in("M-1x","M-maint-ref")]
    for s,l,c,g in todo:
        B=s[0]=="B";f=24 if B else 0
        r={"spec_id":s,"overrides":{},"history_start":cal[0],"first":cal[f],"last":cal[-1],"entry_level":l,"delays":l and {"feed":"1","wait":"0","proc":"1","tx":"1"},"lambda_stop":"1" if l and not B else None,"cost":l and {"scenario":c},"margin":l and {"scenario":g}}
        dc=vs=None
        if B: S,T,dc,vs=strat_b(d,x,"exec" if l else "paper","B0" if s[:2]=="B0" else "code" if s.endswith("code") else "text",s[:2]=="B2",s.endswith(".code"),l,c,g and CAP["B"][g],F(100000),f)
        else: S,T=strat_a(d,x,bool(l),s.endswith("through"),l,c,g and CAP[s[:2]][g],F(25000))
        for impl in("engine","independent"):
            o=importlib.import_module(impl).run(d,r); n[impl+" runs"]+=1
            S2=[(z["date"],z["net"],z["ret"]) for z in o["sessions"]]
            keys=("date","side","shares","entry_bar","entry_price","exit_bar","exit_price")+(() if B else ("exit_type",))+("net",)
            T2=[tuple(z[k] for k in keys) for z in o["trades"]]
            ok=len(S)==len(S2) and len(T)==len(T2) and all(all(map(near,a,b)) for a,b in zip(S,S2)) and all(all(map(near,a,b)) for a,b in zip(T,T2))
            if B:
                D2=[tuple(z[k] for k in("date","tau","p","sigma","UB","LB","vwap","position_before")) for z in o["decisions"]]
                V2=[tuple(z[k] for k in("date","sigma_d","Oday","PC")) for z in o["sessions"]]
                n[impl+" decisions, six values each"]+=len(dc)
                ok=ok and len(dc)==len(D2) and all(all(map(near,a,b)) for a,b in zip(dc,D2)) and all(all(map(near,a,b)) for a,b in zip(vs,V2))
            n[impl+" sessions"]+=len(S);n[impl+" trades"]+=len(T)
            for t in T:
                if not B: n["exit "+t[7]]+=1
            if not ok:
                w=next((q for q in zip(T,T2) if not all(map(near,*q))),None) or next((q for q in zip(S,S2) if not all(map(near,*q))),(len(T),len(T2)))
                bad.append((seed,s,l,c,g,impl,w))
    return n,bad
if __name__=="__main__":
    tot=collections.Counter();bad=[]
    with mp.Pool(9) as p:
        for n,b in p.imap_unordered(job,range(91000,91027)): tot+=n;bad+=b
    for k in sorted(tot): print("%9d %s"%(tot[k],k))
    print("runs that differ:",len(bad)); [print(b) for b in bad[:6]]
