import numpy as np
def hx(h):return np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
rng=np.random.default_rng(96)
def seed(n):
    global rng;rng=np.random.default_rng(n)
def fill(w,h,c):return np.broadcast_to(hx(c),(h,w,3)).copy()
def mix(a,b,t):return a*(1-t)+b*t
def speck(a,c,p,t=.5):
    m=rng.random(a.shape[:2])<p;a[m]=mix(a[m],hx(c),t);return a
def planks(w,h,c,c2,dark,ph=7,ln=46):
    a=fill(w,h,c);L,D=hx(c),hx(dark);tones=[mix(L,hx(c2),t) for t in(0,.25,.5,.75,1)]
    for r in range(0,h,ph):
        x=-int(rng.integers(0,ln))
        while x<w:
            l=int(rng.integers(ln*.6,ln*1.3));t=tones[rng.integers(0,5)];x0,x1=max(0,x),min(w,x+l)
            if x1>x0:
                a[r:r+ph,x0:x1]=t;a[r:r+1,x0:x1]=mix(t,np.array([255,240,200]),.18)
                for _ in range(max(1,(x1-x0)//16)):
                    gx=int(rng.integers(x0,x1));gl=int(rng.integers(3,11));gy=r+int(rng.integers(2,ph-1))
                    if gy<h:a[gy:gy+1,gx:min(x1,gx+gl)]=mix(t,D,.28)
                if x1<w:a[r:r+ph,x1-1:x1]=mix(t,D,.7)
            x+=l
        if r+ph-1<h:a[r+ph-1]=mix(a[r+ph-1],D,.55)
    return a
def tiles(w,h,c,c2,grout,s=12,sy=None,check=False,var=.12):
    sy=sy or max(4,int(s*.75));a=fill(w,h,grout)
    for j,y in enumerate(range(0,h,sy)):
        for i,x in enumerate(range(0,w,s)):
            t=hx(c2) if (check and (i+j)%2) else hx(c)
            if not check:t=mix(t,hx(c2),rng.random())
            t=np.clip(t*(1+var*(rng.random()-.5)),0,255);b=a[y:y+sy-1,x:x+s-1];b[:]=t
            b[:1]=mix(t,np.array([255,250,230]),.3)
            if b.shape[1]>2:b[:,:1]=mix(t,np.array([255,250,230]),.18)
            if b.shape[0]>3 and b.shape[1]>3 and rng.random()<.2:b[int(rng.integers(1,b.shape[0]-1)),int(rng.integers(1,b.shape[1]-1))]=mix(t,hx(grout),.4)
    return a
def carpet(w,h,c,c2):
    a=fill(w,h,c);yy,xx=np.mgrid[:h,:w];m=((xx+yy*2)%4==0);a[m]=mix(a[m],hx(c2),.4);speck(a,c2,.12,.55);speck(a,'#ffffff',.04,.2);return a
def lawn(w,h,c='#74b833',c2='#5fa42a',lt='#93d048',dk='#478a22',stripe=22,flowers=.0009):
    a=fill(w,h,c);yy,xx=np.mgrid[:h,:w]
    if stripe:a[((xx+yy//2)//stripe)%2==1]=hx(c2)
    n=int(w*h*.02)
    for _ in range(n):
        x,y=int(rng.integers(0,w)),int(rng.integers(1,h));k=rng.random();a[y,x]=hx(dk) if k<.5 else hx(lt)
        if k<.25:a[y-1,x]=mix(a[y-1,x],hx(dk),.6)
        if .5<k<.7:a[y-1,min(w-1,x+1)]=hx(lt)
    for _ in range(int(w*h*flowers)):
        x,y=int(rng.integers(1,w-1)),int(rng.integers(1,h-1));a[y,x]=hx(['#ffffff','#ffe23a','#ff9ac0'][int(rng.integers(0,3))])
    return a
def dirt(w,h,c='#dba266',c2='#cc8f52',dk='#a86a38',lt='#efc088'):
    a=fill(w,h,c)
    for _ in range(int(w*h/260)):
        x,y,r=int(rng.integers(0,w)),int(rng.integers(0,h)),int(rng.integers(3,11));yy,xx=np.mgrid[:h,:w] if w*h<6000 else np.ogrid[:h,:w];m=((xx-x)**2+((yy-y)*2)**2)<r*r;a[np.broadcast_to(m,(h,w))]=hx(c2) if rng.random()<.6 else mix(hx(c),hx(lt),.4)
    speck(a,dk,.012,.7);speck(a,lt,.02,.8)
    for _ in range(int(w*h/900)):
        x,y=int(rng.integers(0,w-3)),int(rng.integers(0,h-2));a[y,x:x+2]=hx(lt);a[y+1,x:x+2]=hx(dk)
    return a
def sand(w,h,c='#f5dca0',c2='#ebcb86',dk='#d0a860',lt='#fff0c4'):
    a=fill(w,h,c);yy,xx=np.mgrid[:h,:w];r=(yy*1.+3*np.sin(xx/13+yy/31)+2*np.sin(xx/5.3))%11;a[r<1.2]=hx(c2);a[(r>5)&(r<6)&((xx//3)%3>0)]=mix(hx(c),hx(lt),.6);speck(a,dk,.01,.7);speck(a,lt,.015,.9);return a
def slab(w,h,c='#d8d0c0',c2='#cbc2b2',line='#a89e90',sx=34,sy=26):
    a=fill(w,h,c);speck(a,c2,.12,.7);speck(a,line,.01,.6);a[::sy]=hx(line);a[1::sy]=mix(hx(c),np.array([255.,255,255]),.4);a[:,::sx]=hx(line);return a
def deck(w,h,c,c2,dark):return planks(w,h,c,c2,dark,6,90)
def asphalt(w,h):
    a=fill(w,h,'#4c4a5c');speck(a,'#3c3a4c',.2,.6);speck(a,'#6a687c',.05,.6);return a
def water(w,h,c='#37b8e0',c2='#2aa0d0',lt='#a8f0fa'):
    a=fill(w,h,c);yy,xx=np.mgrid[:h,:w];v=np.sin(xx/7+np.sin(yy/5)*1.6)+np.sin(yy/4+np.sin(xx/9)*2);a[v>1.25]=hx(lt);a[v<-1.1]=hx(c2);return a
def wallface(w,h,c,style='plain',c2=None,base='#fff4dc',rail=None):
    a=fill(w,h,c);C=hx(c);D=mix(C,np.array([60.,30,80]),.24);c2=hx(c2) if c2 else mix(C,np.array([255.,250,230]),.3)
    if style=='stripe':
        for x in range(0,w,8):a[:,x:x+3]=c2
    if style=='dots':a[3::8,2::8]=c2;a[4::8,2::8]=c2;a[3::8,3::8]=c2;a[7::8,6::8]=c2;a[8::8,6::8]=c2;a[7::8,7::8]=c2
    if style=='diamond':
        yy,xx=np.mgrid[:h,:w];a[((xx+yy)%10==0)|((xx-yy)%10==0)]=c2
    if style=='brick':
        for j,y in enumerate(range(0,h,5)):
            a[y]=c2
            for x in range((j%2)*5,w,10):a[y:y+5,x]=c2
    if style=='panel':
        for x in range(0,w,9):a[:,x]=D;a[:,x+1:x+2]=c2
    if style=='stucco':speck(a,'#ffffff',.06,.35);speck(a,'#6a4a5a',.05,.2)
    if style=='siding':
        for y in range(0,h,5):a[y]=mix(C,np.array([255.,255,255]),.35);a[min(h-1,y+4)]=D
    a[:2]=mix(a[:2],np.array([50.,24,70]),.4);a[2:4]=mix(a[2:4],np.array([50.,24,70]),.16)
    if rail:a[h-15]=hx(rail);a[h-14:h-4]=mix(a[h-14:h-4],hx(rail),.65);a[h-14]=mix(hx(rail),np.array([60.,30,70]),.35)
    if base:a[h-4:]=hx(base);a[h-4]=mix(hx(base),np.array([255.,255,255]),.5);a[h-1]=mix(hx(base),np.array([70.,40,80]),.45);a[h-5]=mix(a[h-5],np.array([50.,24,70]),.3)
    return a
def rug(w,h,pal,style='persian'):
    A,B,C,D=[hx(c) for c in pal];a=np.zeros((h,w,3));a[:]=A;a[2:-2,2:-2]=B;a[3:-3,3:-3]=A;yy,xx=np.mgrid[:h,:w]
    if style=='persian':
        a[6:-6,6:-6]=C;a[7:-7,7:-7]=A
        m=(yy>2)&(yy<6)|(yy>=h-6)&(yy<h-3);a[m&(xx%6<3)&(xx>3)&(xx<w-4)]=D;m=(xx>2)&(xx<6)|(xx>=w-6)&(xx<w-3);a[m&(yy%6<3)&(yy>3)&(yy<h-4)]=D
        d=np.abs(xx-(w-1)/2)/(w*.33)+np.abs(yy-(h-1)/2)/(h*.36);a[d<1]=C;a[d<.86]=A;a[d<.6]=D;a[d<.4]=B;a[d<.2]=C
        for cx,cy in((.18,.25),(.82,.25),(.18,.75),(.82,.75)):
            d=np.abs(xx-w*cx)/6+np.abs(yy-h*cy)/4;a[d<1]=C;a[d<.4]=D
    if style=='stripe':
        for i,x in enumerate(range(4,w-4,5)):a[3:-3,x:x+5]=[A,C,D,C][i%4]
    if style=='zig':
        z=(yy+np.abs((xx%16)-8))%14;a[3:-3,3:-3]=np.where((z<3)[...,None],C,np.where((z>8)[...,None]&(z<10)[...,None],D,A))[3:-3,3:-3]
    if style=='shag':
        r=rng.random((h,w));a[r<.3]=B;a[r>.8]=C
    f=np.zeros((h,w),bool);a[(xx+yy*3)%5==0]*=.95
    al=np.ones((h,w),bool)
    if style=='round' or style=='shagr':
        d=((xx-(w-1)/2)/(w/2))**2+((yy-(h-1)/2)/(h/2))**2;al=d<=1;a[:]=A;a[d<.8]=B;a[d<.6]=A;a[d<.42]=C;a[d<.2]=D
    return a,al
