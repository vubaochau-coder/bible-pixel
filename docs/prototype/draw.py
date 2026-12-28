import numpy as np, math
from PIL import Image, ImageDraw
W,H=180,200; N=8; S=6
Y,X=np.mgrid[0:H,0:W].astype(float)
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
BAY=np.tile(B,(H//4+1,W//4+1))[:H,:W]
def hx(s): return [tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in s.split()]
def noise(seed,cx,cy):
    r=np.random.RandomState(seed); g=r.rand(int(H/cy)+3,int(W/cx)+3)
    x=X/cx;y=Y/cy;xi=x.astype(int);yi=y.astype(int);fx=x-xi;fy=y-yi
    fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy)
    return (g[yi,xi]*(1-fx)+g[yi,xi+1]*fx)*(1-fy)+(g[yi+1,xi]*(1-fx)+g[yi+1,xi+1]*fx)*fy
def fbm(seed,cx,cy): return (noise(seed,cx,cy)*4+noise(seed+1,cx/2,cy/2)*2+noise(seed+2,cx/4,cy/4))/7
class C:
    def __init__(s): s.a=np.zeros((H,W,3),np.uint8)
    def paint(s,m,ramp,v,d=1.0):
        r=np.array(hx(ramp)); n=len(r)
        i=np.clip(np.floor(np.clip(v,0,1)*(n-1)+(BAY-.5)*d+.5),0,n-1).astype(int)
        s.a[m]=r[i][m]
    def poly(s,p,ramp,v,d=.6): s.paint(pm(p),ramp,v if isinstance(v,np.ndarray) else np.full((H,W),v),d)
    def px(s,x,y,c):
        x=int(x);y=int(y)
        if 0<=x<W and 0<=y<H: s.a[y,x]=hx(c)[0]
    def line(s,p,c,w=1):
        s.a[lm(p,w)]=hx(c)[0]
def pm(p):
    i=Image.new('1',(W,H));ImageDraw.Draw(i).polygon([tuple(q) for q in p],fill=1);return np.array(i)
def lm(p,w=1):
    i=Image.new('1',(W,H));ImageDraw.Draw(i).line([tuple(q) for q in p],fill=1,width=w);return np.array(i)
def el(cx,cy,rx,ry): return ((X-cx)/rx)**2+((Y-cy)/ry)**2<=1
def ridge(seed,base,amp,scale):
    r=np.random.RandomState(seed);h=np.zeros(W);a=amp
    while scale>=2:
        k=r.rand(int(W/scale)+3);h+=np.interp(np.arange(W)/scale,np.arange(len(k)),k)*a;a*=.5;scale/=2
    return base-h
def slope(h): # light from right
    g=np.gradient(h);return np.convolve(np.pad(g,1,'edge'),np.ones(3)/3,'valid')

# ---------- 1. Day four ----------
def creation(t):
    c=C();ph=2*math.pi*t/N
    c.paint(Y<130,'0b0c24 11143a 1b1d52 2c2a6b 473a80 6d4b8d 9a6394 cc8593 f0b49a',(Y/128)**1.5)
    band=np.exp(-((Y-(95-X*.55))/20)**2)*fbm(3,22,14)
    m=(band>.36)&(Y<112);c.paint(m,'1b1d52 2c2a6b 473a80 6d5aa0 9a86c4',(band-.3)*2)
    r=np.random.RandomState(5)
    for i in range(150):
        x,y=r.randint(0,W),int(r.rand()**1.3*108)
        if math.hypot(x-128,y-42)<27: continue
        tw=math.sin(ph+r.rand()*6.3)
        c.px(x,y,['8f8ccf','c9c6f2','ffffff'][min(2,max(0,int(r.rand()*2.2+tw*.7)))])
        if i%19==0:
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): c.px(x+dx,y+dy,'8f8ccf' if tw>-.2 else '473a80')
    d=np.hypot(X-128,Y-42)
    g=(d<34)&(BAY<(34-d)/26);c.a[g]=hx('473a80')[0]
    g=(d<25)&(BAY<(25-d)/9);c.a[g]=hx('6d5aa0')[0]
    c.paint(d<=16,'c79fb0 e8c9b8 fbe9c8 fffbe6',1-np.hypot(X-133,Y-37)/28+.12)
    for x,y,q in((121,45,4),(130,50,3),(126,35,2.3),(136,42,2)):
        c.paint(el(x,y,q,q*.8),'d3aeb4 e8c9b8',np.full((H,W),.45))
    for seed,b,a,sc,ramp in((11,128,30,44,'6b4a86 80588e 9a6a96 b98099'),(21,131,17,30,'3a2f6a 4a3a78 614886 7d5a90')):
        h=ridge(seed,b,a,sc);sl=slope(h)
        c.paint((Y>=h)&(Y<131),ramp,np.clip(.45+sl*.45,0,1)[None,:]-(Y-h)/70+.1)
    # sea
    sea=Y>=130;dep=(Y-130)/70
    wav=np.sin(X*.16/(dep+.35)+np.sin(Y*1.9)*2.5+ph)*.12
    c.paint(sea,'0d1236 161c4e 25306b 3d4488 6a5896 a87398 dc9a9a',.82-dep*1.05+wav,.9)
    rng=np.random.RandomState(9)
    for y in range(131,196):
        k=(y-130)/66;w=4+k*17
        for j in range(3+int(k*3)):
            x=128+rng.uniform(-w,w)+2.2*math.sin(ph+y*.8+j);L=1+int(rng.rand()*(3+k*7))
            for q in range(L): c.px(x+q,y,'fff3cf' if rng.rand()<.55 else 'f0bfa0')
    # foreground shore
    h=164+20*(np.arange(W)/92)**2.2+2*np.sin(np.arange(W)*.35)
    n=fbm(31,9,5);land=Y>=h
    c.paint(land,'070a1e 0c1530 12263c 1b3b46 2c5a50',.62-(Y-h)/38+(n-.5)*.7)
    for x in range(0,120):
        if rng.rand()<.75:
            L=rng.randint(2,6);sw=round(math.sin(ph+x*.2)*.8)
            for q in range(L): c.px(x+(sw if q>L*.6 else 0),h[min(x,W-1)]-q,'3f7a5c' if q>L-2 else '1b3b46')
    # tree
    for p,w in(([(30,176),(32,150),(29,128),(34,104)],5),([(31,140),(44,122),(50,108)],3),([(30,132),(18,116),(12,106)],3)):
        c.line(p,'120f26',w);c.line([(a+1,b) for a,b in p],'5a4068',1)
    rr=np.random.RandomState(8)
    lf=[(34,92,21,14),(16,100,15,10),(50,101,15,10),(28,80,15,10),(42,85,13,9)]
    n2=noise(44,4,3)
    for i,(x,y,a,b) in enumerate(lf):
        sx=math.sin(ph+i)*.6
        m=((X-x-sx)/a)**2+((Y-y)/b)**2+(n2-.5)*.75<=1
        c.paint(m,'0a1426 10273a 1a4147 2b6250 57906a 9fbf85',.42+(X-x)/a*.24-(Y-y)/b*.32+(n2-.5)*.75,.7)
    for i in range(16):
        x,y=lf[i%5][0]+rr.randint(-11,12),lf[i%5][1]+rr.randint(-5,7);c.px(x,y,'f2a07b');c.px(x,y+1,'b5546a')
    return c.a

# ---------- 2. Burning bush ----------
def bush(t):
    c=C();ph=2*math.pi*t/N;fx,fy=132,128;fl=.03*math.sin(ph*2)
    c.paint(Y<150,'14122e 1f1a42 332556 55346a 85476f b9646c e39168',(Y/140)**1.6)
    r=np.random.RandomState(2)
    for i in range(55): c.px(r.randint(0,W),int(r.rand()**1.4*70),'b9b0df' if (i+t)%7 else '6f62a0')
    # Horeb
    pk=np.interp(np.arange(W),[0,28,52,66,84,112,146,180],[92,70,38,30,44,76,88,98]);pk=pk+ridge(7,4,9,14)
    n=fbm(12,8,16);c.paint(Y>=pk,'241a40 37244f 54305c 7a4164 a85a66',np.clip(.4+slope(pk)*.28,.05,.9)[None,:]*.9+(n-.5)*.6-(Y-pk)/260)
    h2=ridge(19,128,24,36);c.paint(Y>=h2,'1b1534 2b1d42 42284e 653955',.45+slope(h2)[None,:]*.35+(fbm(4,7,6)-.5)*.6)
    # ground
    d=np.hypot((X-fx),(Y-150)*1.9);lt=np.clip(1.08-d/118,0,1)+fl
    gh=136+3*np.sin(np.arange(W)*.05)+ridge(23,2,4,12)
    n=fbm(50,14,4);c.paint(Y>=gh,'1c1430 34203c 573044 87473f b96a3e e29a4c f9cf74',lt*.92+(n-.5)*.4)
    # rocks
    for x,y,a,b in((168,154,13,10),(12,186,19,12),(158,190,15,8),(100,143,6,4),(88,192,7,4)):
        s=1 if x<fx else -1
        p=[(x-a,y+b*.6),(x-a*.7,y-b*.4),(x-a*.1,y-b),(x+a*.6,y-b*.5),(x+a,y+b*.6)]
        c.poly(p,'1c1430 34203c 5c3546 95503f d08448',.42+(X-x)/a*.38*s-(Y-y)/b*.2+(noise(60,4,4)-.5)*.3)
    # glow
    dd=np.hypot(X-fx,Y-108)
    for R,k in((62,'85476f'),(46,'b9646c')):
        m=(dd<R)&(Y<gh)&(BAY<(R-dd)/R*.85);c.a[m]=hx(k)[0]
    # bush branches
    def branches(col):
        for p in([(132,154),(132,130),(128,108)],[(132,144),(118,126),(112,112)],[(132,140),(147,122),(152,108)],[(131,128),(140,112),(141,98)],[(125,134),(120,112),(121,100)]): c.line(p,col,2)
    # flames
    k=noise(70+0,7,9)
    up=np.zeros((H,W))
    for i,(x,a,hh) in enumerate(((132,17,70),(116,12,48),(149,12,50),(124,10,60),(141,11,62),(106,7,30),(159,7,30))):
        q=hh*(1+.10*math.sin(ph+i*1.9));base=149+6*np.sqrt(np.clip(1-((X-132)/30)**2,0,1));u=(base-Y)/q
        w=a*np.sqrt(np.clip(1-u,0,1))*np.clip(.62+u*1.6,0,1)
        cx=x+np.sin(u*5+ph+i)*3.2*np.clip(u,0,1)
        v=np.where((u>0)&(u<1),1-np.abs(X-cx)/np.maximum(w,.1),0);up=np.maximum(up,np.clip(v,0,1)*(1-u*.42))
    c.paint(up>.03,'c23a35 e8622f f89a37 fdcc55 fff0a0 fffce0',up*1.2-.05,.35)
    branches('6b2c2e')
    rr=np.random.RandomState(4)
    for i in range(38):
        a=rr.rand()*6.28;q=rr.rand()**.5;x=132+math.cos(a)*25*q;y=121+math.sin(a)*20*q
        for dx,dy,k1 in((0,0,'5d8f3c'),(1,0,'93bb4c'),(1,-1,'c9dc6a'),(0,1,'35602f'),(-1,0,'35602f')): c.px(x+dx,y+dy,k1)
    for i in range(15):
        u=((t/N)+rr.rand())%1;x=132+rr.uniform(-26,26)+math.sin(u*6+i)*4;c.px(x,100-u*75,'fdcc55' if u<.5 else 'e8622f')
    # sheep
    def sheep(x,y,s):
        for q in(-6,-3,4,7): c.line([(x+q,y+5),(x+q,y+10)],'8a5a5c',1)
        m=(((X-x)/10)**2+((Y-y)/6.5)**2+(noise(80,3,3)-.5)*.45)<=1
        c.paint(m,'5b4260 8f6673 cf9a80 f6d6a4',.5+(X-x)/26-(Y-y)/15+(noise(81,3,3)-.5)*.35,.5)
        c.poly([(x+s*8,y-6),(x+s*12,y-6),(x+s*16,y-1),(x+s*14,y+1),(x+s*9,y+1)],'54364a 8a5a5c c98a72',.55+(X-x-8)/14*s);c.poly([(x+s*8,y-6),(x+s*4,y-4),(x+s*8,y-3)],'c98a72',0);c.px(x+s*12,y-4,'14122e')
    sheep(36,140,1);sheep(13,149,1)
    # Moses kneeling, facing fire
    ox,oy=0,0
    c.paint(el(64,187,31,4),'1c1430 34203c',np.full((H,W),.4))
    robe=[(56,139),(66,137),(73,143),(76,156),(83,164),(88,170),(88,185),(40,186),(36,181),(45,170),(48,154),(51,143)]
    fold=np.sin((X*1.0-(Y-140)*-.25)*.62)*.13
    c.poly(robe,'2f1f45 4b2d56 77435a a8635a d99561 f8cd86',(X-47)/52+fold-(Y-140)/170+.08)
    # mantle
    c.poly([(54,138),(64,137),(66,146),(60,160),(53,176),(39,184),(37,179),(45,166),(48,150)],'241a45 33285f 4a3f80 7463a0',(X-40)/36+np.sin(X*.8+Y*.2)*.16)
    c.line([(65,157),(77,158)],'8c2f3e',3);c.line([(70,157),(77,158)],'cf5a48',1);c.line([(74,159),(75,168)],'cf5a48',2)
    # feet bare
    c.poly([(37,182),(31,183),(29,187),(41,187)],'8a4a40 c97f58',.5)
    # head (3/4 profile)
    c.paint(el(68,127,8.5,10),'7d4038 b56a4c e09a66 fcd094',(X-58)/21,.4)
    c.poly([(75,125),(79,129),(75,130)],'fcd094',0);c.line([(71,124),(75,124)],'e9ddd0',1);c.px(73,126,'2a1a30');c.px(74,126,'2a1a30')
    # beard
    c.poly([(65,130),(70,130),(77,131),(77,138),(73,147),(69,144),(64,138)],'7a6880 b3a0a4 e5d3c0 fff6dc',(X-61)/17+np.sin(X*1.7)*.12,.4)
    c.line([(73,133),(76,133)],'8a4a40',1)
    # head cloth
    c.poly([(75,118),(69,114),(61,115),(56,121),(54,133),(51,146),(60,147),(63,135),(65,124),(75,121)],'5b4260 94707c d3ab92 f8e2bc',(X-50)/27+np.sin(X*.7+Y*.35)*.16,.5)
    c.line([(58,121),(66,119),(75,120)],'8c2f3e',2)
    # raised arm shielding + hand
    c.poly([(60,144),(68,143),(83,139),(90,131),(95,135),(89,147),(74,155),(63,155)],'4b2d56 77435a a8635a d99561 f8cd86',(X-58)/40-(Y-144)/40+.05)
    c.poly([(90,131),(91,123),(94,120),(97,122),(97,131),(95,135)],'b56a4c e09a66 fcd094',(X-88)/10)
    c.px(93,119,'fcd094');c.px(96,120,'fcd094');c.line([(92,126),(92,129)],'8a4a40')
    # staff on the ground, sandals off
    c.line([(94,184),(136,175)],'3d2230',2);c.line([(94,183),(136,174)],'f0b060',1);c.line([(136,174),(140,170),(137,167)],'c98046',2)
    for x,y in((104,192),(117,190)):
        c.paint(el(x,y,5,2.2),'3d2230',np.zeros((H,W)));c.paint(el(x,y-1,4.4,1.6),'c98046 f0b060',.9-(Y-y+2)/5);c.line([(x-1,y-2),(x+1,y-4),(x+2,y)],'5a2a30')
    return c.a

# ---------- 3. Red Sea ----------
def person(c,x,y,h,seed,t,lit):
    r=np.random.RandomState(seed)
    ramps=['4a2338 7c3a43 bb6450 efa66c','20304f 33547a 5587a0 a6cfc0','4a3528 7a5a3c b58f58 efd595','3a2650 5f3f78 9265a0 d6a5bd','56505c 8c8488 c9bdb0 fff0d2','233f38 3b6650 6b9668 c2d398']
    w=h*.40;b=round(math.sin(2*math.pi*t/N*2+seed)*(.5 if h>9 else .3));y0=y-b*0;top=y-h-(b>0)
    rp=ramps[r.randint(6)];hd=ramps[r.randint(6)]
    if h<7:
        k=hx(rp);x=int(x);y=int(y)
        for q in range(int(h)):
            c.px(x,y-q,rp.split()[2]);c.px(x+1,y-q,rp.split()[1])
        c.px(x,y-int(h),hd.split()[3]);c.px(x+1,y-int(h),hd.split()[2]);return
    y0=y;y=y-b;top=y-h
    c.paint(el(x+w*.1,y0,w*.7,max(1,h*.05)),'3a2738',np.zeros((H,W)))
    st=1 if math.sin(2*math.pi*t/N+seed)>0 else -1
    for q in(-1,1): c.line([(x+q*w*.2,y-h*.1),(x+q*w*.2,y-(1 if q==st else 0))],'7d4038',max(1,int(h*.07)))
    v=.95-(X-x+w*.4)/w*.75+np.sin((X-x)*1.6+(Y-top)*.1)*.12
    c.poly([(x-w*.30,top+h*.24),(x+w*.30,top+h*.24),(x+w*.44,top+h*.38),(x+w*.38,top+h*.6),(x+w*.46,y-h*.07),(x-w*.46,y-h*.07),(x-w*.38,top+h*.6),(x-w*.44,top+h*.38)],rp,v,.4)
    for q in(-1,1): c.line([(x+q*w*.30,top+h*.36),(x+q*w*.34,top+h*.58)],rp.split()[0],1)
    c.line([(x-w*.3,top+h*.56),(x+w*.3,top+h*.56)],hd.split()[1],1)
    hr=h*.10
    c.paint(el(x,top+hr*1.2,hr,hr*1.2),hd,1-(np.hypot(X-x+hr*.4,Y-top-hr*.5)/(hr*2.6)),.3)
    c.poly([(x-hr,top+hr*1.2),(x+hr,top+hr*1.2),(x+hr*1.35,top+h*.36),(x,top+h*.42),(x-hr*1.35,top+h*.36)],hd,.9-(X-x+hr)/(hr*3.4),.3)
    k=r.randint(5)
    if h>12:
        if k==0: # bundle on head
            c.paint(el(x,top-1,h*.16,h*.09),'5c3a34 94613f d9a35f',.9-(Y-top+3)/8)
        elif k==1: # staff
            c.line([(x+w*.65,top+h*.1),(x+w*.65,y)],'6b4030',1)
        elif k==2: # sack
            c.paint(el(x+w*.3,top+h*.5,h*.15,h*.17),'5c3a34 94613f d9a35f',.8-(Y-top-h*.4)/h)
def redsea(t):
    c=C();ph=2*math.pi*t/N;vx,vy=94,72
    d=np.hypot((X-vx)*.8,Y-vy)
    cl=fbm(90,34,11)
    c.paint(Y<95,'1a1d40 2b2c5c 4a427a 7d5c8c b97e8c eaa988 fdd79a fff4cc',1.05-d/82+(cl-.5)*.55)
    # far shore
    h=ridge(33,78,10,22);c.paint((Y>=h)&(Y<86),'6b4a72 8d5f7c b57c80 d99c86',.5+slope(h)[None,:]*.4)
    # seabed
    fl=(Y>=vy+8);n=fbm(95,16,3)
    c.paint(fl,'4a2f42 6e4548 96624f c08858 e6b56c fbdd94',1.02-(Y-vy)/150-np.abs(X-vx)/(18+(Y-vy)*1.25)*.42+(n-.5)*.42)
    rr=np.random.RandomState(6)
    for i in range(26):
        y=rr.randint(95,198);x=vx+rr.uniform(-1,1)*(y-vy)*.62;s=(y-vy)/50
        c.paint(el(x,y,1+s,.6+s*.5),'5a3a48 8a5a52 d9a366',.9-(Y-y+s)/(2+s))
    # water walls : outer region bounded by foot line and crest line
    for s in(-1,1):
        dx=(X-vx)*s
        foot=vy+8+(dx-9)/.62;foot=np.where(dx<9,-1e3,foot)
        prog=np.clip((dx-9)/88,0,1)
        crest=vy+3-prog**.72*62+np.sin(prog*17+ph+s)*1.8*prog+(noise(77+s,9,40)-.5)*7*prog
        m=(dx>=9)&(Y>=crest)&(Y<=foot)
        hh=np.maximum(foot-crest,1);u=(Y-crest)/hh
        flow=np.sin(np.log(np.maximum(dx,1))*15+u*3.2+np.sin(u*9)*.5)       # vertical ribs in perspective
        curl=np.sin(u*17+np.log(np.maximum(dx,1))*5-ph)                       # streaks
        v=.80-prog*.52+(1-u)*.12+flow*.10+curl*.09+(fbm(99+s,8,5)-.5)*.3
        c.paint(m,'0b1c42 11305e 17497d 1f6a99 3292b0 62bcc0 a6e0cf e6faea',v,.8)
        # foam crest
        f=(dx>=9)&(np.abs(Y-crest)<1.2+prog*4.5*noise(120+s+t%2,5,4));c.paint(f,'62bcc0 a6e0cf e6faea ffffff',noise(130+t%4,4,3)+.25)
        # foot foam
        f=(dx>=10)&(np.abs(Y-foot)<.8+prog*3.2*noise(140+t%2,5,5));c.paint(f,'3292b0 a6e0cf e6faea',noise(141+t%4,4,3)+.1)
        # fish in the wall
        for q,(px_,uu) in enumerate(((46,.42),(66,.68),(58,.2))):
            x=vx+s*px_+math.sin(ph+q)*1.5;a=vy+3-((px_-9)/88)**.72*62;b=vy+8+(px_-9)/.62;y=a+(b-a)*uu
            c.paint(el(x,y,3.6,1.7),'0b1c42 11305e',np.full((H,W),.3));c.poly([(x-s*3,y),(x-s*6,y-2),(x-s*6,y+2)],'0b1c42',0)
        for q in range(26): # spray
            p=rr.rand();x=vx+s*(12+p*80);y=vy+2-p**.72*62-((rr.rand()+t/N)%1)*9;c.px(x,y,'e6faea')
    # sun rays
    c.paint(np.hypot(X-vx,(Y-73))<7,'fdd79a fff4cc ffffff',1.2-np.hypot(X-vx,Y-73)/9);c.paint((Y>=h)&(Y<82)&(np.abs(X-vx)<11),'b57c80 d99c86 f3c08e',.7-(Y-h)/20)
    # crowd
    P=[]
    r=np.random.RandomState(17);y=83.
    while y<184:
        s=(y-vy)/100;w=(y-vy)*.62-1
        k=max(2,int(w*2/(2.4+s*19)))
        for j in range(k):
            x=vx+(-1+2*(j+.5)/k)*w*.76+r.uniform(-1,1)*s*5
            if y>140 and x<72: continue
            P.append((y+r.uniform(-1,1)*s*5,x,3+s*27*r.uniform(.82,1.08) if r.rand()>.17 else 2.5+s*17,r.randint(9999)))
        y+=2.6+s*15
    for y,x,hh,sd in sorted(P): person(c,x,y,hh,sd,t,0)
    # foreground rock + Moses
    rk=[(0,166),(8,160),(22,158),(40,157),(54,160),(62,168),(66,180),(74,190),(78,200),(0,200)]
    c.poly(rk,'161430 251d3d 3e2c4c 67455a a3705f',.28+(X/78)*.42-(Y-158)/75+(noise(150,7,6)-.5)*.55)
    c.line(rk[:8],'d99a6c',1)
    c.line([(47,157),(56,84)],'3a2030',3);c.line([(48,157),(57,84)],'d9945a',1);c.line([(56,85),(59,80),(63,82),(62,86)],'d9945a',2)
    wv=math.sin(ph)*1.5
    c.poly([(23,113),(35,112),(40,124),(42,142),(45,158),(16,159),(17,140),(19,124)],'2f1f45 4b2d56 77435a a8635a e0a068',(X-15)/33+np.sin((X-(Y-113)*.12)*.8)*.15,.5)
    c.poly([(21,113),(31,112),(30,130),(26,150),(10+wv,157+wv*.5),(7+wv,151),(15,136)],'1b1638 2b2452 453b78 6f62a0',(X-8)/26+np.sin(X*.8+Y*.15)*.16,.5)
    c.line([(27,135),(41,134)],'cf5a48',2)
    c.poly([(30,115),(36,113),(45,108),(50,100),(55,103),(51,113),(41,122),(33,124)],'4b2d56 77435a a8635a e0a068',(X-28)/27,.5)
    c.paint(el(53.5,101,2.8,2.6),'b56a4c fcd094',np.full((H,W),.7))
    c.paint(el(31,104,6,7),'7d4038 b56a4c e09a66 fcd094',(X-25)/12,.4)
    c.poly([(33,107),(38,106),(39,112),(35,118),(30,113)],'b3a0a4 e5d3c0 fff6dc',(X-29)/9,.4)
    c.px(35,103,'2a1a30');c.px(37,105,'fcd094');c.px(38,105,'fcd094')
    c.poly([(36,98),(32,95),(26,96),(22,102),(21-wv*.6,113),(18-wv,121),(26,120),(29,110),(31,102),(37,101)],'5b4260 94707c d3ab92 f8e2bc',(X-19)/19+np.sin(X*.8+Y*.3)*.14,.5)
    c.line([(24,101),(30,99),(37,100)],'8c2f3e',1)
    return c.a

if __name__=='__main__':
    ims=[]
    for n,f in(('1_sang_the',creation),('2_bui_gai',bush),('3_bien_do',redsea)):
        fr=[Image.fromarray(f(t)).resize((W*S,H*S),0) for t in range(N)]
        fr[0].save(n+'.png');ims.append(fr[0])
        pal=Image.new('RGB',(W*S,H*S*2));pal.paste(fr[0],(0,0));pal.paste(fr[4],(0,H*S));pal=pal.quantize(255,dither=0)
        q=[z.quantize(palette=pal,dither=0) for z in fr]
        q[0].save(n+'.gif',save_all=True,append_images=q[1:],duration=140,loop=0,optimize=False)
    s=Image.new('RGB',(W*4*3+40,H*4),'white')
    for i,z in enumerate(ims): s.paste(z.resize((W*4,H*4),0),(i*(W*4+20),0))
    s.save('sheet.png')
