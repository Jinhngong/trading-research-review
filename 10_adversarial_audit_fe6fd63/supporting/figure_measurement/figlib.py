# Shared helpers. Pixel column k covers [k,k+1); pixel row y covers [y,y+1).
import sys
CFG={
 'img160':dict(name='Figure 3 (QQQ)',L=142,R=2123,T=58,B=831,zero=712,xt0=142,xt1600=1908,red=(755,757)),
 'img195':dict(name='Figure 6 (TQQQ)',L=142,R=2121,T=58,B=833,zero=714,xt0=142,xt1600=1906,red=(771,773)),
}
class Fig:
    def __init__(s,pre):
        s.pre=pre; s.__dict__.update(CFG[pre])
        s.W,s.H=map(int,open(pre+'.dim').read().split()); s.d=open(pre+'.rgb','rb').read()
        s.pxR=(s.B-s.T)/13.0          # frame 11 .. -2
        s.pitch=(s.xt1600-s.xt0)/1600.0
    def px(s,x,y):
        i=(y*s.W+x)*3; return s.d[i],s.d[i+1],s.d[i+2]
    def a8(s,x,y):
        """bar coverage in eighths from (b-r)/189*8; robust to a gray background. None if reddish."""
        r,g,b=s.px(x,y)
        if r>b+12: return None
        return (b-r)*8.0/189.0
    def yR(s,Rv):
        """row-centre coordinate of a value in R by linear interpolation between frame lines"""
        return s.T+(11-Rv)*s.pxR
