"""Companion of order_counts_strategy_b.py: which Strategy B -exec trades have no exit (script of
1 January 2027; only the folder path was made relative). Synthetic data, engine only."""
import os, sys
sys.dont_write_bytecode = True
P = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "07_synthetic_prototype"))
import random, collections
sys.path[:0]=[P,P+"/tools"]; os.chdir(P)
import runs,synthetic
from engine import run as r1
n=0; T=collections.Counter()
for seed in (3,5,7,11):
    data=synthetic.dataset(seed)
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        if not(r["spec_id"][0]=="B" and "exec" in r["spec_id"]): continue
        o=r1(data,r,test_inputs=t)
        fo={(x["date"],x["kind"],x["fill_ref_bar_start_ts"][-8:-3] if x["fill_ref_bar_start_ts"] else None) for x in o["orders"] if x["outcome"]=="filled"}
        for x in o["trades"]: T[x["exit_type"],x["exit_price"] is None]+=1
        f=sum(1 for x in o["orders"] if x["outcome"]=="filled"); s=sum("sched" in str(x["exit_type"]) for x in o["trades"])
        if f+s!=2*len(o["trades"]) and n<2:
            n+=1; print(r["spec_id"],r["entry_level"],f,s,2*len(o["trades"]))
            print([ (x["date"],x["exit_type"],x["exit_price"],x["flags"]) for x in o["trades"] if "sched" not in str(x["exit_type"])][:6]); print(collections.Counter(x["outcome"] for x in o["orders"]))
            print([(x["date"],x["kind"],x["outcome"],x["gap_class"]) for x in o["orders"] if x["outcome"]!="filled"])
print(T)
