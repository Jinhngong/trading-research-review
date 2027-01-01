"""Order counts behind row 2 of the final verification report and T-76 (script of 1 January 2027,
published later; only the folder path was made relative). Strategy B files only: see the line
`if s[0]!="B": continue`. Synthetic data, both programs."""
import os, sys
sys.dont_write_bytecode = True
P = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "07_synthetic_prototype"))
import random, collections
sys.path[:0]=[P,P+"/tools"]; os.chdir(P)
import runs,synthetic
from engine import run as r1
from independent import run as r2
T=collections.Counter(); bad=collections.Counter()
for seed in (3,5,7,11):
    data=synthetic.dataset(seed)
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        s=r["spec_id"]
        if s[0]!="B": continue
        for name,prog in (("engine",r1),("second",r2)):
            o=prog(data,r,test_inputs=t); tr=o["trades"]
            if "exec" in s:
                filled=sum(1 for x in o["orders"] if x["outcome"]=="filled")
                sched=sum(1 for x in tr if "sched" in str(x.get("exit_type","")))
                T[name,"exec","trades"]+=len(tr); T[name,"exec","2 x trades"]+=2*len(tr); T[name,"exec","filled"]+=filled; T[name,"exec","scheduled exits"]+=sched
                if filled+sched!=2*len(tr): bad[name,s]+=1
            elif "code" in s:
                T[name,"code","sess.orders"]+=sum((x.get("orders") or 0) for x in o["sessions"]); T[name,"code","decisions with action"]+=sum(1 for d in o["decisions"] if "action" in d)
                T[name,"code","decisions"]+=len(o["decisions"]); T[name,"code","trades"]+=len(tr or [])
                bd=collections.defaultdict(list)
                for x in tr or []: bd[x["date"]].append(x)
                pos=0; rs=0
                for x in tr or []: pass
                T[name,"code","reversals from trades"]+=sum(1 for L in bd.values() for a,b in zip(L,L[1:]) if a["exit_bar"]==b["entry_bar"] and a["side"]!=b["side"])
            else:
                T[name,"paper","trades"]+=len(tr); bd=collections.defaultdict(list)
                for x in tr: bd[x["date"]].append(x)
                T[name,"paper","reversals from trades"]+=sum(1 for L in bd.values() for a,b in zip(L,L[1:]) if a["exit_bar"]==b["entry_bar"] and a["side"]!=b["side"])
                T[name,"paper","reverse actions"]+=sum(1 for d in o["decisions"] if "reverse" in d["action"])
print({x["exit_type"] for x in tr or []})
for k,v in sorted(T.items()): print(k,v)
print("runs where filled + scheduled exits is not 2 x trades:",dict(bad))
