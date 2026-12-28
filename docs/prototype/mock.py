import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
import draw as D, styles as T
from draw import X,Y,hx,el,lm
N=8;PW,PH=180,390;S=4
w,h=90,118
yy,xx=np.mgrid[0:h,0:w]
def scene(t,talk):
    ph=2*math.pi*t/N;R=np.zeros((h,w,3),np.uint8);r=np.random.RandomState(1)
    def disc(cx,cy,rx,ry,c): R[((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1]=hx(c)[0]
    def spr(txt,x,y,pal,flip=False):
        for j,l in enumerate(txt.split()):
            if flip:l=l[::-1]
            for i,ch in enumerate(l):
                if ch in pal and 0<=y+j<h and 0<=x+i<w:R[y+j,x+i]=hx(pal[ch])[0]
    R[:]=hx('d9b36c')[0]
    for i in range(170):
        x,y=r.randint(0,w-2),r.randint(0,h);R[y,x:x+2]=hx(['c79c58','e8c883'][i%2])[0]
    for x in range(0,w,15):
        y0=26+(x//15%2)*2
        R[:y0,x:x+15]=hx('8a5a44')[0];R[:y0-10,x:x+15]=hx('b57c58')[0];R[y0-11:y0-9,x:x+15]=hx('d9a070')[0];R[y0-9:y0,x]=hx('5f3b38')[0];R[y0-7:y0,x+7]=hx('74483c')[0];R[y0:y0+2,x:x+15]=hx('a67c4a')[0]
    for x,y in((8,42),(82,78),(11,92),(79,38),(50,99)):
        disc(x,y+2,6,3,'b08a50');disc(x,y,5.5,4.2,'5f4a50');disc(x-.5,y-.8,4.4,3.1,'94808a');disc(x-1.5,y-1.8,2,1.2,'c4b4b4')
    for x,y in((30,36),(70,95),(28,101),(86,60)):
        for q in(-2,0,2): R[y-2-(q==0):y+1,x+q]=hx('7f8a3c' if q else 'a3ad50')[0]
    g=1+.05*math.sin(ph*2)
    for rr,c in((21,'e8c06a'),(15,'f4d27c')): disc(62,62,rr*g,rr*.6*g,c)
    def fl(i):return math.sin(ph+i*2.1)
    for c,sh in(('d8402f',((62,51,11,13),(55,54,6,9),(69,54,6,9),(62,41,5,8),(56,45,3,7),(68,45,3,7))),
                ('f7922f',((62,53,9,10),(62,45,3.4,7),(56,55,4,6),(68,55,4,6))),('ffe070',((62,56,6,7),(62,50,2.4,5)))):
        for i,(x,y,a,b) in enumerate(sh): disc(x+fl(i)*.8*(i>0),y+fl(i+1)*.9*(i>2),a,b*(1+.09*fl(i)),c)
    for x,y in((56,51),(68,51),(62,46),(59,57),(66,58),(53,57),(71,57),(62,53)):
        disc(x,y,2.6,2,'2f6b3a');disc(x-.4,y-.6,1.7,1,'6fb84a')
    R[59:66,61:63]=hx('5f3428')[0]
    q=np.random.RandomState(4)
    for i in range(7):
        u=(t/N+q.rand())%1;x=int(62+q.uniform(-8,8)+math.sin(u*6+i)*2);y=int(42-u*28)
        if 0<=y<h:R[y,x]=hx('ffe070' if u<.5 else 'e8622f')[0]
    # Moses : idle bob, blink, hand wave when talking
    L=T.mo.split();b=1 if t%4>=2 else 0
    body=L[:18];feet=L[18:]
    if talk and t%4<2: body[8:13]=['.kwwkbbbbbbbkssk','..kkbbbbbbbkmsk.','..kuubbbbbkmmk..','.kuuumbbbkmmk...','.kuuummbkmmk....']
    if t==5: body=body[:5]+[body[5].replace('kssk','sssk')]+[body[6]]+body[7:]
    pal=dict(k='2a1a30',w='efe3cf',r='c2413f',s='eeb07c',b='ffffff',u='3a4fa0',m='b5533f')
    mx,my=28,52
    disc(mx+8,my+20,7,2.4,'b08a50')
    spr('\n'.join(feet),mx,my+18,pal);spr('\n'.join(body),mx,my+b,pal)
    P=dict(k='2a1a30',w='fff6e4',g='dccdb8',s='6b5058')
    for i,(x,y,f) in enumerate(((7,58,False),(12,72,False),(70,85,True))):
        o=1 if (t+i*3)%8<4 else 0
        l=T.sh.split();l=[a[:10]+c[10:] for a,c in zip(l,(['.'*13]+l[:-1]) if o else l)]
        spr('\n'.join(l),x,y,P,f)
    return R.repeat(2,0).repeat(2,1)
def portrait(t):
    c=D.C();f=lambda v:np.full((D.H,D.W),float(v))
    c.paint(X<48,'141a3c 1f2a55 334274 6a4a6c b5653f',(X-8)/52+(Y-10)/110,.9)
    c.poly([(0,48),(5,39),(14,34),(34,34),(43,39),(47,48)],'3a1f35 6b3340 9a4a42 c9704e',(X/52)+np.sin(X*.8)*.12)
    c.poly([(0,48),(5,39),(14,33),(20,48)],'1b2350 2f4088 4a62b0',(X/20)+np.sin(X+Y*.3)*.15)
    # hood
    c.paint(el(24,19,15.5,17.5)|D.pm([(9,18),(39,18),(43,36),(34,42),(14,42),(5,36)]),'4a3240 7a5a58 ab8468 d6b387 f6e0b4',.15+X/50-(Y-20)/110+np.sin((X-24)*.55+np.abs(Y-20)*.1)*.13,.6)
    c.paint(el(24.5,21,10.8,14.5),'2a1a30 4a3240',X/60)
    # face
    c.paint(el(25,21,9,12),'7a3f34 a85f45 cf8757 efb27a ffd49c',.12+(X-15)/22-(Y-20)/80,.45)
    c.paint((np.abs(Y-10.5-((X-25)/9)**2*1.2)<1.6)&(np.abs(X-25)<10.5),'7a2434 b93a40 de6a50',(X-14)/22,.3)
    # brows, eyes
    for a in((18,22),(27,31)):
        c.line([(a[0],16),(a[1],15)] if a[0]<20 else [(a[0],15),(a[1],16)],'efe6da',1)
    for q,x in enumerate((18,28)):
        c.line([(x,18),(x+4,18)],'5a2c30',1)
        if t!=5:
            c.line([(x+1,19),(x+3,19)],'fffaf0',1);c.line([(x+1,20),(x+3,20)],'fffaf0',1)
            c.line([(x+2,19),(x+2,20)],'3a1f1a',1);c.px(x+3,19,'3a1f1a');c.px(x+3,20,'6b3a24')
        else: c.line([(x,20),(x+4,20)],'5a2c30',1)
        c.line([(x+1,22),(x+3,22)],'a85f45',1)
    c.line([(25,17),(25,23)],'ffdcae',1);c.line([(24,19),(23,23)],'a85f45',1);c.line([(23,24),(27,24)],'8a4a3a',1);c.px(26,23,'ffdcae')
    # beard
    b=D.pm([(15,22),(18,25),(21,26),(29,26),(32,25),(35,22),(35,31),(31,39),(25,45),(19,39),(15,31)])
    c.paint(b,'7c6f7c a89a9c d0c4ba f0e8da ffffff',(X-13)/24+np.sin(X*1.25+np.sin(Y*.5))*.17,.4)
    c.line([(19,27),(24,25)],'fffaf0',2);c.line([(26,25),(31,27)],'fffaf0',2)
    c.line([(23,29),(28,29)],'7a3038',1 if t%2 else 2)
    return c.a[:48,:48]
F='/usr/share/fonts/truetype/dejavu/'
def fnt(s,b=False): return ImageFont.truetype(F+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
def screen(t,talk):
    im=Image.new('RGB',(PW,PH),'#12182e');im.paste(Image.fromarray(scene(t,talk)),(0,0));d=ImageDraw.Draw(im)
    y=226;G='#c98a3c';g2='#f0c26a';k='#1a1024'
    d.rectangle((0,y-2,PW,PH),fill=k);d.rectangle((3,y+1,PW-4,PH-4),fill=G);d.rectangle((5,y+3,PW-6,PH-6),fill=k);d.rectangle((6,y+4,PW-7,PH-7),fill='#18213f')
    for cx in(3,PW-10):
        for cy in(y+1,PH-10): d.rectangle((cx,cy,cx+6,cy+6),fill=G);d.rectangle((cx+2,cy+2,cx+4,cy+4),fill=g2)
    if talk:
        d.rectangle((13,y+11,66,y+64),fill=G);d.rectangle((14,y+12,65,y+63),fill=g2);d.rectangle((15,y+13,64,y+62),fill=k)
        im.paste(Image.fromarray(portrait(1)),(16,y+14))
    # buttons
    by=PH-40
    d.rectangle((14,by,41,by+26),fill=k);d.rectangle((15,by+1,40,by+24),fill='#2f4a78');d.rectangle((15,by+1,40,by+2),fill='#5478ac')
    d.rectangle((26,by+11,35,by+13),fill='#f6e0b4');d.polygon([(26,by+6),(20,by+12),(26,by+18)],fill='#f6e0b4')
    d.rectangle((118,by,165,by+26),fill=k);d.rectangle((119,by+1,164,by+24),fill='#e0963a');d.rectangle((119,by+1,164,by+2),fill='#ffd07a');d.rectangle((119,by+22,164,by+24),fill='#a8602a')
    a=1 if t%4>=2 else 0
    d.rectangle((132+a,by+10,143+a,by+13),fill=k);d.polygon([(143+a,by+5),(150+a,by+11.5),(143+a,by+18)],fill=k)
    for i in range(6): d.rectangle((58+i*9,by+11,61+i*9,by+14),fill=g2 if i==(2 if talk else 1) else '#46557f')
    im=im.resize((PW*S,PH*S),0);d=ImageDraw.Draw(im)
    if talk:
        d.text((76*S,(y+11)*S),'Mô-sê',font=fnt(42,1),fill='#f7cf7a')
        d.multiline_text((76*S,(y+27)*S),'Lạ quá! Lửa\ncháy to mà cây\nkhông bị thiêu!',font=fnt(39),fill='#fbf1dc',spacing=13)
        d.multiline_text((15*S,(y+72)*S),'Mình phải lại gần xem\nchuyện gì mới được!',font=fnt(39),fill='#fbf1dc',spacing=13)
    else:
        d.text((15*S,(y+13)*S),'Bụi gai bốc cháy',font=fnt(46,1),fill='#f7cf7a')
        d.multiline_text((15*S,(y+33)*S),'Một ngày nọ, Mô-sê dẫn\nđàn chiên đến núi Khô-rếp.\nBỗng ông thấy một bụi gai\nđang cháy rực.',font=fnt(39),fill='#fbf1dc',spacing=17)
    return im
A=[screen(t,False) for t in range(N)];B=[screen(t,True) for t in range(N)]
out=[]
for a,b in zip(A,B):
    s=Image.new('RGB',(PW*S*2+120,PH*S+80),'#e9e2d3');s.paste(a,(40,40));s.paste(b,(PW*S+80,40));out.append(s)
out[0].save('man_hinh_doc.png')
pal=out[0].quantize(255,dither=0)
q=[o.quantize(palette=pal,dither=0) for o in out]
q[0].save('man_hinh_doc.gif',save_all=True,append_images=q[1:],duration=170,loop=0)
