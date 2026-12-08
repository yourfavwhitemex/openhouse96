import json,sys
from PIL import Image
m=json.load(open(sys.argv[1]));pal=m['palette']
def col(k):
    v=pal.get(k,k); v=v['color'] if isinstance(v,dict) else v; return tuple(int(v[i:i+2],16) for i in (1,3,5))
parts=[]
for p in m['parts']:
    parts.append(p)
    if 'mirror_x' in p:
        q=dict(p);q['name']=p['mirror_x']
        if p.get('shape','cube')=='cube':q['from']=[-(p['from'][0]+p['size'][0])]+p['from'][1:]
        else:q['pos']=[-p['pos'][0]]+p['pos'][1:];q['flip']=True
        parts.append(q)
def inside(p,x,y,z):
    sh=p.get('shape','cube')
    if sh=='cube':
        f,s=p['from'],p['size'];return f[0]<=x<f[0]+s[0] and f[1]<=y<f[1]+s[1] and f[2]<=z<f[2]+s[2]
    if sh=='cylinder':  # rotated 90 deg about Z: axis runs along -X (or +X when mirrored)
        px,py,pz=p['pos'];h=p['h'];r=p['r']
        x0,x1=(px,px+h) if p.get('flip') else (px-h,px)
        return x0<=x<x1 and (y-py)**2+(z-pz)**2<=r*r
    return False
X=range(-8,8);Y=range(0,16);Z=range(-17,15)
W,L,N=len(X),len(Z),len(Y)
sheet=Image.new('RGBA',(W*N,L),(0,0,0,0))
for yi,y in enumerate(Y):
    for xi,x in enumerate(X):
        for zi,z in enumerate(Z):
            c=None
            for p in parts:
                if inside(p,x+.5,y+.5,z+.5):c=col(p['color'])
            if c:sheet.putpixel((yi*W+xi,zi),c+(255,))
sheet.save(sys.argv[2]);print(W,L,N)
bg=Image.new('RGBA',sheet.size,(60,60,60,255));bg.alpha_composite(sheet);bg.resize((sheet.width*4,sheet.height*4),0).save('/tmp/newvan4.png')
