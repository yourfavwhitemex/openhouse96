from post import *
from cast import C,PET
def hx(h):return tuple(int(h[i:i+2],16) for i in(1,3,5))
def face(a,id,m):
    n,df=id.rsplit('_',1);d='SW' if df[:2]=='SW' else 'NW' if df[:2]=='NW' else df[0];hxy=m['anchors'].get('head')
    if d in('N','NW') or not hxy:return a
    x,y=hxy;cx=int(round(x));y=int(round(y))+1;INK=(34,18,38,255)
    def px(X,Y,c):
        if 0<=Y<a.shape[0] and 0<=X<a.shape[1] and a[Y,X,3]:a[Y,X]=c
    if n in C:
        p=C[n];sk=hx(p['skin']);lip=tuple(int(v*f) for v,f in zip(sk,(.86,.45,.45)))+(255,);bl=tuple(min(255,int(v*.6+w*.4)) for v,w in zip(sk,(255,110,110)))+(255,)
        W=(255,250,240,255)
        if n=='lauren':lip=W
        if d=='S':
            for s in(-3,2):px(cx+s,y-1,INK);px(cx+s,y,INK)
            px(cx-4,y+1,bl);px(cx+3,y+1,bl)
            if not p.get('stache'):px(cx-1,y+2,lip);px(cx,y+2,lip)
        if d=='SW':
            px(cx-4,y-1,INK);px(cx-4,y,INK);px(cx,y-1,INK);px(cx,y,INK);px(cx+1,y+1,bl)
            if not p.get('stache'):px(cx-3,y+2,lip);px(cx-2,y+2,lip)
        if d=='W':
            px(cx-3,y-1,INK);px(cx-3,y,INK);px(cx-1,y+1,bl)
            if not p.get('stache'):px(cx-4,y+2,lip)
    else:
        e=(255,255,255,255) if n=='coon' else INK
        y-=2 if n!='gull' else 1
        if d=='S':px(cx-2,y,e);px(cx+1,y,e)
        if d=='SW':px(cx-3,y,e);px(cx+0,y,e)
        if d=='W':px(cx-2,y,e)
    return a
