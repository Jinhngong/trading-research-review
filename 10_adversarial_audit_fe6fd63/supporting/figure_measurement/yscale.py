# Feasible vertical calibration from the pixel-snapped tick rows: y_row(R) = a + s*(11-R); each tick drawn at round(y).
import sys
TICKS={'img160':[58,117,177,236,296,355,415,474,534,593,653,712,772,831],
       'img195':[58,117,177,237,296,356,416,475,535,595,654,714,774,833]}
def feasible(t):
    out=[]
    N=400
    for ia in range(-N,N+1):
        a=t[0]+ia*0.5/N
        for is_ in range(0,1201):
            s=59.0+is_/1200.0
            ok=True
            for k,v in enumerate(t):
                y=a+s*k
                if not (v-0.5<=y<v+0.5): ok=False;break
            if ok: out.append((a,s))
    return out
for k,t in TICKS.items():
    F=feasible(t)
    ss=[s for a,s in F]; y1=[a+12*s for a,s in F]; y0=[a+11*s for a,s in F]; y10=[a+s for a,s in F]
    mid=lambda v:(min(v)+max(v))/2
    print(k,'n feasible',len(F))
    print('  px per R: %.3f .. %.3f (mid %.3f)'%(min(ss),max(ss),mid(ss)))
    print('  row-centre of 0R : %.2f .. %.2f (mid %.2f)'%(min(y0),max(y0),mid(y0)))
    print('  row-centre of -1R: %.2f .. %.2f (mid %.2f)'%(min(y1),max(y1),mid(y1)))
    print('  row-centre of 10R: %.2f .. %.2f (mid %.2f)'%(min(y10),max(y10),mid(y10)))
    d=[12*s for a,s in F]
    print('  naive frame interpolation: s=%.3f  y(-1R)=%.2f'%((t[-1]-t[0])/13.0,t[0]+12*(t[-1]-t[0])/13.0))
