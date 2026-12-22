# builds src/data.js: sprite atlas, house backgrounds, floor plans, font and sounds
import sys;sys.argv=['x']
from compose import *
import base64,io,cv2,glob
from PIL import ImageFont
OUT='/home/claude/oh2/src/data.js'
S={}
for id in M:
    s=spr(id);S[id]=(s['img'],s['dx'],s['dy'])
for id,m in MC.items():
    a,_=down('raw/cast',id,m,inner=False);a=face(a,id,m);ys,xs=np.nonzero(a[...,3]);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;S[id]=(a[y0:y1,x0:x1],int(x0-m['ox']),int(y0-m['oy']))
# hand-drawn bits
def art(rows,pal):
    h,w=len(rows),max(map(len,rows));a=np.zeros((h,w,4),np.uint8)
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c in pal:a[y,x]=(*[int(v) for v in hx(pal[c])],255)
    return a
I='#22122a'
def win(open_,view):
    w,h=30,22;a=np.zeros((h,w,4),np.uint8);a[...,3]=255;A=a[...,:3];A[:]=hx(I);A[1:-1,1:-1]=hx('#fff6e2');A[3:-4,3:-3]=hx(I)
    if open_:
        sky={'yard':('#58b4f4','#8ad4ff','#5cae3a'),'desert':('#6cc0f4','#ffd9a0','#c8864c'),'sea':('#58b8f4','#a8e4ff','#2a92d0'),'city':('#4a94ec','#ffd49a','#8a6ab0')}[view]
        A[4:-5,4:-4]=hx(sky[0]);A[9:-5,4:-4]=hx(sky[1]);A[13:-5,4:-4]=hx(sky[2]);A[6,8:13]=hx('#ffffff');A[7,7:14]=hx('#ffffff');A[4:6,3:-3]=hx('#e8dcc4');A[4:-5,14:16]=hx('#fff6e2')
    else:
        for y in range(4,h-5):A[y,4:-4]=hx('#d8c8a8' if y%2 else '#a08c74')
        A[4:-5,15]=hx('#8a765e')
    A[-3:-1,1:-1]=hx('#e4d4b4');return a
for v in('yard','desert','sea','city'):S['win1_'+v]=(win(1,v),0,0)
S['win0']=(win(0,None),0,0)
# yard sign from Lauren's own open-house sign art
sg=Image.open('/home/claude/openhouse96/art/open_house_sign.png').convert('RGBA')
def small(w,h,box=None):
    im=sg.crop(box) if box else sg;im=im.resize((w,h),Image.LANCZOS);a=np.array(im);a[...,3]=np.where(a[...,3]>120,255,0);g=np.zeros((h+2,w+2,4),np.uint8);g[1:-1,1:-1]=a;m=g[...,3]>0;o=np.zeros_like(m)
    for d in((0,1),(1,0),(0,-1),(-1,0)):o|=np.roll(m,d,(0,1))
    g[o&~m]=(34,18,42,255);return g
b=small(34,43);S['sign']=(b,-18,-43)
lg=Image.open('/home/claude/openhouse96/art/remax_all_pro_logo.png').convert('RGBA');lg=lg.resize((60,74),Image.LANCZOS);l=np.array(lg);l[...,3]=np.where(l[...,3]>120,255,0);S['logo']=(l,0,0)
pt=Image.open('/home/claude/openhouse96/art/lauren_portrait.png').convert('RGBA').crop((20,0,150,120)).resize((65,60),Image.LANCZOS);p=np.array(pt);p[...,3]=np.where(p[...,3]>128,255,0);S['face_lauren']=(p,0,0)
PAL={'#':I,'w':'#fff6e2','r':'#e8384c','R':'#a81c3c','p':'#ff9ab0','y':'#ffd23a','o':'#f08a30','g':'#5cc84a','G':'#2f8a3a','b':'#4aa4f0','B':'#2a5ab8','k':'#4a3a5a','s':'#b8b0c8','t':'#c08a52','T':'#8a5230'}
IC=dict(
 heart=[' ## ## ','#pr#rr#','#prrrr#','#rrrrR#',' #rrR# ','  #R#  ','   #   '],
 broken=[' ## ## ','#sk#ss#','#ss#sk#','#sk#sk#',' #s#k# ','  #k#  ','   #   '],
 q=[' ##### ','#yyyyy#','#y###y#',' # #yy#','  #yy# ','  #y#  ','   #   ','  #y#  ','   #   '],
 ex=['  ###  ','  #r#  ','  #r#  ','  #r#  ','  #r#  ','  ###  ','  #r#  ','  ###  '],
 star=['    #    ','   #y#   ','   #y#   ','####y####','#yyyyyyo#',' #yyyyo# ','  #yyo#  ',' #yo#oo# ',' ##   ## '],
 star0=['    #    ','   #k#   ','   #k#   ','####k####','#kkkkkkk#',' #kkkkk# ','  #kkk#  ',' #kk#kk# ',' ##   ## '],
 check=['      ##','     #g#','##  #gG#','#g##gG# ','#ggggG# ',' #ggG#  ','  #G#   ','   #    '],
 lock=['  ####  ',' #s##s# ',' #s  #s#',' ###### ','#yyyyyo#','#yy##yo#','#yy##yo#','#ooooooo'[:8],' ###### '],
 note=['  #####','  #www#','  #w#w#','  #w#w#',' ##w#w#','#ww#ww#','#ww#ww#',' ## ## '],
 clock=['  ####  ',' #wwww# ','#ww#www#','#ww#www#','#ww###w#','#wwwwww#',' #wwww# ','  ####  '],
 bolt=['   ### ','  #yy# ',' #yy#  ','#yyyy# ',' ##yy# ','  #y#  ',' #y#   ',' ##    '],
 coin=[' ##### ','#yyyyy#','#yo#oy#','#y###y#','#yo#oy#','#ooooo#',' ##### '],
 arrow=['   #   ','  #y#  ',' #yyy# ','#yyyyy#','###y###','  #y#  ','  ###  '],
 hanger=['   ##    ','   #b#   ','    #    ','  ##b##  ',' #bb#bb# ','#bbbbbbb#','######### '[:9]],
 toy=[' ##### ','#rr#yy#','#rr#yy#','#######','#bb#gg#','#bb#gg#',' ##### '],
 dish=[' ##### ','#wwwww#','#wbbbw#','#wbwbw#','#wbbbw#','#wwwww#',' ##### '],
 can=['#######','#sssss#','#######',' #sks# ',' #sks# ',' #sks# ',' ##### '],
 book=['#######','#rrr#w#','#rrr#w#','#ryr#w#','#rrr#w#','#rrr#w#','#######'])
for k,r in IC.items():S['ic_'+k]=(art(r,PAL),0,0)
# bitmap font: PixelOperator8 (CC0)
FD='/home/claude/x/ui/v/brackeys_platformer_assets/brackeys_platformer_assets/fonts/'
font={}
for tag,f in(('f','PixelOperator8.ttf'),('b','PixelOperator8-Bold.ttf')):
    ft=ImageFont.truetype(FD+f,8);chars=[chr(c) for c in range(33,127)]+['é','’','…'];W=0;gl=[]
    for c in chars:
        w=max(1,int(round(ft.getlength(c))));im=Image.new('L',(w+2,12));ImageDraw.Draw(im).text((0,1),c,255,font=ft);g=np.array(im)>110;xs=np.nonzero(g.any(0))[0];w2=(xs.max()+1) if len(xs) else w;gl.append((c,g[:,:w2],w))
    tot=sum(g.shape[1] for _,g,_ in gl);im=np.zeros((12,tot,4),np.uint8);x=0;mp={}
    for c,g,w in gl:im[:,x:x+g.shape[1]][g]=(255,255,255,255);mp[c]=[x,g.shape[1],w];x+=g.shape[1]
    font[tag]=dict(h=12,m=mp,sp=int(round(ft.getlength(' '))));font[tag]['im']=im
def b64(im,**k):
    b=io.BytesIO();im.save(b,'PNG',**k);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def quant(rgba,n=255):
    m=rgba[...,3]>0;px=rgba[m][:,:3].astype(np.float32);u,inv,c=np.unique(px,axis=0,return_inverse=True,return_counts=True)
    if len(u)>n:
        cv2.setRNGSeed(1);rep=np.repeat(u,np.clip((c**.5).astype(int),1,60),0);_,_,cen=cv2.kmeans(rep,n,None,(3,14,.5),1,cv2.KMEANS_PP_CENTERS)
        d=np.concatenate([((u[i:i+2000,None]-cen[None])**2).sum(2).argmin(1) for i in range(0,len(u),2000)])
    else:cen=u;d=np.arange(len(u))
    ix=np.zeros(rgba.shape[:2],np.uint8);ix[m]=d[inv.ravel()]+1;im=Image.fromarray(ix,'P');pal=[0,0,0]+[int(v) for c in cen for v in c];im.putpalette(pal+[0]*(768-len(pal)));return im
def pack(ids,W=1024):
    ids=sorted(ids,key=lambda i:-S[i][0].shape[0]);x=y=rh=0;pos={}
    for i in ids:
        h,w=S[i][0].shape[:2]
        if x+w+1>W:x=0;y+=rh+1;rh=0
        pos[i]=(x,y);x+=w+1;rh=max(rh,h)
    a=np.zeros((y+rh,W,4),np.uint8);mp={}
    for i,(x,y) in pos.items():im=S[i][0];a[y:y+im.shape[0],x:x+im.shape[1]]=im;mp[i]=[x,y,im.shape[1],im.shape[0],S[i][1],S[i][2]]
    return a,mp
a,mp=pack(list(S));at=b64(quant(a),transparency=0);print('atlas',a.shape,len(at)//1024,'KB',len(mp))
HS=[]
for k in H:
    bg,d,g=house(k);im=Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).quantize(256,method=Image.MEDIANCUT,dither=Image.NONE);d['bg']=b64(im);tex.seed(3);gt={'lawn':lambda:lawn(96,96,'#68ab30','#68ab30',stripe=0),'dirt':lambda:dirt(96,96),'sand':lambda:fill(96,96,'#f0d598')}[H[k]['ground']]();gt=speck(gt,'#d0a860',.02,.5) if H[k]['ground']=='sand' else gt;d['tile']=b64(Image.fromarray(np.clip(gt,0,255).astype(np.uint8)).quantize(32));d['gw'],d['gh']=g.shape[1],g.shape[0];bits=np.packbits(g.ravel());d['grid']=base64.b64encode(bits.tobytes()).decode();print(k,len(d['bg'])//1024,'KB');HS.append(d)
fo={}
for t,f in font.items():fo[t]=dict(h=f['h'],m=f['m'],sp=f['sp'],src=b64(Image.fromarray(f['im'])))
from PIL import Image as _I
po=_I.open('/home/claude/openhouse96/press/poster.png').convert('RGB').resize((470,835),_I.LANCZOS).quantize(256,method=_I.MEDIANCUT,dither=_I.NONE)
# sounds
SR='/home/claude/x/audio/hap/SFX/';os.makedirs('snd',exist_ok=True)
def enc(n,src,t=None,br='40k',ss=0,af='',ar=22050):
    o=f'snd/{n}.mp3'
    if not os.path.exists(o):
        fl=(af+',' if af else '')+(f'afade=t=out:st={max(0,t-.06)}:d=0.06' if t else 'anull');subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),*(['-t',str(t)] if t else []),'-i',src,'-af',fl,'-ac','1','-ar',str(ar),'-b:a',br,o],check=True)
    return base64.b64encode(open(o,'rb').read()).decode()
A2='/home/claude/x/a2/';snd={}
for n,f,t in [('pop','Actions/Touch02.wav',.3),('plink','Actions/Collect_Point.wav',.6),('big','Actions/Collect_Big_Point_2.wav',1.1),('room','Win_Lose/Checkpoint.wav',1.6),('crash','Firepower/Hit_Enemy_01.wav',.6),('warn','Environment/Alarm1.wav',.9),('jump','Actions/Jump.wav',.4),('sell','Win_Lose/High_Score.wav',3),('lose','Win_Lose/Life_Lose.wav',1.6),('start','Menu/Start_Game.wav',1.6),('sel','Menu/Menu_Select.wav',.4),('dash','Actions/Booster.wav',.35),('nope','Menu/UI_error.wav',.5),('slip','Actions/Roll.wav',.8),('love','Win_Lose/Life_Gain.wav',.8),('talk','Speech/Text_Short.wav',.35),('coin','Actions/Collect_Point_2.wav',.6),('lvl','Win_Lose/Level_Complete.wav',3),('bark','Speech/Animal_Vowel_1.wav',.4),('bleat','Speech/Animal_Vowel_3.wav',.5),('v1','Speech/Character_Vowel_1.wav',.3),('v2','Speech/Character_Vowel_2.wav',.3),('v3','Speech/Character_Vowel_3.wav',.3),('whoosh','Actions/Booster2.wav',.6)]:snd[n]=enc(n,SR+f,t)
for n in('stc1','stc2','stg1','stg2','stw1','stw2','click','spray'):snd[n]=base64.b64encode(open(f'/home/claude/x/snd2/{n}.mp3','rb').read()).decode()
snd['m_stage']=enc('m_stage',A2+'Music Loop 5/Music_Loop_5_Full.wav',None,'40k');snd['m_show']=enc('m_show',A2+'Music Loop 7/Music_Loop_7_Full.wav',None,'40k');snd['m_title']=enc('m_title',A2+'Music Loop 3/Music_Loop_3_Full.wav',None,'40k')
print('sound',sum(map(len,snd.values()))//1024,'KB')
js='// generated by art/pack.py\nconst DATA='+json.dumps(dict(atlas=at,spr=mp,houses=HS,font=fo,poster=b64(po)),separators=(',',':'),default=lambda o:o.item() if hasattr(o,'item') else str(o))+';\n/* Sounds: HAP 8-Bit SFX & Music Pack V2 (Hunter Audio Production), licensed for use inside this game only. Footsteps: Hazard Pay. Spray: Weather Elements by Helton Yan, CC BY 4.0. Click: Kenney, CC0. */\nconst SND='+json.dumps(snd,separators=(',',':'))+';\n'
open(OUT,'w').write(js);print(len(js)//1024,'KB total')
