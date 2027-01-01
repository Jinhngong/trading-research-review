"""Entry level that nobody built (correction 22): the 48 tries of the final verification report
(script of 1 January 2027; only the default folder was added). Six -exec files x two ways of
putting EQ into entry_levels x two programs x two requested levels. Works on temporary copies of
the specification files; the real ones are not touched. Synthetic data."""
import os,sys,re,json,shutil,importlib,random,tempfile
sys.dont_write_bytecode=True
ROOT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","07_synthetic_prototype")); sys.path[:0]=[ROOT,os.path.join(ROOT,"tools")]
import runs, synthetic
BLOCK=re.compile(r"(```json\n)(.*?)(\n```)",re.S)
data=synthetic.dataset(3)
def job(sid,level=None):
    for r,t in runs.run_list(data,random.Random(3),every_setting=False):
        if r["spec_id"]==sid and (level is None or r["entry_level"]==level or level=="EQ"):
            r=dict(r)
            if level: r["entry_level"]=level
            return r,t
def go(impl,folder,r,t):
    os.environ["SPECS_DIR"]=folder
    for m in [m for m in sys.modules if m==impl or m.startswith(impl+".")]: del sys.modules[m]
    try: o=importlib.import_module(impl).run(data,r,test_inputs=t)
    except Exception as e: return "stopped %s: %s"%(type(e).__name__,str(e)[:110])
    if o["status"]=="refused": return "refused: %s"%o["refusal"]
    return "ran, %d trades, cell=%s"%(len(o["trades"]),str(o["cell"])[:0])
specs=os.path.join(ROOT,"specs")
print("== unmodified"); 
for impl in ("engine","independent"):
    res={}
    for sid in runs.ids():
        r,t=job(sid); res[sid]=go(impl,specs,r,t)
    print(impl,len(res),"files;", sum(v.startswith("ran") for v in res.values()),"ran;", {k:v for k,v in res.items() if not v.startswith("ran")})
print("== EQ in entry_levels")
for sid in ("B1-exec.text","B1-exec.code","B2-exec.text","B2-exec.code","A1-exec","A2-exec"):
  for how in ("append","replace last"):
    tmp=tempfile.mkdtemp(); f=os.path.join(tmp,"specs"); shutil.copytree(specs,f)
    p=os.path.join(f,sid+".md"); tx=open(p,encoding="utf-8").read(); s=json.loads(BLOCK.search(tx).group(2))
    L=s["fixed"]["entry_levels"]; s["fixed"]["entry_levels"]=L+["EQ"] if how=="append" else L[:-1]+["EQ"]
    n=json.dumps(s,indent=1,ensure_ascii=False)
    open(p,"w",encoding="utf-8").write(BLOCK.sub(lambda m:m.group(1)+n+m.group(3),tx,1))
    for impl in ("engine","independent"):
        for lev in ("E0","EQ"):
            r,t=job(sid,lev); print(sid,how,impl,"run at",lev,"->",go(impl,f,r,t))
    shutil.rmtree(tmp)
