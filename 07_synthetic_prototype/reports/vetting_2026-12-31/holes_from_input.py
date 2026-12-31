"""Assertions 13 and 14 checked from the input alone, not from the program's own flags. Default settings, sets with holes."""
import os, sys,collections,importlib,multiprocessing as mp
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0]=[P,P+"/tools",P+"/tests"]
import synthetic
from fixture_format import t2m,m2t
SP=[s+l for s in("A1-paper.touch","A2-paper.through") for l in("",)]+["A1-exec E1","A2-exec E2","A1-exec E0","B0-paper","B1-paper","B2-paper","B1-exec.text E1","B1-exec.code E0","B2-exec.code E1"]
def job(a):
    kind,seed=a; d={"mixed":lambda:synthetic.dataset(seed,n=34,trouble="mixed"),"rare":lambda:synthetic.rare_dataset(seed,n=34),"edge":lambda:synthetic.boundary_dataset(seed)}[kind]()
    cal=d["calendar"];n=collections.Counter();bad=[]
    sec=d["second"]; sec=sec["rows"] if sec and not sec["adjusted"] and sec["convention_proof"] else []
    have={(r[0],t2m(r[1])) for r in d["primary"]}|{(r[0],t2m(r[1])) for r in sec}; cls={(g[0],t2m(g[1])):g[2] for g in d["gaps"]}
    hole=lambda q,m:(q,m) not in have and cls.get((q,m)) not in("G-halt","G-notrade")
    for sp in SP:
        s,_,l=sp.partition(" ");A=s[0]=="A";l=l or None
        r={"spec_id":s,"overrides":{},"history_start":cal[0][0],"first":cal[0 if A else 16][0],"last":cal[-1][0],"entry_level":l,"delays":l and {"feed":"1","wait":"0","proc":"1","tx":"1"},"lambda_stop":"1" if l and A else None,"cost":l and {"scenario":"S1"},"margin":l and {"scenario":"M-1x"}}
        for impl in("engine","independent"):
            o=importlib.import_module(impl).run(d,r); prev={cal[i][0]:cal[i-1] for i in range(1,len(cal))}
            tr=collections.defaultdict(list)
            for t in o["trades"]: tr[t["date"]].append(t)
            dec=collections.defaultdict(list)
            for x in o.get("decisions") or (): dec[x["date"]].append(x)
            for z in o["sessions"]:
                q=z["date"]
                if z["status"]=="warmup": continue
                why=None
                if A and any(hole(q,m) for m in range(570,575)): why="opening bar"
                if A and s.endswith(("touch","through")) and hole(q,575) and z["direction"]: why="09:35"
                if not A and hole(q,570): why="09:30"
                if not A and hole(prev[q][0],t2m(prev[q][1])-1): why="previous close"
                for t in tr[q]:
                    e=t2m(t["entry_bar"]); x=t2m(t["exit_bar"]) if t["exit_bar"] else t2m(dict(cal)[q])-1
                    if A and any(hole(q,m) for m in range(e,x+1)): why="open position"
                    if not A and t["exit_type"]=="scheduled" and hole(q,t2m(dict(cal)[q])-1): why="scheduled exit"
                for x in dec[q]:
                    if hole(q,t2m(x["tau"])-1): why="decision bar"
                    if s[:2]!="B0" and any(hole(q,m) for m in range(570,t2m(x["tau"]))): why="vwap input"
                if why:
                    n["sessions with a hole in what the file reads: "+why]+=1
                    if z["status"]!="unpriced" or z["net"] is not None or z["ret"] is not None: bad.append((kind,seed,sp,impl,q,why,z["status"],z["net"],z["flags"]))
                elif z["status"]=="priced": n["priced sessions with no hole met"]+=1
    return n,bad
if __name__=="__main__":
    tot=collections.Counter();bad=[]
    with mp.Pool(5) as p:
        for n,b in p.imap_unordered(job,[(k,95000+i) for i in range(12) for k in("mixed","rare","edge")]): tot+=n;bad+=b
    for k in sorted(tot): print("%7d %s"%(tot[k],k))
    print("given a figure across a hole:",len(bad)); [print(b) for b in bad[:12]]
