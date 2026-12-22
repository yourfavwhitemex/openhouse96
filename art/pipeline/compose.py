import json,os,subprocess,sys
from post import *
from tex import *
import tex
from houses import *
from cast import C,PET
from face import face
from PIL import ImageDraw
THIN={'lampRoundFloor','umbrella','umbrellaB','fan','joshua','joshua2','coatRackStanding','agave','loungeChairRelax','tableCoffeeGlass','tableCoffeeGlassSquare','stoolBar','globe'}
SOL={'palm':(-5,5,-3,3),'palmS':(-5,5,-3,3),'palmB':(-5,5,-3,3),'tree':(-6,6,-4,4),'lemon':(-6,6,-4,4),'olive':(-6,6,-4,4),'joshua':(-7,7,-4,4),'joshua2':(-7,7,-4,4),'saguaro':(-7,7,-4,4),'umbrella':(-3,3,-2,2),'umbrellaB':(-3,3,-2,2),'agave':(-7,7,-3,3),'bedDog':None,'bedGoat':None,'bedCat':None,'bedCoon':None,'treats':None,'rugDoormat':None,'lampRoundFloor':(-4,4,-2,2),'rockS':(-5,5,-3,3)}
def jobs():
    J={}
    for h in H.values():
        th=h['theme']
        for room,fs in h['furn']:
            for f in fs:
                n=f[0]
                if n in('breakerx','cabinetTelevisionx'):continue
                rot=f[4] if len(f)>4 and not isinstance(f[4],str) else 0
                if n in G:J[n]={**G[n],'id':n}
                else:J[f'{th}_{n}_{rot}']=dict(id=f'{th}_{n}_{rot}',url=F+n+'.glb',map=TH[th],rot=rot,scale=SC.get(n,1))
        for o in h['out']:J[o[0]]={**G[o[0]],'id':o[0]}
    for n in('treats','floatP','floatD','fence_white','fence_rail')+tuple('car_'+x for x in('sedan','van','suv','taxi','truck','sports','hatch','lux')):
        J[n]={**(dict(prop='fence') if n=='fence_white' else dict(prop='rail') if n=='fence_rail' else G[n]),'id':n}
    for i,(n,kw) in enumerate([('laundry',{}),('laundry',{'v':1}),('laundry',{'v':2}),('sock',{}),('blocks',{}),('ball',{}),('duck',{}),('dino',{}),('dishes',{}),('mugs',{}),('pizza',{}),('cans',{}),('papers',{}),('bag',{}),('bookpile',{}),('shells',{}),('leaves',{}),('sandpile',{}),('tumble',{}),('flowers',{}),('cookies',{}),('dough',{}),('burnt',{}),('candle',{}),('art',{}),('balloons',{}),('box',{}),('puddle',{}),('poolball',{}),('vacuum',{}),('tapes',{}),('cds',{})]):
        k=n+(str(kw['v']) if 'v' in kw else '');J['i_'+k]=dict(id='i_'+k,prop=n,**kw)
    J['i_mud']=dict(id='i_mud',prop='puddle',c='#7a4a2a');J['i_spill']=dict(id='i_spill',prop='puddle',c='#e8784a');J['i_dust']=dict(id='i_dust',prop='sandpile',c='#d8a878')
    for k,(f,s) in dict(banana=('banana',.3),apple=('apple',.4)).items():pass
    return list(J.values())
if '--bake' in sys.argv:
    json.dump(jobs(),open('t4.json','w'));print(subprocess.run(['node','bake.js','t4.json','raw/set'],capture_output=True,text=True).stdout)
M=json.load(open('raw/set/meta.json'));MC=json.load(open('raw/cast/meta.json'))
cache={}
def spr(id):
    if id in cache:return cache[id]
    m=M[id];n=id.split('_')[1] if id.split('_')[0] in TH else id
    if n.startswith('i_'):m['dz']=.1
    a,s=down('raw/set',id,m,cover=.2 if n in THIN else .36 if n.startswith('i_') else .42)
    ys,xs=np.nonzero(a[...,3]);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    b=SOL[n] if n in SOL else tuple(m['base'])
    if n.startswith('bush'):b=(-11,11,-5,4)
    if n.startswith('i_'):b=None
    cache[id]=dict(img=a[y0:y1,x0:x1],dx=int(x0-m['ox']),dy=int(y0-m['oy']),sh=s,ox=m['ox'],oy=m['oy'],base=b,full=m['base']);return cache[id]
RUG={('bungalow','living'):(-4,20,84,44,('#a82c3a','#f0c878','#f4e2b8','#2a6a8a'),'persian'),('bungalow','bedroom'):(4,26,70,34,('#fff2dc','#f0a8b8','#f4c8d0','#fff2dc'),'shag'),('bungalow','kitchen'):(2,12,72,40,('#3a9a8c','#fff2dc','#f0b040','#fff2dc'),'stripe'),('bungalow','hall'):(0,10,24,58,('#a82c3a','#f0c878','#f4e2b8','#2a6a8a'),'persian'),
 ('ranch','great'):(-12,24,110,44,('#b83c28','#f0d8a0','#2a8a8a','#f0b040'),'zig'),('ranch','bedroom'):(-10,22,44,32,('#2a7a80','#f0d8a0','#e07038','#f0d8a0'),'zig'),('ranch','study'):(0,18,56,30,('#8a2c22','#f0c070','#2a6a70','#f0d8a0'),'persian'),('ranch','kitchen'):(-14,14,70,38,('#d85a34','#f8e4b8','#2a9088','#f0b040'),'stripe'),
 ('beach','living'):(-14,18,90,52,('#58b4e0','#ffffff','#ffffff','#ff9a80'),'stripe'),('beach','bedroom'):(2,24,60,28,('#ffffff','#ff9a80','#a8dcf0','#ff9a80'),'round'),('beach','bath'):(0,20,38,20,('#ff9a80','#ffffff','#ffd0c0','#ffffff'),'round'),('beach','hall'):(0,8,22,52,('#4aa4e0','#ffffff','#ffffff','#ffd070'),'stripe'),
 ('hills','lounge'):(-6,18,96,54,('#f4e4c8','#e8d0a8','#fff4e0','#fff'),'shag') if 0 else (-6,18,96,54,('#f4e4c8','#e8d0a8','#fff4e0','#e8d0a8'),'shag'),('hills','suite'):(2,28,76,34,('#d8502c','#fff0dc','#f0a030','#fff0dc'),'round'),('hills','kitchen'):(6,18,74,38,('#d8602c','#fff0dc','#3a3050','#fff0dc'),'stripe'),('hills','screen'):(-4,14,60,40,('#c8283c','#f0b040','#f4d080','#43305c'),'persian'),('hills','foyer'):(0,14,24,54,('#3c3448','#f0b040','#f4e4c8','#d8502c'),'zig')}
def blend(a,x0,y0,x1,y1,c,t):
    x0,y0=max(0,x0),max(0,y0);a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-t)+hx(c)*t
def put(a,x,y,b,al=None):
    h,w=b.shape[:2];Y0,X0=max(0,y),max(0,x);Y1,X1=min(a.shape[0],y+h),min(a.shape[1],x+w)
    if Y1<=Y0 or X1<=X0:return
    s=b[Y0-y:Y1-y,X0-x:X1-x]
    if al is None:a[Y0:Y1,X0:X1]=s
    else:
        m=al[Y0-y:Y1-y,X0-x:X1-x];a[Y0:Y1,X0:X1][m]=s[m]
INK='#2a1626'
def box(a,x,y,w,h,c):a[max(0,y):y+h,max(0,x):x+w]=hx(c)
def picture(a,x,y,k):
    w,h=[(16,12),(12,14),(18,11)][k%3];box(a,x-1,y-1,w+2,h+2,INK);box(a,x,y,w,h,['#f0b840','#fff4dc','#8a5230'][k%3]);box(a,x+2,y+2,w-4,h-4,['#6ab8e8','#ffb870','#5a4a8a'][k%3]);box(a,x+2,y+h-5,w-4,3,['#5cb046','#c85a4a','#2c2448'][k%3]);box(a,x+w-6,y+3,2,2,'#ffe860');blend(a,x-1,y+h+1,x+w+1,y+h+2,'#2a1040',.3)
def house(key):
    h=H[key];tex.seed(hash(key)%1000 if 0 else len(key)*7);W_,H_=h['W'],h['H'];th=h['theme'];x0,x1=h['house'];yA=h['yA'];fA=yA+CAP+WF;bA=fA+h['hA'];fB=bA+CAP+WF;bB=fB+h['hB'];bot=bB+CAP+36
    g={'lawn':lawn,'dirt':dirt,'sand':sand}[h['ground']];a=np.zeros((H_,W_,3));fy=h['fy'];ys=fy[1]+fy[3]
    a[:]=g(W_,H_) if h['ground']!='lawn' else lawn(W_,H_)
    # street
    a[ys:ys+3]=hx('#efe6d4');a[ys+3:ys+18]=slab(W_,15,sx=26,sy=30);a[ys+18:ys+21]=hx('#f4ecd8');a[ys+21:ys+23]=hx('#8a8494');a[ys+23:]=asphalt(W_,H_-ys-23)
    for x in range(6,W_,34):box(a,x,ys+44,18,2,'#f5d04a')
    # drive and walk
    dx,dw=h['drive'];wx,ww=h['walk']
    a[bot-2:ys+18,dx:dx+dw]=slab(dw,ys+18-bot+2,'#dcd6cc','#d0c8bc','#aaa094',32,30);box(a,dx-1,bot-2,1,ys-bot+4,'#9a9084');box(a,dx+dw,bot-2,1,ys-bot+4,'#9a9084')
    wk={'lawn':('#e8dcc4','#d8c8ac','#b0a088'),'dirt':('#c87a50','#b86c44','#8a4a30'),'sand':('#e0c090','#d4b07c','#a88450')}[h['ground']]
    a[bot-2:ys+4,wx:wx+ww]=tiles(ww,ys+6-bot,*wk,14,10)
    # yard specials
    yd=h['yard']
    if key=='beach':
        a[:44]=water(W_,44,'#2f9ed8','#2288c4','#8ae4f4');a[:14]=water(W_,14,'#1f7ec0','#186cac','#5ac0e4');a[42:46]=hx('#e8f8fa');a[46:54]=hx('#d8b878');speck(a[46:54],'#c8a464',.3)
        a[yA-34:yA,x0:x1]=deck(x1-x0,34,'#d8b888','#ccaa78','#9a7448');box(a,x0,yA-35,x1-x0,1,'#8a6844');put(a,x0,yA-34,deck(x1-x0,34,'#d8b888','#ccaa78','#9a7448'));wx2=100;a[60:yA-34,wx2:wx2+26]=deck(26,yA-94,'#e0c090','#d4b07c','#a88450')
    if key=='hills':
        yy,xx=np.mgrid[:54,:W_];t=yy/54.;sky=hx('#2a78e0')*(1-t[...,None])+hx('#ffcf8a')*t[...,None];d=((xx+yy)%2)*.06;t2=np.floor((t+d)*7)/7;sky=hx('#2f86e8')*(1-t2[...,None])+hx('#ffd49a')*t2[...,None];a[:54]=sky
        r=np.random.default_rng(5);m=34+4*np.sin(np.arange(W_)/31)+3*np.sin(np.arange(W_)/11);a[:54][yy>m[None]]=hx('#9a78b8');m2=41+3*np.sin(np.arange(W_)/23+2);a[:54][yy>m2[None]]=hx('#6a5a98')
        x=150
        while x<320:
            bw=int(r.integers(6,12));bh=int(r.integers(8,30));c=['#e8e4f0','#b8c4e0','#8a98c8','#d0b8d0'][int(r.integers(0,4))];box(a,x,48-bh,bw,bh,c);box(a,x+bw-2,48-bh,2,bh,'#7a78a8')
            for yw in range(50-bh,47,3):
                for xw in range(x+1,x+bw-2,2):
                    if r.random()<.6:a[yw,xw]=hx('#ffe890')
            x+=bw+int(r.integers(0,3))
        a[46:54]=lawn(W_,8,'#4a8a3a','#3f7c34','#6aa84a','#2f6228',0)
        px,py,pw,ph=h['pool'];a[yA:bot-20,316:W_-12]=slab(W_-12-316,bot-20-yA,'#ece0cc','#e0d2bc','#bca890',24,20);box(a,px-4,py-4,pw+8,ph+8,'#fff8ec');box(a,px-5,py-5,pw+10,1,'#a8947c');box(a,px-5,py+ph+4,pw+10,1,'#a8947c');a[py:py+ph,px:px+pw]=water(pw,ph);a[py:py+5,px:px+pw]=tiles(pw,5,'#3a78c8','#5a98e0','#2a5a9a',5,5);blend(a,px,py+5,px+pw,py+10,'#0a3a6a',.35);blend(a,px,py,px+4,py+ph,'#0a3a6a',.25)
    if key=='bungalow':
        a[yA-26:yA,84:200]=tiles(116,26,'#d87848','#c86438','#8a4228',14,10);box(a,83,yA-27,118,1,'#8a4228')
        a[yA:bot+4,342:372]=lawn(30,bot+4-yA,'#6cae30','#66a62e',stripe=0);
        for y in range(yA+4,bot,20):put(a,350,y,tiles(14,10,*wk,14,10))
    if key=='ranch':
        a[yA-24:yA,262:336]=deck(74,24,'#b87848','#a86c40','#6a3e24')
        a[yA+10:bot-10,344:418]=dirt(74,bot-20-yA,'#c89058','#b87e48','#8a5a34','#dcae78')
    # fences
    fn='fence_'+('rail' if h.get('fence')=='rail' else 'white');f=spr(fn);lit=[]
    def fence_v(x,ya,yb):
        c,c2=('#a8713c','#7a4c28') if fn=='fence_rail' else ('#fff6e4','#c8bca8')
        box(a,x-1,ya,5,yb-ya,INK);box(a,x,ya,3,yb-ya,c);box(a,x+2,ya,1,yb-ya,c2)
        for y in range(ya,yb,16):box(a,x-2,y,7,5,INK);box(a,x-1,y+1,5,3,c)
        blend(a,x+4,ya+3,x+9,yb+3,'#2a1040',.25)
    top=yd[1]
    if key!='beach':
        if key!='hills':
            for x in range(16,W_-12,32):put(a,x+f['dx']+16-0,top+f['dy']+8,f['img'][...,:3].astype(float),f['img'][...,3]>0)
        else:
            box(a,12,52,W_-24,2,INK);box(a,12,50,W_-24,2,'#f4f0ec')
            for x in range(14,W_-14,10):box(a,x,50,1,12,'#d8d4e0')
        fence_v(8,top,ys-2 if key!='hills' else ys-2);fence_v(W_-13,top,ys-2)
    # roof edge / exterior shell
    fw=x1-x0;capc,capd=h['cap'],h['capd']
    def capH(x,y,w):box(a,x,y,w,CAP,capc);box(a,x,y,w,1,INK);box(a,x,y+1,w,1,'#ffffff');box(a,x,y+CAP-1,w,1,capd)
    def capV(x,y,hh):box(a,x,y,6,hh,capc);box(a,x,y,1,hh,INK);box(a,x+5,y,1,hh,INK);box(a,x+1,y,1,hh,'#ffffff');box(a,x+4,y,1,hh,capd)
    blend(a,x1,yA+8,x1+10,bot,'#2a1040',.28);blend(a,x0,yA-3,x1,yA,'#2a1040',.15)
    rooms=[]
    for row,fy0,hh in(('A',fA,h['hA']),('B',fB,h['hB'])):
        for r in h[row]:
            id,name,rx,rw,fl,wl,tags=r;k=fl[0];args=fl[1:]
            fimg={'planks':planks,'carpet':carpet}[k](rw,hh,*args) if k in('planks','carpet') else tiles(rw,hh,args[0],args[1],args[2],args[3],args[4],args[5])
            a[fy0:fy0+hh,rx:rx+rw]=fimg;a[fy0-WF:fy0,rx:rx+rw]=wallface(rw,WF,wl[0],wl[1],wl[2])
            rooms.append(dict(id=id,name=name,x=rx,y=fy0,w=rw,h=hh,tags=tags,row=row))
            q=RUG.get((key,id))
            if q:
                im,al=rug(q[2],q[3],q[4],q[5]);X=rx+rw//2+q[0]-q[2]//2;Y=fy0+hh//2+q[1]-q[3]//2;Y=min(Y,fy0+hh-q[3]-2);blend(a,X+1,Y+q[3],X+q[2]+1,Y+q[3]+1,'#2a1040',.3) if q[5] not in('round',) else 0;put(a,X,Y,im,al)
            blend(a,rx,fy0,rx+rw,fy0+4,'#2a1040',.22);blend(a,rx,fy0+4,rx+rw,fy0+7,'#2a1040',.1);blend(a,rx,fy0,rx+5,fy0+hh,'#2a1040',.16)
    R={r['id']:r for r in rooms}
    for y,hh in((yA,CAP),(bA,CAP)):capH(x0,y,fw)
    for row,y0_,y1_ in(('A',yA,bA+CAP),('B',bA,bB)):
        rs=h[row];capV(x0,y0_,y1_-y0_);capV(x1-6,y0_,y1_-y0_)
        for r1,r2 in zip(rs,rs[1:]):capV(r2[2]-6,y0_+CAP-1,y1_-y0_-CAP+1)
    # south facade
    ec,es,ec2=h['ext'];a[bB+CAP:bot,x0:x1]=wallface(fw,36,ec,es,ec2,'#c8bca8' if key!='ranch' else '#9a6a44')
    rc=hx(h['roof']);
    for i,x in enumerate(range(x0-3,x1+3,6)):
        for q in range(6):
            if x+q<x1+3:
                s=[.72,1,1.12,1.05,.95,.8][q];a[bB-1:bB+CAP+3,x+q]=np.clip(rc*s,0,255);a[bB+CAP+3 if q in(1,2,3,4) else bB+CAP+2,x+q]=np.clip(rc*.6,0,255)
    box(a,x0-3,bB-2,fw+6,1,INK);blend(a,x0,bB+CAP+4,x1,bB+CAP+8,'#2a1040',.3);blend(a,x0,bot,x1+8,bot+5,'#2a1040',.25)
    grid=np.zeros((H_//4,W_//4),bool)
    def opn(x,y,w,hh):grid[max(0,-(-y//4)):(y+hh)//4,max(0,-(-x//4)):(x+w)//4]=True
    for r in rooms:opn(r['x']+2,r['y'],r['w']-4,r['h'])
    doors=[]
    def door(x,y,w,hh,room,kind):
        r=R[room];
        src=a[r['y']+8:r['y']+9,r['x']+8:r['x']+9]
        fl=[q for q in h['A']+h['B'] if q[0]==room][0][4];k=fl[0];args=fl[1:]
        im={'planks':planks,'carpet':carpet}[k](w,hh,*args) if k in('planks','carpet') else tiles(w,hh,*args[:6]);a[y:y+hh,x:x+w]=im
        if kind=='v':
            for X in(x-2,x+w):box(a,X,y,2,hh,'#fff4dc');box(a,X+(0 if X<x else 1),y,1,hh,INK)
            blend(a,x,y,x+w,y+hh-1,'#2a1040',.14);blend(a,x,y,x+4,y+hh,'#2a1040',.14)
        else:
            box(a,x,y-2,w,2,'#fff4dc');box(a,x,y+hh,w,2,'#fff4dc');box(a,x,y-3,w,1,INK);blend(a,x,y,x+w,y+4,'#2a1040',.25)
        doors.append((x,y,w,hh));opn(x,y-4 if kind=='v' else y,w,hh+8 if kind=='v' else hh)
    for r,_,x,w in h['dA']:door(x,yA,w,CAP+WF,r,'v')
    for r1,r2,x,w in h['AB']:door(x,bA,w,CAP+WF,r1,'v')
    for r1,r2,x,y,hh in h['hAx']:door(x,y,6,hh,r1,'h');grid[-(-y//4):(y+hh)//4,x//4-1:(x+6)//4+2]=True
    for r1,r2,x,y,hh in h['hBx']:door(x,y,6,hh,r1,'h');grid[-(-y//4):(y+hh)//4,x//4-1:(x+6)//4+2]=True
    fr,fx,fwid=h['front'];door(fx,bB-2,fwid,bot-bB+4,fr,'v')
    # open front door leaf, porch lamp, house number, facade windows
    box(a,fx+fwid+2,bB+10,8,bot-bB-11,INK);box(a,fx+fwid+3,bB+11,6,bot-bB-13,{'bungalow':'#8a4a28','ranch':'#2a8a8a','beach':'#ff8a70','hills':'#f0a030'}[key]);box(a,fx+fwid+7,bB+26,1,2,'#ffe060')
    box(a,fx-9,bB+14,5,8,INK);box(a,fx-8,bB+15,3,5,'#ffe890')
    ddx,ddw=h['drive']
    gx0,gx1=ddx+6,min(ddx+ddw-6,x1-8)
    if gx1-gx0>36: # garage door
        box(a,gx0-2,bB+11,gx1-gx0+4,bot-bB-12,INK);box(a,gx0-1,bB+12,gx1-gx0+2,bot-bB-13,'#fff8ec')
        for y in range(bB+13,bot-1,6):box(a,gx0,y,gx1-gx0,5,'#ece2d2');box(a,gx0,y+4,gx1-gx0,1,'#b8a890')
        for x in range(gx0+2,gx1-8,12):box(a,x,bB+14,9,3,'#5a7aa8')
    for x in range(x0+16,x1-30,44):
        if x+26<fx-12 or (x>fx+fwid+14 and x+26<gx0-4):
            box(a,x-1,bB+12,26,16,INK);box(a,x,bB+13,24,14,'#fff8ec');box(a,x+2,bB+15,20,10,'#3a68a8');box(a,x+3,bB+16,7,3,'#8ac8f0');box(a,x+11,bB+13,2,14,'#fff8ec');box(a,x-1,bB+28,26,2,'#d8c8b0');
            for q in range(x,x+24,3):box(a,q,bB+26,2,2,['#ff5a8a','#ffd62e','#4f9a3a'][(q//3)%3])
    # wall art where there's no window
    wins=[]
    for r,x in h['win']:wins.append(dict(room=r,x=x,y=yA+CAP+6))
    k=0
    for r in rooms:
        if r['row']=='B':
            for X in range(r['x']+14,r['x']+r['w']-20,52):
                if not any(d[0]-22<X<d[0]+d[2]+6 and d[1]<r['y']-10<d[1]+d[3] for d in doors) :picture(a,X,r['y']-29,k);k+=1
    opn(*[yd[0]+4,yd[1]+10,yd[2]-8,yd[3]-10+0]);opn(fy[0]+4,bot,fy[2]-8,ys-bot+16);sd=h['side'];opn(sd[0]+2,sd[1]-4,min(sd[2],W_-14-sd[0])-4,bot-sd[1]+12);opn(fx,bB-6,fwid,bot-bB+12)
    if h.get('pool'):
        p=h['pool'];grid[(p[1]-2)//4:(p[1]+p[3]+4)//4,(p[0]-2)//4:(p[0]+p[2]+4)//4]=False
    if key=='beach':grid[:60//4]=False
    items=[]
    def add(id,name,x,y,up=0,room=None):
        s=spr(id);b=s['base'];x,y=int(round(x)),int(round(y))
        if b and not up:grid[int(np.floor((y+b[2]+1)/4)):int(np.ceil((y+b[3])/4)),int(np.floor((x+b[0]+1)/4)):int(np.ceil((x+b[1]-1)/4))]=False
        z=y+(b[3] if b else s['full'][3]);it=dict(s=id,n=name,x=x,y=y,z=round(z,1),b=[round(float(v),1) for v in s['full']])
        if up:it['up']=up
        if room:it['room']=room
        if s['sh'] is not None and not up:
            m=s['sh'];yy,xx=np.nonzero(m);yy=yy+y-s['oy'];xx=xx+x-s['ox'];ok=(yy>=0)&(yy<H_)&(xx>=0)&(xx<W_);
            if room:
                r=R[room];ok&=(yy>=r['y'])&(yy<r['y']+r['h'])&(xx<r['x']+r['w'])
            a[yy[ok],xx[ok]]=a[yy[ok],xx[ok]]*.68+np.array([42,16,64])*.32*.75
        items.append(it);return it
    for room,fs in h['furn']:
        r=R[room]
        for f in fs:
            n,al,dx_,dy_=f[:4]
            if n in('breakerx','cabinetTelevisionx'):continue
            rot=f[4] if len(f)>4 and not isinstance(f[4],str) else 0;id=n if n in G else f'{th}_{n}_{rot}';b=spr(id)['full'] if n not in SOL or SOL[n] is None else SOL[n];b=spr(id)['full']
            X=r['x']+dx_-b[0];Y=r['y']+dy_-b[2]
            if al=='c':X=r['x']+r['w']/2+dx_-(b[0]+b[1])/2;Y=r['y']+r['h']/2+dy_-(b[2]+b[3])/2
            if al=='e':X=r['x']+r['w']+dx_-b[1]
            up=int(f[4][2:]) if len(f)>4 and isinstance(f[4],str) and f[4].startswith('up') else 0
            if n.startswith('television') and any(q[0].startswith('cabinetTelevision') and not q[0].endswith('x') for q in fs):
                pass
            q=add(id,n,X,Y,up,room)
            if up:q['z']=Y+16
    for o in h['out']:add(o[0],o[0],o[1],o[2])
    # treat jar on the hall side table
    st=[i for i in items if i['n'].startswith('sideTable')] or [i for i in items if i['n']=='desk']
    t=st[0];q=add('treats','treats',t['x'],t['y']+1,13,t['room']);q['z']=t['z']+.5
    return a,dict(id=key,name=h['name'],addr=h['addr'],W=W_,H=H_,rooms=rooms,win=wins,sprites=items,yard=list(yd),yA=yA,bot=bot,ys=ys,fy=[fy[0],bot,fy[2],ys-bot],drive=[dx,dw],walk=[wx,ww],front=[fx,bB,fwid],sign=list(h['sign']),pet=h['pet'],pool=h.get('pool'),dA=[[d[0],d[2],d[3]] for d in h['dA']],doors=[list(map(int,d)) for d in doors]),grid
if __name__=='__main__':
    for k in(sys.argv[1].split(',') if len(sys.argv)>1 and not sys.argv[1].startswith('--') else H):
        a,d,g=house(k);im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA');im.save(f'out/{k}_bg.png')
        for it in sorted(d['sprites'],key=lambda i:i['z']):
            s=spr(it['s']);x,y=it['x']+s['dx'],it['y']+s['dy']-it.get('up',0);t=Image.new('RGBA',im.size);t.paste(Image.fromarray(s['img']),(x,y));im.alpha_composite(t)
        m=MC['lauren_S0'];l,_=down('raw/cast','lauren_S0',m,inner=False);l=face(l,'lauren_S0',m);r=d['rooms'][0];im.alpha_composite(Image.fromarray(l),(r['x']+60,r['y']+20))
        if '--grid' in sys.argv:
            o=np.array(im);gg=np.kron(g,np.ones((4,4),bool))[:o.shape[0],:o.shape[1]];gg=np.pad(gg,((0,o.shape[0]-gg.shape[0]),(0,o.shape[1]-gg.shape[1])));o[~gg,0]=o[~gg,0]//2+127;im=Image.fromarray(o)
        im.resize((im.width*2,im.height*2),0).save(f'/tmp/h_{k}.png');print(k,im.size,g.mean())
