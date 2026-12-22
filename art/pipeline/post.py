import json,sys,os,numpy as np
from PIL import Image
SS=4
def load(f):return np.asarray(Image.open(f).convert('RGBA'))
def down(raw,id,m,outline=True,inner=True,quant=None,cover=.42):
    a=load(f'{raw}/{id}.color.png');W,H=m['W'],m['H']
    b=a.reshape(H,SS,W,SS,4).transpose(0,2,1,3,4).reshape(H,W,SS*SS,4)
    al=(b[...,3]>127);cov=al.mean(2);mask=cov>=cover
    # majority colour in each block
    key=(b[...,0].astype(np.int64)>>2)<<12|(b[...,1].astype(np.int64)>>2)<<6|(b[...,2].astype(np.int64)>>2);key=np.where(al,key,-1)
    out=np.zeros((H,W,4),np.uint8)
    ys,xs=np.nonzero(mask)
    for y,x in zip(ys,xs):
        k=key[y,x];u,c=np.unique(k[k>=0],return_counts=True);w=u[c.argmax()];i=np.nonzero(k==w)[0][0];out[y,x,:3]=b[y,x,i,:3];out[y,x,3]=255
    if inner:
        nd=load(f'{raw}/{id}.nd.png').reshape(H,SS,W,SS,4)[:,1,:,1,:].astype(float);z=nd[...,2]/255*12;n=nd[...,:2]/255
        e=np.zeros((H,W),bool);nx=np.zeros((H,W),bool)
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            s=np.roll(z,(-dy,-dx),(0,1));ms=np.roll(mask,(-dy,-dx),(0,1));e|=mask&ms&((z-s)>m.get('dz',.13))
        for dy,dx in((1,0),(0,1)):
            s=np.roll(n,(-dy,-dx),(0,1));ms=np.roll(mask,(-dy,-dx),(0,1));nx|=mask&ms&(np.abs(n-s).sum(2)>.55)
        c=out[...,:3].astype(float);c=np.where(e[...,None],c*.62+np.array([26,10,40])*.25,c)
        hl=nx&~e;c=np.where(hl[...,None],np.minimum(255,c*1.06+8),c);out[...,:3]=c.astype(np.uint8)
    if quant is not None:out[...,:3]=np.where(mask[...,None],quant(out[...,:3]),0)
    if outline:
        g=np.zeros((H,W),bool)
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):g|=np.roll(mask,(dy,dx),(0,1))
        g&=~mask;out[g]=(34,18,38,255);mask=mask|g
    sh=None
    f=f'{raw}/{id}.shadow.png'
    if os.path.exists(f):
        s=load(f)[...,3].reshape(H,SS,W,SS).mean((1,3))>110;sh=s
    return out,sh
