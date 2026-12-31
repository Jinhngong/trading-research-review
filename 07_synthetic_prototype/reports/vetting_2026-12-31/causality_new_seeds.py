"""tests/causality.py unchanged, on data sets and random choices it has never used (every seed shifted)."""
import os, sys, types, random, collections, multiprocessing as mp, time
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0]=[P,P+"/tools",P+"/tests"]
SH=500000
import synthetic, causality
for f in("dataset","rare_dataset","boundary_dataset"):
    g=getattr(synthetic,f); setattr(synthetic,f,(lambda g:lambda seed,*a,**k:g(seed+SH,*a,**k))(g))
causality.random=types.SimpleNamespace(Random=lambda s:random.Random(s+SH))
if __name__=="__main__":
    impl,share=sys.argv[1],float(sys.argv[2]); jobs=[]
    for f,n in causality.PLAN:
        k=max(1,round(n*share)); jobs+=[(f.__name__,i*n//k,impl,None) for i in range(k)]
    c=collections.Counter();bad=[];seen=collections.Counter()
    with mp.Pool(4) as p:
        for name,ch,b,s,t in p.imap_unordered(causality.job,jobs,chunksize=1): c+=ch;bad+=b;seen+=s
    print(impl,len(jobs),"parts,",len(c),"kinds of check,",sum(c.values()),"checks,",len(bad),"failed,",seen["values of T"],"values of T"); [print(str(b)[:600]) for b in bad[:6]]
