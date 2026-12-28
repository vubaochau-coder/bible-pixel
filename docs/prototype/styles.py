import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
import draw as D
from draw import W,H,X,Y,hx,pm,lm,el
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
base=D.bush(0)
# A flat: no dithering, fewer tones
op=D.C.paint
def flat(s,m,ramp,v,d=1):
    r=ramp.split(); k=r if len(r)<4 else [r[0],r[len(r)//2],r[-1]] if len(r)<6 else r[::2]
    op(s,m,' '.join(k),v,0)
D.C.paint=flat; _n=D.noise; D.noise=lambda a,b,c:_n(a,b*2.2,c*2.2)
A=D.bush(0); D.C.paint=op; D.noise=_n
# B 4-colour handheld, half resolution
s=np.array(Image.fromarray(base).resize((W//2,H//2),Image.BOX)).astype(float)@[.35,.5,.15]
s=(np.argsort(np.argsort(s.ravel()))/s.size).reshape(s.shape)*.45+np.clip(s/235,0,1)*.6
b=np.tile(D.B,(H//8+1,W//8+1))[:H//2,:W//2]
G=np.array(hx('1d2b2a 3f6650 8fae5d e6eeb0'))[np.clip((s*3+(b-.5)*.55+.35).astype(int),0,3)].astype(np.uint8)
G=G.repeat(2,0).repeat(2,1)
# C stained glass
lab=np.zeros((H,W),int);col=np.zeros((H,W,3));k=[1]
r=np.random.RandomState(3)
def region(m,ramp,cell,rays=False):
    c=np.array(hx(ramp),float)
    if rays:
        a=np.arctan2(Y-122,X-132);R=np.hypot(X-132,Y-122);ring=np.digitize(R,[44,64,88,116,150]);sec=((a+ring*.11)/(math.pi/11)).astype(int)+20
        ids=ring*100+sec
    else:
        ys,xs=np.nonzero(m);n=max(1,len(ys)//cell);q=r.choice(len(ys),n,False)
        ids=np.argmin([(X-xs[i])**2+(Y-ys[i])**2 for i in q],0)
    for i in np.unique(ids[m]):
        z=m&(ids==i);k[0]+=1;lab[z]=k[0]
        if rays: col[z]=c[min(len(c)-1,i//100)]*(1.1 if i%2 else .85)
        else: col[z]=c[r.randint(len(c))]
region(np.ones((H,W),bool),'e8a13c c9503f 8a2f5c 4a2f7c 25317a 182560',0,True)
region(pm([(0,95),(28,70),(52,40),(66,30),(84,46),(112,82),(120,150),(0,150)]),'3b4a94 4d5fae 5b3f8c 2f3b7c',420)
region(pm([(0,150),(60,143),(120,146),(180,140),(180,200),(0,200)]),'8a5a2c a8742f 6e7a3a c08a3a 5a6a38',260)
region(pm([(132,48),(142,70),(152,60),(160,92),(168,96),(164,140),(148,158),(116,158),(99,140),(96,104),(106,92),(112,66),(122,76)]),'e0402c f0662a d92f35',170)
region(pm([(132,74),(142,94),(152,92),(154,136),(142,152),(122,152),(109,136),(112,96),(122,98)]),'ffb52e ffd34a ffe88a',150)
region(el(66,127,24,24),'f7c948 ffdf7a',300)
region(pm([(56,139),(66,137),(73,143),(76,156),(88,170),(88,186),(38,186),(36,181),(45,170),(48,154)]),'b03a48 c9505a 962f50',190)
region(pm([(54,138),(64,137),(66,146),(60,160),(53,186),(30,186),(45,166),(48,150)]),'2f58b8 3f74d0 27469a',200)
region(pm([(60,144),(68,143),(83,139),(90,131),(96,135),(89,147),(74,155),(63,155)]),'d0626a',900)
region(pm([(89,132),(90,122),(94,118),(98,122),(97,135)]),'f3c79a',900)
region(el(68,127,9,11),'f3c79a',900)
region(pm([(64,130),(77,131),(77,139),(72,149),(64,140)]),'f4f1e4',900)
region(pm([(76,118),(69,113),(61,114),(55,121),(51,146),(61,147),(64,135),(65,124),(76,122)]),'e6e0cf cfd4d8',190)
light=.86+.3*D.fbm(9,14,14)+np.clip(1-np.hypot(X-132,Y-115)/120,0,1)*.25
V=np.clip(col*light[...,None],0,255)
V=(V//17*17).astype(np.uint8)
e=np.zeros((H,W),bool);e[:,1:]|=lab[:,1:]!=lab[:,:-1];e[1:]|=lab[1:]!=lab[:-1]
V[e]=(20,16,30)
for p in([(132,156),(132,120),(126,98)],[(132,146),(115,122)],[(132,138),(150,114)],[(132,124),(142,100)]): V[lm(p,3)]=(60,30,40)
for x,y in((126,97),(115,121),(150,113),(142,99),(121,130),(143,122),(132,112),(109,117),(154,106)):
    m=el(x,y,4.4,3.2);V[m]=(20,16,30);V[el(x,y,3.2,2)]=(98,176,72)
V[el(72,125,1.2,1)]=(20,16,30)
V[(X<4)|(X>W-5)|(Y<4)|(Y>H-5)]=(20,16,30)
# D chibi RPG, drawn at half size
w,h=90,100;R=np.zeros((h,w,3),np.uint8);r=np.random.RandomState(1)
R[:]=hx('d9b36c')[0]
for i in range(150):
    x,y=r.randint(0,w-2),r.randint(0,h);R[y,x:x+2]=hx(['c79c58','e8c883'][i%2])[0]
def spr(txt,x,y,pal,flip=False):
    for j,l in enumerate(txt.split()):
        if flip:l=l[::-1]
        for i,ch in enumerate(l):
            if ch in pal and 0<=y+j<h and 0<=x+i<w:R[y+j,x+i]=hx(pal[ch])[0]
def disc(cx,cy,rx,ry,c):
    y,x=np.mgrid[0:h,0:w];R[((x-cx)/rx)**2+((y-cy)/ry)**2<=1]=hx(c)[0]
for x in range(0,w,15): # cliff
    y0=20+(x//15%2)*2
    R[:y0,x:x+15]=hx('8a5a44')[0];R[:y0-9,x:x+15]=hx('b57c58')[0];R[y0-10:y0-8,x:x+15]=hx('d9a070')[0];R[y0-8:y0,x]=hx('5f3b38')[0];R[y0-6:y0,x+7]=hx('74483c')[0];R[y0:y0+2,x:x+15]=hx('a67c4a')[0]
for x,y in((8,37),(80,64),(14,68),(76,30)):
    disc(x,y+2,6,3,'b08a50');disc(x,y,5.5,4.2,'5f4a50');disc(x-.5,y-.8,4.4,3.1,'94808a');disc(x-1.5,y-1.8,2,1.2,'c4b4b4')
for rr,c in((19,'e8c06a'),(14,'f4d27c')): disc(60,48,rr,rr*.6,c)
for x,y,a,b in((60,38,11,13),(53,41,6,9),(67,41,6,9),(60,28,5,8),(54,32,3,6),(66,32,3,6)): disc(x,y,a,b,'d8402f')
for x,y,a,b in((60,40,9,10),(60,32,3.4,7),(54,42,4,6),(66,42,4,6)): disc(x,y,a,b,'f7922f')
for x,y,a,b in((60,43,6,7),(60,37,2.4,5)): disc(x,y,a,b,'ffe070')
for x,y in((54,38),(66,38),(60,33),(57,44),(64,45),(51,44),(69,44),(60,40)):
    disc(x,y,2.6,2,'2f6b3a');disc(x-.4,y-.6,1.7,1,'6fb84a')
R[46:53,59:61]=hx('5f3428')[0]
mo='''....kkkkkkk.....
...kwwwwwwwk....
..kwwwwwwwwwk...
..kwrrrrrrrrk...
..kwwsssssssk...
.kwwssskssksk...
.kwwssskssksk...
.kwwsbbbbbbsk...
.kwwkbbbbbbbk...
..kkbbbbbbbkkk..
..kuubbbbbkmssk.
.kuuumbbbkmmssk.
.kuuummbkmmmkk..
.kuuurrrrrrk....
.kuuummmmmmk....
.kuuummmmmmk....
.kuummmmmmmk....
..kkkkkkkkk.....
...ksk.ksk......
...kkk.kkk......'''
disc(34,59,7,2.4,'b08a50')
spr(mo,26,39,dict(k='2a1a30',w='efe3cf',r='c2413f',s='eeb07c',b='ffffff',u='3a4fa0',m='b5533f'))
sh='''..kkkkkkk....
.kwwwwwwwkkk.
kwwwwgwwwkssk
kwgwwwwwwskks
kwwwwwgwwssss
kwwgwwwwwkkk.
.kwwwwwwwk...
..kkkkkkk....
..kk..kk.....'''
P=dict(k='2a1a30',w='fff6e4',g='dccdb8',s='6b5058')
for x,y,f in((8,49,False),(14,24,False),(70,52,True)): spr(sh,x,y,P,f)
R=R.repeat(2,0).repeat(2,1)
i=Image.fromarray(R);d=ImageDraw.Draw(i);d.fontmode='1'
d.rectangle((6,150,173,193),fill=hx('2a1a30')[0]);d.rectangle((8,152,171,191),fill=hx('fff6e4')[0]);d.rectangle((10,154,169,189),fill=hx('2b2f63')[0])
f=ImageFont.truetype(FONT,11);d.text((17,157),'"Mô-sê! Mô-sê!"',font=f,fill='#ffe070');d.text((17,172),'"Dạ, con đây."',font=f,fill='#ffffff');d.polygon([(159,181),(165,181),(162,185)],fill='#ffffff')
R=np.array(i)
# comparison sheet
L=[('1. Hiện tại: 16-bit, nhiều ánh sáng',base),('2. Phẳng, tối giản',A),('3. Máy game cổ, 4 màu',G),('4. Kính màu nhà thờ',V),('5. RPG chibi, nhìn từ trên',R)]
S=4;gw,gh=W*S+40,H*S+90;sheet=Image.new('RGB',(gw*3+40,gh*2+40),'#17151f');d=ImageDraw.Draw(sheet);f=ImageFont.truetype(FONT,30)
for q,(n,a) in enumerate(L):
    im=Image.fromarray(a).resize((W*S,H*S),0);x=40+(q%3)*gw+(gw//2 if q>2 else 0);y=40+(q//3)*gh;sheet.paste(im,(x,y));d.text((x,y+H*S+12),n,font=f,fill='#f4ead8')
sheet.save('so_sanh_phong_cach.png')
