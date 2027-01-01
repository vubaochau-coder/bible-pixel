"""Tranh cho truyện "Bụi gai bốc cháy".

Chạy từ thư mục gốc của dự án: python3 tool/art/burning_bush.py
Cần numpy và pillow.
"""
import math

import numpy as np

from pixelart import *


# ---------- Tranh toàn cảnh ----------
SKY = '5fa3cf 7ab6da 98c9e2 b8dae6 d8e6dc f2e6c4'


def panorama(t):
    c=C();ph=2*math.pi*t/N;fx,fy=132,128;fl=.03*math.sin(ph*2)
    c.paint(Y<150,SKY,.12+Y/150)
    cl=fbm(31,46,11);cl-=np.clip((14-Y)*.03,0,1)
    c.paint((Y<70)&(cl>.6),'a9d3e6 d3e9ee f6f7ee',(cl-.6)*5-(Y-30)/160,.5)
    # Horeb
    pk=np.interp(np.arange(W),[0,28,52,66,84,112,146,180],[92,70,38,30,44,76,88,98]);pk=pk+ridge(7,4,9,14)
    n=fbm(12,8,16);c.paint(Y>=pk,'6b4348 8a5a50 a9735a c58f69 dcad80',np.clip(.5+slope(pk)*.28,.05,.9)[None,:]*.9+(n-.5)*.6-(Y-pk)/260)
    h2=ridge(19,128,24,36);c.paint(Y>=h2,'7d4f48 9a6a52 b98660 cfa171',.5+slope(h2)[None,:]*.35+(fbm(4,7,6)-.5)*.6)
    # ground
    d=np.hypot((X-fx),(Y-150)*1.9);lt=np.clip(1.08-d/118,0,1)+fl
    gh=136+3*np.sin(np.arange(W)*.05)+ridge(23,2,4,12)
    n=fbm(50,14,4);c.paint(Y>=gh,'a67c4a c0935a cfa662 d9b36c e6c680 f4dc9a fff0bd',.34+lt*.5+(n-.5)*.4)
    # rocks
    for x,y,a,b in((168,154,13,10),(12,186,19,12),(158,190,15,8),(100,143,6,4),(88,192,7,4)):
        s=1 if x<fx else -1
        p=[(x-a,y+b*.6),(x-a*.7,y-b*.4),(x-a*.1,y-b),(x+a*.6,y-b*.5),(x+a,y+b*.6)]
        c.poly(p,'4f3d44 6d5a60 8c7a80 ab9a9c cbbdb8',.42+(X-x)/a*.38*s-(Y-y)/b*.2+(noise(60,4,4)-.5)*.3)
    # glow
    dd=np.hypot(X-fx,Y-108)
    for R,k in((60,'e8b878'),(44,'f8dc98')):
        m=(dd<R)&(Y<gh)&(BAY<(R-dd)/R*.85);c.a[m]=hx(k)[0]
    # flames
    k=noise(70+0,7,9)
    up=np.zeros((H,W))
    for i,(x,a,hh) in enumerate(((132,17,70),(116,12,48),(149,12,50),(124,10,60),(141,11,62),(106,7,30),(159,7,30))):
        q=hh*(1+.10*math.sin(ph+i*1.9));base=149+6*np.sqrt(np.clip(1-((X-132)/30)**2,0,1));u=(base-Y)/q
        w=a*np.sqrt(np.clip(1-u,0,1))*np.clip(.62+u*1.6,0,1)
        cx=x+np.sin(u*5+ph+i)*3.2*np.clip(u,0,1)
        v=np.where((u>0)&(u<1),1-np.abs(X-cx)/np.maximum(w,.1),0);up=np.maximum(up,np.clip(v,0,1)*(1-u*.42))
    c.paint(up>.03,'c23a35 e8622f f89a37 fdcc55 fff0a0 fffce0',up*1.2-.05,.35)
    rr=np.random.RandomState(4)
    bramble(c.px,(((132,155),(130,128),(134,92)),((131,155),(124,122),(108,112)),((133,155),(142,122),(157,112)),
        ((130,155),(114,134),(103,136)),((134,155),(150,134),(162,137)),((132,144),(142,122),(146,98)),((132,144),(122,120),(119,100)),
        ((131,155),(118,140),(110,124)),((133,155),(146,142),(154,124))),
        5,'8a4a34','4a2426',((.5,.8,.98),(.62,.97),(.45,.75)),('35602f','93bb4c'))
    for i in range(15):
        u=((t/N)+rr.rand())%1;x=132+rr.uniform(-26,26)+math.sin(u*6+i)*4;c.px(x,100-u*75,'fdcc55' if u<.5 else 'e8622f')
    # sheep
    def sheep(x,y,s):
        for q in(-6,-3,4,7): c.line([(x+q,y+5),(x+q,y+10)],'5b464c',1)
        m=(((X-x)/10)**2+((Y-y)/6.5)**2+(noise(80,3,3)-.5)*.45)<=1
        c.paint(m,'a89a96 d0c2b4 ece0ca fff8e8',.5+(X-x)/26-(Y-y)/15+(noise(81,3,3)-.5)*.35,.5)
        c.poly([(x+s*8,y-6),(x+s*12,y-6),(x+s*16,y-1),(x+s*14,y+1),(x+s*9,y+1)],'3e2f36 5b464c 7d646a',.55+(X-x-8)/14*s);c.poly([(x+s*8,y-6),(x+s*4,y-4),(x+s*8,y-3)],'7d646a',0);c.px(x+s*12,y-4,'14122e')
    sheep(36,140,1);sheep(13,149,1)
    # Moses kneeling, facing fire
    ox,oy=0,0
    c.paint(el(64,187,31,4),'8f6a44 a67c4a',np.full((H,W),.4))
    robe=[(56,139),(66,137),(73,143),(76,156),(83,164),(88,170),(88,185),(40,186),(36,181),(45,170),(48,154),(51,143)]
    fold=np.sin((X*1.0-(Y-140)*-.25)*.62)*.13
    c.poly(robe,'5e2a30 7d3a38 9c4a3c b5533f cc6e50 e59068',(X-47)/52+fold-(Y-140)/170+.08)
    # mantle
    c.poly([(54,138),(64,137),(66,146),(60,160),(53,176),(39,184),(37,179),(45,166),(48,150)],'232f66 2f4088 3a4fa0 5f78c4',(X-40)/36+np.sin(X*.8+Y*.2)*.16)
    c.line([(65,157),(77,158)],'8c2a34',3);c.line([(70,157),(77,158)],'cf5a48',1);c.line([(74,159),(75,168)],'cf5a48',2)
    # feet bare
    c.poly([(37,182),(31,183),(29,187),(41,187)],'8a4a40 c97f58',.5)
    # head (3/4 profile)
    c.paint(el(68,127,8.5,10),'7d4038 b56a4c e09a66 fcd094',(X-58)/21,.4)
    c.poly([(75,125),(79,129),(75,130)],'fcd094',0);c.line([(71,124),(75,124)],'e9ddd0',1);c.px(73,126,'2a1a30');c.px(74,126,'2a1a30')
    # beard
    c.poly([(65,130),(70,130),(77,131),(77,138),(73,147),(69,144),(64,138)],'a69ca0 cfc7c2 eee8dc ffffff',(X-61)/17+np.sin(X*1.7)*.12,.4)
    c.line([(73,133),(76,133)],'8a4a40',1)
    # head cloth
    c.poly([(75,118),(69,114),(61,115),(56,121),(54,133),(51,146),(60,147),(63,135),(65,124),(75,121)],'9c8878 c4b096 e4d4b8 fbf2dc',(X-50)/27+np.sin(X*.7+Y*.35)*.16,.5)
    c.line([(58,121),(66,119),(75,120)],'c2413f',2)
    # raised arm shielding + hand
    c.poly([(60,144),(68,143),(83,139),(90,131),(95,135),(89,147),(74,155),(63,155)],'7d3a38 9c4a3c b5533f cc6e50 e59068',(X-58)/40-(Y-144)/40+.05)
    c.poly([(90,131),(91,123),(94,120),(97,122),(97,131),(95,135)],'b56a4c e09a66 fcd094',(X-88)/10)
    c.px(93,119,'fcd094');c.px(96,120,'fcd094');c.line([(92,126),(92,129)],'8a4a40')
    # staff on the ground, sandals off
    c.line([(94,184),(136,175)],'6b452c',2);c.line([(94,183),(136,174)],'c08a50',1);c.line([(136,174),(140,170),(137,167)],'c98046',2)
    for x,y in((104,192),(117,190)):
        c.paint(el(x,y,5,2.2),'8f6a44',np.zeros((H,W)));c.paint(el(x,y-1,4.4,1.6),'c98046 f0b060',.9-(Y-y+2)/5);c.line([(x-1,y-2),(x+1,y-4),(x+2,y)],'5a2a30')
    return c.a


def light_rays(a, t, x0, y0, strength):
    """Tia sáng toả xuống từ (x0, y0). Pha màu theo ba nấc để vẫn ra nét pixel."""
    h, w = a.shape[:2]
    y, x = np.mgrid[0:h, 0:w].astype(float)
    angle = np.arctan2(x - x0, y - y0)
    ph = 2 * math.pi * t / N
    v = np.zeros((h, w))
    for i, (at, half) in enumerate(((-.62, .05), (-.40, .075), (-.17, .05), (.02, .085), (.24, .05), (.45, .06))):
        ray = np.clip(1.25 - np.abs(angle - at) / half, 0, 1)
        v = np.maximum(v, ray * (.8 + .2 * math.sin(ph + i * 2.1)))
    v *= strength(x, y)
    bayer = np.tile(B, (h // 4 + 1, w // 4 + 1))[:h, :w]
    return np.floor(np.clip(v, 0, 1) * 3 + bayer * .9) / 3


def panorama_frame(t):
    """Nới tranh 180×200 thành 180×240 (thêm trời ở trên, đất ở dưới), rồi chiếu sáng."""
    a = panorama(t)
    sky = np.zeros((30, W, 3), np.uint8)
    sky[:] = hx(SKY)[0]
    a = np.concatenate([sky, a, a[:-6:-1], a[-5:]])
    v = light_rays(a, t, 132, -40, lambda x, y: np.clip((205 - y) / 90, 0, 1))
    return np.round(a + (np.array(hx('fff6cc')[0]) - a) * v[..., None] * .62).astype(np.uint8)


# ---------- Avatar ----------
def moses_avatar():
    c=C()
    c.paint(X<48,'141a3c 1f2a55 334274 6a4a6c b5653f',(X-8)/52+(Y-10)/110,.9)
    c.poly([(0,48),(5,39),(14,34),(34,34),(43,39),(47,48)],'3a1f35 6b3340 9a4a42 c9704e',(X/52)+np.sin(X*.8)*.12)
    c.poly([(0,48),(5,39),(14,33),(20,48)],'1b2350 2f4088 4a62b0',(X/20)+np.sin(X+Y*.3)*.15)
    # hood
    c.paint(el(24,19,15.5,17.5)|pm([(9,18),(39,18),(43,36),(34,42),(14,42),(5,36)]),'4a3240 7a5a58 ab8468 d6b387 f6e0b4',.15+X/50-(Y-20)/110+np.sin((X-24)*.55+np.abs(Y-20)*.1)*.13,.6)
    c.paint(el(24.5,21,10.8,14.5),'2a1a30 4a3240',X/60)
    # face
    c.paint(el(25,21,9,12),'7a3f34 a85f45 cf8757 efb27a ffd49c',.12+(X-15)/22-(Y-20)/80,.45)
    c.paint((np.abs(Y-10.5-((X-25)/9)**2*1.2)<1.6)&(np.abs(X-25)<10.5),'7a2434 b93a40 de6a50',(X-14)/22,.3)
    # brows, eyes
    for a in((18,22),(27,31)):
        c.line([(a[0],16),(a[1],15)] if a[0]<20 else [(a[0],15),(a[1],16)],'efe6da',1)
    for q,x in enumerate((18,28)):
        c.line([(x,18),(x+4,18)],'5a2c30',1)
        c.line([(x+1,19),(x+3,19)],'fffaf0',1);c.line([(x+1,20),(x+3,20)],'fffaf0',1)
        c.line([(x+2,19),(x+2,20)],'3a1f1a',1);c.px(x+3,19,'3a1f1a');c.px(x+3,20,'6b3a24')
        c.line([(x+1,22),(x+3,22)],'a85f45',1)
    c.line([(25,17),(25,23)],'ffdcae',1);c.line([(24,19),(23,23)],'a85f45',1);c.line([(23,24),(27,24)],'8a4a3a',1);c.px(26,23,'ffdcae')
    # beard
    b=pm([(15,22),(18,25),(21,26),(29,26),(32,25),(35,22),(35,31),(31,39),(25,45),(19,39),(15,31)])
    c.paint(b,'7c6f7c a89a9c d0c4ba f0e8da ffffff',(X-13)/24+np.sin(X*1.25+np.sin(Y*.5))*.17,.4)
    c.line([(19,27),(24,25)],'fffaf0',2);c.line([(26,25),(31,27)],'fffaf0',2)
    c.line([(23,29),(28,29)],'7a3038',1)
    return c.a[:48,:48]


# ---------- Chibi ----------
def desert_cliff():
    w, h = 90, 120
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = hx('d9b36c')[0]
    r = np.random.RandomState(1)
    for i in range(170):
        x, y = r.randint(0, w - 2), r.randint(0, h)
        a[y, x:x + 2] = hx(['c79c58', 'e8c883'][i % 2])[0]
    for x in range(0, w, 15):
        y = 30 + (x // 15 % 2) * 2
        a[:y, x:x + 15] = hx('8a5a44')[0]
        a[:y - 10, x:x + 15] = hx('b57c58')[0]
        a[y - 11:y - 9, x:x + 15] = hx('d9a070')[0]
        a[y - 9:y, x] = hx('5f3b38')[0]
        a[y - 7:y, x + 7] = hx('74483c')[0]
        a[y:y + 2, x:x + 15] = hx('a67c4a')[0]
    r = np.random.RandomState(3)
    for i in range(26):  # sỏi trên vách đá
        x, y = r.randint(0, w - 3), r.randint(0, 19)
        a[y, x:x + 3] = hx(['a56e4e', 'c58c66'][i % 2])[0]
    for x, y in ((9, 45), (81, 86), (12, 98), (79, 42), (50, 104)):
        disc(a, x, y + 2, 6, 3, 'b08a50')
        disc(a, x, y, 5.5, 4.2, '5f4a50')
        disc(a, x - .5, y - .8, 4.4, 3.1, '94808a')
        disc(a, x - 1.5, y - 1.8, 2, 1.2, 'c4b4b4')
    for x, y in ((30, 40), (70, 100), (28, 108), (84, 64)):
        for q in (-2, 0, 2):
            a[y - 2 - (q == 0):y + 1, x + q] = hx('a3ad50' if q == 0 else '7f8a3c')[0]
    return a


MOSES = '''....kkkkkkk.....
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
...kkk.kkk......'''.split()
MOSES_COLOURS = dict(k='2a1a30', w='efe3cf', r='c2413f', s='eeb07c', b='ffffff', u='3a4fa0', m='b5533f')
BLINK = {5: '.kwwsssssssk....', 6: '.kwwssskssksk...'}
POINT = {8: '.kwwkbbbbbbbkkkk', 9: '..kkbbbbbbbkmssk', 10: '..kuubbbbbkmmssk', 11: '.kuuumbbbkmmmkk.', 12: '.kuuummbkmmkk...'}
COVER = {4: '..kwwkkkkkkk....', 5: '.kwwksssksssk...', 6: '.kwwksssksssk...', 7: '.kwwksssksssk...',
         8: '.kwwkmmkkkmmk...', 9: '..kkkmmbbbmmk...', 10: '..kuukmbbbmk....', 11: '.kuuumkbbbkk....', 12: '.kuuummkbkmk....'}


def moses(changes=None, bob=0):
    rows = MOSES[:]
    for i, row in (changes or {}).items():
        rows[i] = row
    a = np.zeros((24, 24, 4), np.uint8)
    disc(a, 11, 21.5, 7, 2, 'b08a50')
    if bob:  # chỉ gật đầu xuống 1 pixel; tay và thân đứng yên
        rows = ['.' * 16] + rows[:7] + rows[8:]
    s = sprite(rows, MOSES_COLOURS, 24, 24, 4, 2)
    a = np.where(s[..., 3:] > 0, s, a)
    return a


SHEEP = '''..kkkkkkk....
.kwwwwwwwkkk.
kwwwwgwwwkssk
kwgwwwwwwskks
kwwwwwgwwssss
kwwgwwwwwkkk.
.kwwwwwwwk...
..kkkkkkk....
..kk..kk.....'''.split()


def sheep(head_down):
    rows = SHEEP
    if head_down:
        shifted = ['.' * 13] + SHEEP[:-1]
        rows = [a[:10] + b[10:] for a, b in zip(SHEEP, shifted)]
    return sprite(rows, dict(k='2a1a30', w='fff6e4', g='dccdb8', s='6b5058'), 16, 16, 1, 7)


def bramble(put, stems, thorn_every, thorn, wood, leaf_at, leaves):
    """Bụi gai: nhiều thân mảnh cong toả từ gốc, có gai nhọn hai bên và ít lá.

    [put] nhận (x, y, màu). Mỗi thân là ba điểm của một đường cong bậc hai.
    """
    spikes, tufts = [], []
    for k, (p0, p1, p2) in enumerate(stems):
        path = []
        for u in np.linspace(0, 1, 120):
            q = tuple(int(round((1 - u) ** 2 * a + 2 * u * (1 - u) * b + u * u * c)) for a, b, c in zip(p0, p1, p2))
            if q not in path:
                path.append(q)
        for x, y in path:
            put(x, y, wood)
        for i in range(thorn_every + k % 2, len(path) - 1, thorn_every):
            (x0, y0), (x1, y1) = path[i - 1], path[i + 1]
            side = 1 if (i // thorn_every + k) % 2 else -1
            # Gai mọc vuông góc với thân.
            dx, dy = (side, 0) if abs(y1 - y0) >= abs(x1 - x0) else (0, side)
            x, y = path[i]
            spikes.append((x + dx, y + dy, wood))
            spikes.append((x + dx * 2, y + dy * 2, thorn))
        tufts += [path[int(len(path) * f)] for f in leaf_at[k % len(leaf_at)]]
    for spike in spikes:
        put(*spike)
    for x, y in tufts:
        put(x, y, leaves[0]); put(x + 1, y, leaves[0]); put(x, y - 1, leaves[1]); put(x + 1, y - 1, leaves[1])


def burning_bush(t):
    ph = 2 * math.pi * t / 8
    a = np.zeros((48, 48, 4), np.uint8)
    f = lambda i: math.sin(ph + i * 2.1)
    g = 1 + .05 * math.sin(ph * 2)
    for r, c in ((21, 'e8c06a'), (15, 'f4d27c')):
        disc(a, 24, 39, r * g, r * .36 * g, c)
    for c, flames in (
        ('d8402f', ((24, 27, 11, 13), (17, 30, 6, 9), (31, 30, 6, 9), (24, 17, 5, 8), (18, 21, 3, 7), (30, 21, 3, 7))),
        ('f7922f', ((24, 29, 9, 10), (24, 21, 3.4, 7), (18, 31, 4, 6), (30, 31, 4, 6))),
        ('ffe070', ((24, 32, 6, 7), (24, 26, 2.4, 5))),
    ):
        for i, (x, y, rx, ry) in enumerate(flames):
            disc(a, x + f(i) * .8 * (i > 0), y + f(i + 1) * .9 * (i > 2), rx, ry * (1 + .09 * f(i)), c)
    def put(x, y, c):
        a[y, x] = (*hx(c)[0], 255)

    bramble(put, (
        ((24, 41), (25, 28), (24, 13)),
        ((23, 41), (19, 13), (11, 27)),
        ((25, 41), (29, 13), (37, 27)),
        ((22, 41), (13, 25), (6, 39)),
        ((26, 41), (35, 25), (42, 39)),
    ), 5, '3f1f22', '6b3428', ((.3, .62, .97), (.42, .7, .97), (.42, .7, .97), (.5, .97), (.5, .97)),
        ('2f6b3a', '6fb84a'))
    r = np.random.RandomState(4)
    for i in range(6):  # tàn lửa
        u = (t / 8 + r.rand()) % 1
        x, y = int(24 + r.uniform(-8, 8) + math.sin(u * 6 + i) * 2), int(18 - u * 18)
        a[max(y, 0), x] = (*hx('ffe070' if u < .5 else 'e8622f')[0], 255)
    return a


def divine_light(t, h=88):
    """Ánh sáng từ trên chiếu xuống, đặt chồng lên cảnh chibi khi Thiên Chúa nói. Mép trên phải chạm mép trời."""
    w = 64
    y, x = np.mgrid[0:h, 0:w].astype(float)
    ph = 2 * math.pi * t / 8
    a = np.zeros((h, w, 4), np.uint8)
    a[..., :3] = hx('fff6cc')[0]
    angle = np.arctan2(x - 31.5, y + 34)
    v = np.zeros((h, w))
    for i, at in enumerate((-.23, -.115, 0, .115, .23)):
        on = np.abs(angle - at) < (.038 if i % 2 else .05)
        v[on] = .62 + .16 * math.sin(ph + i * 2.1)
    v *= np.clip((h - 4 - y) / 30, 0, 1)
    a[..., 3] = np.round(np.floor(v * 5) / 5 * 255)
    return a


def cover():
    """Bìa 48×48: bụi gai giữa ban ngày."""
    a = np.zeros((48, 48, 3), np.uint8)
    for y in range(48):
        a[y] = hx(['7ab6da', '98c9e2', 'b8dae6', 'd8e6dc'][min(3, y // 11)])[0]
    a[38:] = hx('d9b36c')[0]
    b = burning_bush(0)
    return np.where(b[..., 3:] > 0, b[..., :3], a)


if __name__ == '__main__':
    save('panoramas/burning_bush_day', [panorama_frame(t) for t in range(8)])
    save('avatars/moses', [moses_avatar()])
    save('backgrounds/desert_cliff', [desert_cliff()])
    save('covers/burning_bush', [cover()])
    save('characters/moses', [moses(), moses(bob=1), moses(BLINK), moses(POINT), moses(POINT, 1), moses(COVER), moses(COVER, 1)])
    save('characters/sheep', [sheep(False), sheep(True)])
    save('props/burning_bush', [burning_bush(t) for t in range(8)])
    save('props/divine_light', [divine_light(t) for t in range(8)])
