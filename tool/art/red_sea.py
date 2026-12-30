"""Tranh cho truyện "Rẽ Biển Đỏ".

Chạy từ thư mục gốc của dự án: python3 tool/art/red_sea.py
Cần numpy và pillow. Mô-sê lấy từ burning_bush.py để giữ nguyên dáng và màu áo.
"""
import math

import numpy as np

from burning_bush import MOSES, MOSES_COLOURS, POINT
from pixelart import *

INK = '2a1a30'


def put(a, x, y, colour):
    """Chấm một pixel lên ảnh RGB hoặc RGBA; ngoài khung thì bỏ qua."""
    x, y = int(round(x)), int(round(y))
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]:
        a[y, x] = (*hx(colour)[0], 255)[:a.shape[2]]


def stroke(a, p, q, colour):
    n = int(max(abs(q[0] - p[0]), abs(q[1] - p[1]))) or 1
    for i in range(n + 1):
        put(a, p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n, colour)


def over(a, b, x, y):
    """Đặt sprite [b] lên [a] với góc trên trái ở (x, y); phần thừa bị cắt."""
    for j, i in zip(*np.nonzero(b[..., 3])):
        if 0 <= j + y < a.shape[0] and 0 <= i + x < a.shape[1]:
            a[j + y, i + x] = b[j, i][:a.shape[2]]


def shadow(a, cx, rx, ry, cy=21.5):
    """Bóng mờ dưới chân, hợp với nền ban ngày lẫn ban đêm."""
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    a[((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1] = (*hx(INK)[0], 70)


# ---------- Người ----------
SHAVEN = {7: '.kwwsssssssk....', 8: '.kwwkssssssk....', 9: '..kkkssssskkk...', 10: '..kuummmmmkmssk.',
          11: '.kuuummmmkmmssk.', 12: '.kuuummmkmmmkk..'}
VEIL = {3: '..kwwwwwwwwwk...', 7: '.kwwsssssssk....', 8: '.kwwwsssssk.....', 9: '.kwwwwssswkkk...',
        10: '.kwwwwwwwkmssk..', 11: '.kwwwwwwkmmssk..', 12: '.kwwwwmkmmmkk...', 13: '.kwwwrrrrrrk....'}
STEP = ({18: '....ksk.........', 19: '....kkkksk......'}, {18: '........ksk.....', 19: '...ksk..kkk.....'})
CHILD = '''...kkkkkk...
..khhhhhhk..
.khhhhhhhhk.
.khhsssssk..
.khsskssksk.
.khsskssksk.
.kksssssssk.
..kksssskk..
..kmmmmmkk..
.kmmmmmmssk.
.kmmmmmmkk..
.krrrrrrk...
.kmmmmmmk...
..kkkkkk....
..ksk.ksk...
..kkk.kkk...'''.split()


def figure(colours, changes=None, bob=0, arm_up=False):
    """Người lớn trong khung 24×24, cùng dáng với Mô-sê."""
    rows = MOSES[:]
    for i, row in (changes or {}).items():
        rows[i] = row
    if arm_up:
        rows = [r if i not in range(9, 13) else r[:9] + 'mmk'[:16 - 9] + '....' for i, r in enumerate(rows)]
    if bob:
        rows = ['.' * 16] + rows[:7] + rows[8:]
    a = np.zeros((24, 24, 4), np.uint8)
    shadow(a, 11, 7, 2)
    over(a, sprite(rows, colours, 24, 24, 4, 2), 0, 0)
    if arm_up:  # tay giơ cao bên phải
        arm = '''.kkk.
.kssk
.kssk
.kmmk
.kmmk
kmmk.
kmmk.
mmk..'''.split()
        over(a, sprite(arm, {**colours, 's': 'eeb07c'}, 24, 24, 15, 5), 0, 0)
    return a


def palette(cloth, band, beard, mantle, robe, skin='eeb07c'):
    return dict(k=INK, w=cloth, r=band, s=skin, b=beard, u=mantle, m=robe)


MAN = palette('d8b780', '4f7a4a', '5e3826', '7b5534', '9aa65a')
MAN2 = palette('c9d2cc', '8a5a9a', '3f2a2a', '4f6f78', 'c98f4a')
WOMAN = palette('d98a8a', 'f0d080', INK, 'b5606e', '7d86b8')
SOLDIER = palette('33262e', '3f8fb0', INK, 'd9a441', 'f2ead6', 'c98555')
PHARAOH = palette('2f62a8', 'f7c948', INK, 'f0b840', 'fff4dc', 'c98555')


def people(colours, face=None):
    """0-1 đứng (gật đầu), 2-3 bước đi, 4-5 giơ tay, 6-7 chỉ tay."""
    face = face or {}
    pointing = {**face, **POINT}
    if face:  # người không râu
        pointing = {**face, 9: face[9][:10] + 'kkkkk.', 10: face[10][:10] + 'kmssk.', 11: face[11][:9] + 'kmmssk.',
                    12: face[12][:8] + 'kmmmkk..'}
    return [figure(colours, face), figure(colours, face, 1),
            figure(colours, {**face, **STEP[0]}), figure(colours, {**face, **STEP[1]}, 1),
            figure(colours, face, 0, True), figure(colours, face, 1, True),
            figure(colours, pointing), figure(colours, pointing, 1)]


CHILD_ARMS_UP = '''.....kkkkkk.....
....khhhhhhk....
...khhhhhhhhk...
.kkkhhsssssk.kk.
ksskhssksskskssk
ksskhssksskskssk
kmmkkssssssskmmk
.kmmkksssskkmmk.
..kmmmmmmmmmmk..
...kkmmmmmmkk...
....kmmmmmmk....
....krrrrrrk....
....kmmmmmmk....
.....kkkkkk.....
.....ksk.ksk....
.....kkk.kkk....'''.split()
CHILD_COLOURS = dict(k=INK, h='6b3f28', s='eeb07c', m='e0b04c', r='b5533f')


def child():
    colours = CHILD_COLOURS
    frames = []
    for legs, bob, arms_up in ((None, 0, 0), (None, 1, 0), (0, 0, 0), (1, 1, 0), (None, 0, 1), (None, 1, 1)):
        rows = CHILD_ARMS_UP[:] if arms_up else CHILD[:]
        if legs is not None:
            rows[14:] = (['...ksk......', '...kkkksk...'], ['......ksk...', '..ksk.kkk...'])[legs]
        if bob:
            rows = ['.' * len(rows[0])] + rows[:6] + rows[7:]
        a = np.zeros((24, 24, 4), np.uint8)
        shadow(a, 11, 5, 1.6)
        over(a, sprite(rows, colours, 24, 24, 4 if arms_up else 6, 6), 0, 0)
        frames.append(a)
    return frames


KNEEL = '''....kkkkkkk.....
...kwwwwwwwk....
..kwwwwwwwwwk...
..krrrrrrrrrk...
..kwwwwwwwwwk...
..kwwwwwwwwwk...
..kwwwwwwwwwk...
...kwwwwwwwk....
..kukwwwwwkuk...
.kuuukkkkkuuuk..
.kuuuuuuuuuuuk..
.kuuuuuuuuuuuk..
.kmuuuuuuuuumk..
..kmmmmmmmmmk...
...kkkkkkkkk....'''.split()
# Nửa trái của người quỳ giơ tay; nửa phải là hình soi gương.
PRAY_HALF = '''......kkkk
.....kwwww
....kwwwww
.kk.krrrrr
ksskkwwwww
ksskkwwwww
kmmkkwwwww
kmmmkkwwww
.kmmmkkwww
..kmmukkkk
...kuuuuuu
...kuuuuuu
...kuuuuuu
...kmuuuuu
....kmmmmm
....kkkkkk'''.split()
PRAY_HALF_CHILD = '''....kkkk
...khhhh
.kkkhhhh
ksskhhhh
ksskhhhh
kmmkkhhh
.kmmkkkk
..kmmmmm
..kmmmmm
..krrrrr
...kkkkk'''.split()
KNEEL_CHILD = '''...kkkkkk...
..khhhhhhk..
.khhhhhhhhk.
.khhhhhhhhk.
.khhhhhhhhk.
..khhhhhhk..
..kmkkkkmk..
.kmmmmmmmmk.
.kmmmmmmmmk.
.krrrrrrrrk.
..kkkkkkkk..'''.split()


def kneeling(colours, small=False, veil=False):
    """Quỳ, quay lưng lại: 0-1 giơ hai tay cầu nguyện, 2-3 cúi lạy."""
    base = KNEEL_CHILD if small else KNEEL[:]
    if veil:
        base[3] = base[2]
        base[8] = '..kwwwwwwwwwk...'
        base[9] = '.kuwwwwwwwwwuk..'
        base[10] = '.kuuwwwwwwwuuk..'
    neck = 5 if small else 7
    frames = []
    half = PRAY_HALF_CHILD if small else PRAY_HALF
    for bob in (0, 1):  # gật đầu 1 pixel, tay và thân đứng yên
        a = np.zeros((24, 24, 4), np.uint8)
        shadow(a, 11, 5.5 if small else 8, 2)
        body = sprite([r + r[-2::-1] for r in half], colours, 24, 24, 4 if small else 2, 22 - len(half))
        if bob:
            head = body.copy()
            top, x0, x1 = 22 - len(half), (7 if small else 6), (15 if small else 16)
            body[top:top + neck, x0:x1 + 1] = 0
            body[top + 1:top + neck, x0:x1 + 1] = head[top:top + neck - 1, x0:x1 + 1]
        over(a, body, 0, 0)
        frames.append(a)
    for bow in (2, 3):  # đầu hạ thấp bấy nhiêu pixel, thân đứng yên
        rows = ['.' * len(base[0])] * bow + base[:neck - bow] + base[neck:]
        a = np.zeros((24, 24, 4), np.uint8)
        shadow(a, 11, 5.5 if small else 8, 2)
        over(a, sprite(rows, colours, 24, 24, 5 if small else 4, 22 - len(rows)), 0, 0)
        frames.append(a)
    return frames


def staff(a, p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        stroke(a, (p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy), INK)
    stroke(a, p, q, 'c98046')


def moses_staff():
    """0-1 chống gậy, 2-3 giơ gậy về phía trước."""
    frames = []
    for bob in (0, 1):
        a = figure(MOSES_COLOURS, None, bob)
        staff(a, (19, 4), (19, 21))
        for x, y, c in ((17, 12, 'eeb07c'), (18, 12, 'eeb07c'), (19, 12, 'eeb07c'), (17, 13, 'eeb07c'),
                        (18, 13, 'eeb07c'), (19, 13, 'eeb07c'), (20, 12, INK), (20, 13, INK), (19, 11, INK),
                        (18, 11, INK), (18, 14, INK), (19, 14, INK)):
            put(a, x, y, c)
        frames.append(a)
    for bob in (0, 1):
        a = figure(MOSES_COLOURS, None, bob, True)
        b = np.zeros_like(a)
        staff(b, (14, 10), (22, 1))
        over(b, a, 0, 0)
        for x, y in ((17, 6), (18, 6), (17, 7), (18, 7)):
            put(b, x, y, 'eeb07c')
        frames.append(b)
    return frames


# ---------- Xe ngựa Ai Cập ----------
HORSE = '''..............kk.k....
.............kekhk....
............kehhhhkk..
...........kehhhkhhhk.
...........kehrhhhhhk.
..........kehhrhkkkk..
..kkkkkkkkkhhhrk......
.kehhhhrhhhhhhhk......
kekhhhhrhhhhhhhk......
kekhhhhrhhhhhhhk......
kekhhhhrhhhhhhk.......
.k.khhkkkkkhhhk.......'''.split()
LEGS = (('...khk....khhk........', '...khk....khk.........', '...kkk....kkk.........'),
        ('..khk......khhk.......', '.khk........khk.......', '.kk..........kk.......'),
        ('....khk..khhk.........', '.....khk.khk..........', '.....kk..kk...........'))


def chariot(rider, face, body, horse):
    frames = []
    for t, legs in enumerate((0, 1, 0, 2)):
        a = np.zeros((32, 56, 4), np.uint8)
        shadow(a, 14, 13, 2, 29.5)
        shadow(a, 42, 11, 2, 29.5)
        lift = t % 2
        rows = MOSES[:]
        for i, row in face.items():
            rows[i] = row
        over(a, sprite(rows[:16], rider, 24, 24, 4, 2), 0, 1 - lift)
        # thùng xe
        for y in range(14, 24):
            for x in range(4, 23 - (y < 17)):
                edge = y in (14, 23) or x in (4, 21 if y < 17 else 22)
                put(a, x, y, INK if edge else ('f7d774' if y == 15 else body if (x + y) % 6 else 'f7d774'))
        stroke(a, (22, 21), (35, 19), INK); stroke(a, (22, 20), (35, 18), 'a8693a')
        over(a, sprite(HORSE + list(LEGS[legs]), dict(k=INK, h=horse, e='4a2f2c', r='d8402f'), 24, 18), 32, 13 - lift)
        stroke(a, (19, 14 - lift), (45, 17 - lift), '5a2a30')
        # bánh xe quay
        disc(a, 13, 24, 6.4, 6.4, INK); disc(a, 13, 24, 5.3, 5.3, 'd9a441'); disc(a, 13, 24, 3.7, 3.7, '6b452c')
        for k in range(3):
            g = math.pi * (k / 3 + t / 12)
            dx, dy = math.cos(g) * 4, math.sin(g) * 4
            stroke(a, (13 - dx, 24 - dy), (13 + dx, 24 + dy), 'f7d774')
        put(a, 13, 24, INK)
        frames.append(a)
    for t in (0, 1):  # kẹt trong bùn: bánh lún xuống, ngựa giậm chân tại chỗ
        a = np.zeros((32, 56, 4), np.uint8)
        over(a, frames[t], 0, 4)
        a[30:] = 0
        for x, rx in ((13, 12), (42, 10)):
            disc(a, x, 29, rx, 2.4, '4a4258'); disc(a, x - 1, 28.6, rx - 3, 1.3, '6d6478')
        frames.append(a)
    return frames


# ---------- Đồ vật ----------
def tent():
    a = np.zeros((32, 40, 4), np.uint8)
    shadow(a, 20, 19, 2.6, 29)
    for y in range(6, 30):
        half = (y - 5) * .72 + 1
        for x in range(40):
            d = x - 19.5
            if abs(d) <= half:
                edge = abs(d) > half - 1 or y == 29
                stripe = int(abs(d) / max(half, 1) * 5) % 2
                c = INK if edge else ('c9a878' if stripe else 'ead3a4') if d < 0 else ('a98058' if stripe else 'cdab7a')
                put(a, x, y, c)
    for y in range(14, 30):  # cửa lều
        for x in range(40):
            if abs(x - 19.5) <= (y - 13) * .30:
                put(a, x, y, '4a2f3a' if abs(x - 19.5) < (y - 13) * .30 - 1 else INK)
    stroke(a, (19, 2), (19, 6), INK); stroke(a, (20, 2), (20, 6), INK)
    return a


def cloud_pillar(t, night):
    """Cột mây. Ban đêm một bên mịt mù (trái), một bên soi sáng (phải), theo Xh 14,20."""
    h, w = 104, 40
    a = np.zeros((h, w, 4), np.uint8)
    ph = 2 * math.pi * t / 8
    r = np.random.RandomState(5)
    puffs = [(20 + (-1) ** i * r.uniform(2, 8), 97 - i * 3.0, r.uniform(8, 11), r.uniform(6, 8), r.uniform(0, 6))
             for i in range(31)]
    ramp = ('3a3f66', '59608c', '8d92b4', 'e8d9a8', 'fff2c0') if night else ('9fb4c8', 'c3d3df', 'dde8ec', 'f4f7f2', 'ffffff')
    y, x = np.mgrid[0:h, 0:w].astype(float)
    mask = np.zeros((h, w), bool)
    light = np.zeros((h, w))
    for cx, cy, rx, ry, k in puffs:
        cx += math.sin(ph + k) * 1.2
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        inside = d <= 1
        mask |= inside
        shade = .55 + (x - cx) / rx * .22 - (y - cy) / ry * .3
        light[inside] = shade[inside]
    if night:
        light = light * .45 + np.clip((x - 6) / 28, 0, 1) * .55
    bay = np.tile(B, (h // 4 + 1, w // 4 + 1))[:h, :w]
    idx = np.clip(np.floor(light * 4 + (bay - .5) * .7 + .5), 0, 4).astype(int)
    a[mask, :3] = np.array([hx(c)[0] for c in ramp])[idx][mask]
    a[mask, 3] = 255
    return a


# ---------- Nền chibi ----------
SHORES = {
    'day': dict(sea='2f6f9f 3a86b4 4a9cc4 63b4d2', foam='e8f6f4', crest='8fd0e0', wet='b98f52', sand='d9b36c',
                specks=('c79c58', 'e8c883'), rock=('5f4a50', '94808a', 'c4b4b4', 'b08a50'), grass=('a3ad50', '7f8a3c')),
    'night': dict(sea='16244c 1b2f5e 223b70 2c4a82', foam='a9bfe0', crest='4d6ca6', wet='4a4a68', sand='6d6680',
                  specks=('5f5a76', '7d7690'), rock=('2f2a48', '4f4a6a', '716c8c', '555070'), grass=('5f7470', '48595e')),
    'dawn': dict(sea='5a78a8 7a92b8 a8a8bc e0b8a8', foam='fff2dc', crest='f6d2b4', wet='c08f60', sand='e6bd7e',
                 specks=('d3a566', 'f4d79c'), rock=('6a4a56', 'a08088', 'd6bcb0', 'bd9058'), grass=('b0b058', '8a8c40')),
}


def shoreline(x):
    return 43 + 2.2 * math.sin(x * .16) + 1.3 * math.sin(x * .37 + 1)


def seashore(kind):
    p = SHORES[kind]
    w, h = 90, 120
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = hx(p['sand'])[0]
    r = np.random.RandomState(2)
    for i in range(170):
        x, y = r.randint(0, w - 2), r.randint(0, h)
        a[y, x:x + 2] = hx(p['specks'][i % 2])[0]
    sea = hx(p['sea'])
    for x in range(w):
        s = shoreline(x)
        for y in range(int(s) + 6):
            if y < s - 2:
                v = y / 42 * 3 + (B[y % 4, x % 4] - .5) * .8
                a[y, x] = sea[int(np.clip(round(v), 0, 3))]
            else:
                a[y, x] = hx(p['foam'] if y < s else p['wet'])[0]
    for x, y in ((10, 62), (82, 74), (8, 108), (80, 110)):
        disc(a, x, y + 2, 6, 3, p['rock'][3]); disc(a, x, y, 5.5, 4.2, p['rock'][0])
        disc(a, x - .5, y - .8, 4.4, 3.1, p['rock'][1]); disc(a, x - 1.5, y - 1.8, 2, 1.2, p['rock'][2])
    for x, y in ((66, 60), (24, 114), (58, 112)):
        for q in (-2, 0, 2):
            a[y - 2 - (q == 0):y + 1, x + q] = hx(p['grass'][0 if q == 0 else 1])[0]
    return a


def waves(t, kind):
    """Gợn sóng lăn tăn, đặt chồng lên mặt biển của nền [seashore]."""
    a = np.zeros((40, 88, 4), np.uint8)
    r = np.random.RandomState(9)
    for i in range(26):
        x, y, n, at = r.randint(0, 84), r.randint(1, 37), r.randint(3, 8), r.randint(0, 8)
        k = (t + at) % 8
        if k < 5:
            for q in range(n):
                put(a, x + q + k // 2, y - (0 < q < n - 1), SHORES[kind]['crest'])
    return a


def egypt():
    w, h = 90, 120
    a = np.zeros((h, w, 3), np.uint8)
    a[:] = hx('dfbd78')[0]
    r = np.random.RandomState(6)
    for i in range(180):
        x, y = r.randint(0, w - 2), r.randint(0, h)
        a[y, x:x + 2] = hx(['cba560', 'ecd190'][i % 2])[0]
    a[:8] = hx('7ab6da')[0]
    a[8:14] = hx('98c9e2')[0]
    for y in range(3, 14):  # kim tự tháp xa
        for cx, top in ((16, 3), (31, 7)):
            for x in range(w):
                if y >= top and abs(x - cx) <= (y - top) * 1.3:
                    a[y, x] = hx('e2c184' if x < cx else 'b98e58')[0]
    a[14:16] = hx('f2dca4')[0]
    a[16:34] = hx('d2a868')[0]
    for y in range(18, 34, 5):
        a[y] = hx('b98b52')[0]
        for x in range((y // 5 % 2) * 6, w, 12):
            a[y:min(y + 5, 34), x] = hx('b98b52')[0]
    a[34:37] = hx('b08a50')[0]
    for x0 in (40, 72):  # hai trụ cổng
        a[6:37, x0:x0 + 14] = hx(INK)[0]
        a[7:36, x0 + 1:x0 + 13] = hx('e6c488')[0]
        a[7:36, x0 + 10:x0 + 13] = hx('bf9458')[0]
        a[9:11, x0 + 1:x0 + 13] = hx('3f8fb0')[0]
        a[12:14, x0 + 1:x0 + 13] = hx('c2413f')[0]
        for y in range(18, 32, 4):
            a[y:y + 2, x0 + 4:x0 + 8] = hx('9a6b3f')[0]
    a[14:37, 54:72] = hx('5a3a34')[0]
    a[14:17, 54:72] = hx('f0b840')[0]
    a[37:41, 54:72] = hx('cba560')[0]
    for x, y in ((9, 48), (82, 58)):  # cây chà là
        for k in range(16):
            put(a, x + math.sin(k * .2) * 1.5, y - k, '7a4f34'); put(a, x + 1 + math.sin(k * .2) * 1.5, y - k, '9c6b45')
        for g in (-2.9, -2.4, -1.57, -.75, -.25, .2, 2.95):
            for q in range(8):
                put(a, x + math.cos(g) * q, y - 16 + math.sin(g) * q * .7 + q * q * .07, '3f7d43' if q % 3 else '6fae4c')
    return a


def sea_path():
    """Lối đi khô giữa hai bức tường nước, ban đêm: người đi từ trái sang phải."""
    w, h = 90, 120
    a = np.zeros((h, w, 3), np.uint8)
    p = SHORES['night']
    a[:] = hx('8f7f80')[0]
    r = np.random.RandomState(8)
    for i in range(130):
        x, y = r.randint(0, w - 2), r.randint(52, 98)
        a[y, x:x + 2] = hx(['7c6d72', 'a39290', '6d6a80'][i % 3])[0]
    sea = hx(p['sea'])
    for y in list(range(0, 20)) + list(range(98, h)):
        for x in range(w):
            v = (y / 20 if y < 20 else (h - y) / 22) * 2.6 + (B[y % 4, x % 4] - .5) * .8
            a[y, x] = sea[int(np.clip(round(v), 0, 3))]
    ramp = hx('5f9ccc 4585bc 3570a8 2a5c92 234c80')
    for x in range(w):  # mặt tường nước phía xa
        for y in range(20, 52):
            v = (y - 20) / 32 * 4 + (B[y % 4, x % 4] - .5) * .9 + .5 * math.sin(x * .55) * math.sin(x * .17 + 1)
            a[y, x] = ramp[int(np.clip(round(v), 0, 4))]
        top = 19 + round(math.sin(x * .3) * 1.1)
        a[top:top + 3, x] = hx('d8ecf8')[0]
        a[52:54, x] = hx('5f5668')[0]
        foot = 51 + round(math.sin(x * .45 + 1) * .8)
        a[foot:foot + 2, x] = hx('b8d6ee')[0]
        edge = 97 + round(math.sin(x * .27 + 2) * 1.2)
        a[edge:edge + 3, x] = hx('d8ecf8')[0]
        a[edge - 2:edge, x] = hx('5f5668')[0]
    for x, y in ((22, 38), (68, 33)):  # cá bơi trong tường nước
        for i, j in ((0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (2, -1), (1, 1), (2, 1), (-1, -1), (-1, 1)):
            put(a, x + i, y + j, '9cc8e6')
        put(a, x + 3, y, '1b2f5e')
    for x, y in ((12, 60), (76, 90), (50, 58)):  # sỏi và vỏ sò dưới đáy
        disc(a, x, y, 2.6, 1.6, '5f5668'); disc(a, x - .4, y - .6, 1.6, .9, 'b8a8a8')
    return a


def water_wall(t):
    """Vệt nước chảy trên bức tường nước của nền [sea_path]."""
    a = np.zeros((32, 88, 4), np.uint8)
    r = np.random.RandomState(12)
    for i in range(24):
        x, n, at = i * 88 // 24 + r.randint(0, 3), r.randint(3, 8), r.randint(0, 32)
        for q in range(n):
            put(a, x, (at + t * 4 + q) % 32, '8cc0e6' if q > 1 else 'd8ecf8')
    return a


# ---------- Tranh toàn cảnh ----------
NIGHT = dict(sky='0d1238 141b4a 1d2a62 2c4080 4562a0 7d92c0', wall='0f2350 17366c 215090 3272b0 5a9fd0 a4d4ec',
             sand='3c3656 575070 787090 a09aac c8c2c4', rock='17142e 262143 3b355c 575078', foam='eef8fc', glow='cfe0f4')
DAWN = dict(sky='3a3f7c 6a5a94 a8749c dc9490 f4bc8c fce0ac', wall='17386a 21528a 3576a8 5c9fc0 9cc8d0 f0dcc4',
            sand='6d5060 946a68 b98a74 dab088 f0d0a0', rock='2c1f3a 4a3350 6e4c60 966c70', foam='fffaf0', glow='ffe8c0')


def moses_from_behind(c, dy, light, with_staff):
    """Mô-sê đứng trên tảng đá, quay lưng lại, tay phải đưa về phía biển."""
    q = lambda pts: [(x, y - dy) for x, y in pts]
    yy = Y + dy
    rock = [(0, 240), (0, 214), (14, 207), (30, 209), (44, 203), (76, 203), (92, 209), (104, 220), (116, 240)]
    c.poly(q(rock), light['rock'], .75 - (yy - 203) / 44 + np.sin(X * .33 + yy * .5) * .1)
    if with_staff:
        c.line(q([(94, 158), (114, 108)]), '4a2c24', 3)
        c.line(q([(94, 158), (114, 108)]), 'd89a58', 1)
        c.line(q([(114, 108), (117, 104), (114, 101)]), 'd89a58', 2)
    # tay phải
    c.poly(q([(66, 158), (74, 153), (96, 139), (102, 144), (92, 158), (74, 172)]),
           '5e2a30 7d3a38 9c4a3c b5533f cc6e50', (X - 62) / 46 - (yy - 150) / 60)
    c.poly(q([(97, 139), (102, 133), (107, 133), (107, 139), (101, 145)]), 'b56a4c e09a66 fcd094', .7)
    if not with_staff:
        c.line(q([(106, 134), (111, 130)]), 'e09a66', 2)
    # áo và áo choàng xanh
    c.poly(q([(46, 206), (50, 170), (54, 152), (76, 152), (80, 172), (84, 206)]),
           '5e2a30 7d3a38 9c4a3c b5533f cc6e50', (X - 48) / 40 + np.sin(X * .9) * .1)
    c.poly(q([(38, 203), (45, 176), (50, 154), (60, 149), (71, 151), (75, 168), (74, 190), (70, 205)]),
           '1b2350 232f66 2f4088 3a4fa0 5f78c4', (X - 38) / 40 + np.sin(X * .75 + yy * .12) * .16)
    for x in (56, 74):
        c.poly(q([(x, 205), (x + 8, 205), (x + 9, 209), (x, 209)]), '8a4a40 c97f58', .5)
    # khăn đội đầu
    c.paint(((X - 64) / 11) ** 2 + ((yy - 139) / 12) ** 2 <= 1, '9c8878 c4b096 e4d4b8 fbf2dc', (X - 53) / 22, .5)
    c.poly(q([(53, 138), (75, 138), (77, 152), (73, 163), (56, 163), (50, 153)]),
           '9c8878 c4b096 e4d4b8 fbf2dc', (X - 50) / 27 + np.sin(X * .8) * .14, .5)
    c.line(q([(53, 137), (64, 139), (75, 136)]), 'c2413f', 2)


def draw_sea(t, dy, closing):
    """Vẽ 200 dòng bắt đầu từ dòng [dy] của tranh cao 240."""
    p = DAWN if closing else NIGHT
    c = C()
    yy = Y + dy
    ph = 2 * math.pi * t / N
    vx, hy = (118 if closing else 96), 122  # điểm tụ, chân trời
    c.paint(np.ones((H, W), bool), p['sky'], yy / 124)
    r = np.random.RandomState(21)
    if closing:
        for i in range(9):  # mây sớm
            x, y, n = r.randint(0, 180), r.randint(14, 90), r.randint(16, 44)
            c.paint(((X - x) / n) ** 2 + ((yy - y) / 2.6) ** 2 <= 1, 'dc9490 f4bc8c fff0d0', .75 - (yy - y) / 6)
    else:
        for i in range(70):
            x, y = r.randint(0, 180), r.randint(2, 96)
            if (i + t) % 8 or i % 3:
                c.px(x, y - dy, 'fff6dc' if i % 4 == 0 else '8ea6d8')
        d = np.hypot(X - 146, yy - 34)
        c.paint(d < 20, '1d2a62 2c4080', .9 - d / 24)
        c.paint(d < 12, 'cfd4e4 f0ecd8 fffbea', .9 - (X - 140) / 30 + (yy - 34) / 60)
    # đáy biển
    k = np.clip((yy - hy) / 118, 0, 1)
    c.paint(yy >= hy, p['sand'], .35 + .5 * np.exp(-((X - vx) / (12 + 60 * k)) ** 2)
            + np.sin((X - vx) / (.06 + k) * .16) * .07 + np.sin(yy * yy * .012) * .08)
    # ánh sáng cuối lối đi
    d = np.hypot((X - vx), (yy - hy) * 1.6)
    if not closing:
        c.paint((d < 20) & (BAY < 1.15 - d / 20), '4562a0 7d92c0 cfe0f4 eef8fc', 1.05 - d / 18, .5)
    # hai bức tường nước
    for side in (-1, 1):
        far, near = 7, (vx if side < 0 else W - vx)
        s = np.clip(((X - vx) * side - far) / (near - far), 0, 1.15)  # 0 ở xa, 1 ở gần
        near_side = (X - vx) * side >= far
        if closing:
            crest = hy - 10 - 74 * s ** .8 - 7 * np.sin(s * 9 + ph) * s
            foot = hy + 4 + 190 * s ** 1.15
        else:
            crest = hy - 8 - 74 * s ** .9 - 2.2 * np.sin(s * 22 + ph)
            foot = hy + 3 + 84 * s
        m = near_side & (yy >= crest) & (yy <= foot)
        u = (yy - crest) / np.maximum(foot - crest, 1)
        flow = np.sin(s ** .6 * 60 + np.sin(u * 5 + side) * 1.2) * .13 + np.sin(u * 16 - ph + s * 9) * .10
        c.paint(m, p['wall'], .82 - u * .62 + flow - s * .08)
        thick = 1.5 + 5 * s
        c.paint(near_side & (np.abs(yy - crest) < thick), p['wall'].split()[-1] + ' ' + p['foam'],
                .75 + np.sin(X * .9 + ph) * .3)
        c.paint(near_side & (np.abs(yy - foot) < 1 + 3.5 * s), p['wall'].split()[-2] + ' ' + p['foam'],
                .6 + np.sin(X * .7 - ph) * .4)
        for i in range(26):  # bụi nước bay
            z, q = r.rand(), (r.rand() + t / N) % 1
            x = vx + side * (far + z * (near - far)) - q * 9
            y = hy - 10 - 74 * z ** .85 - q * 13
            c.px(x, y - dy, p['foam'] if q < .6 else p['wall'].split()[-1])
    if closing:
        army(c, dy, vx, hy, t)
        front = 183 + 4 * np.sin(X * .09 + ph) + 2 * np.sin(X * .23 - ph)
        c.paint((yy > front) & (yy >= hy), p['wall'], .62 - (yy - front) / 80 + np.sin(X * .2 + yy * .5 - ph) * .14)
        c.paint(np.abs(yy - front) < 3, p['wall'].split()[-1] + ' ' + p['foam'], .7 + np.sin(X * .8 + ph) * .3)
    moses_from_behind(c, dy, p, not closing)
    return c.a


CHARIOT_FAR = ('''.k.......
kkk...kk.
kkk..kkkk
kkkkkkk..
.kk.k.k..'''.split(), '''...kk..........
...kk..........
..kkkk.....kk..
..kkkk....kkkk.
.kkkkk...kkk.kk
.kkkkkkkkkkk...
.kkkkk.kkkkk...
..kkk..k...k...
..kkk..k...k...'''.split())


def army(c, dy, vx, hy, t):
    """Đoàn xe ở rất xa, chỉ là bóng nhỏ giữa hai con sóng."""
    for x, y, near in ((vx - 4, hy + 10, 0), (vx - 8, hy + 20, 0), (vx - 1, hy + 32, 1), (vx - 15, hy + 46, 1)):
        rows = CHARIOT_FAR[near]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'k':
                    c.px(x + i, y + j - len(rows) + (t // 2 + x) % 2 - dy, '3a2338')


def army_far(t):
    """Quân Ai Cập từ xa kéo đến, bụi mù phía sau."""
    a = np.zeros((24, 40, 4), np.uint8)
    r = np.random.RandomState(3)
    for i in range(12):
        x, y = 3 + r.uniform(0, 24), 21 - r.uniform(0, 9)
        q = 1 + .18 * math.sin(2 * math.pi * t / 8 + i)
        disc(a, x, y, 5 * q, 3 * q, ('c9a261', 'dcc08a', 'ecd8a8')[i % 3])
    for x, y, near in ((2, 12, 0), (13, 11, 0), (22, 14, 1), (6, 21, 1), (24, 23, 1)):
        rows = CHARIOT_FAR[near]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'k':
                    put(a, x + i, y + j - len(rows) + (t // 2 + x) % 2, '5a2f34' if j < 2 else '3a2338')
    return a


def red_sea(t, closing):
    return np.concatenate([draw_sea(t, 0, closing)[:40], draw_sea(t, 40, closing)])


# ---------- Avatar và bìa ----------
def israelite_avatar():
    c = C()
    c.paint(X < 48, '20405a 2f6480 4a8ca4 8fc0c4', (X - 4) / 60 + (Y - 6) / 90, .9)
    c.poly([(0, 48), (5, 39), (14, 34), (34, 34), (43, 39), (47, 48)], '4a5230 6b7a40 8c9a50 adb868', X / 52 + np.sin(X * .8) * .12)
    c.poly([(0, 48), (5, 39), (14, 33), (20, 48)], '4a2f22 6b4830 8f6640', X / 20 + np.sin(X + Y * .3) * .15)
    c.paint(el(24, 19, 15, 17) | pm([(9, 18), (39, 18), (42, 34), (34, 40), (14, 40), (6, 34)]),
            '5a3f30 8a6844 b48f5c d8b780 efd6a4', .15 + X / 50 - (Y - 20) / 110 + np.sin((X - 24) * .55 + np.abs(Y - 20) * .1) * .13, .6)
    c.paint(el(24.5, 21, 10.8, 14.5), '2a1a30 4a3240', X / 60)
    c.paint(el(25, 21, 9, 12), '7a3f34 a85f45 cf8757 efb27a ffd49c', .12 + (X - 15) / 22 - (Y - 20) / 80, .45)
    c.paint((np.abs(Y - 10.5 - ((X - 25) / 9) ** 2 * 1.2) < 1.6) & (np.abs(X - 25) < 10.5), '2f4a30 4f7a4a 7da668', (X - 14) / 22, .3)
    # lông mày nhướng, mắt mở to vì sợ
    c.line([(18, 16), (22, 14)], '4a2a1e', 1); c.line([(28, 14), (32, 16)], '4a2a1e', 1)
    for x in (18, 28):
        c.line([(x, 17), (x + 4, 17)], '5a2c30', 1)
        for y in (18, 19, 20):
            c.line([(x, y), (x + 4, y)], 'fffaf0', 1)
        c.line([(x + 2, 18), (x + 2, 20)], '3a1f1a', 1); c.px(x + 3, 19, '3a1f1a'); c.px(x + 3, 18, '6b3a24')
        c.line([(x + 1, 21), (x + 3, 21)], 'a85f45', 1)
    c.line([(25, 17), (25, 23)], 'ffdcae', 1); c.line([(24, 19), (23, 23)], 'a85f45', 1); c.line([(23, 24), (27, 24)], '8a4a3a', 1)
    beard = pm([(15, 22), (18, 25), (21, 26), (29, 26), (32, 25), (35, 22), (35, 30), (31, 37), (25, 40), (19, 37), (15, 30)])
    c.paint(beard, '2f1c1a 4a2c22 6b4230 8c5c40', (X - 13) / 24 + np.sin(X * 1.25 + np.sin(Y * .5)) * .17, .4)
    c.paint(el(25.5, 30, 3.6, 2.6), '5a1c24 8a2f34', (Y - 27) / 6); c.line([(23, 28), (28, 28)], 'fffaf0', 1)
    return c.a[:48, :48]


def cover():
    """Bìa 48×48: Mô-sê giơ gậy trước lối đi giữa hai bức tường nước."""
    a = np.zeros((48, 48, 3), np.uint8)
    for y in range(48):
        a[y] = hx(['7ab6da', '98c9e2', 'b8dae6', 'd8e6dc'][min(3, y // 7)])[0]
    ramp = hx('8fd0e0 63b4d2 4a9cc4 3a86b4 2f6f9f')
    for y in range(48):
        for x in range(48):
            d = abs(x - 26.5)
            crest, foot = 23 - d * .72, 25 + d * 1.15
            if y >= 24:
                a[y, x] = hx('d9b36c' if (x * 7 + y * 5) % 11 else 'e8c883')[0]
            if d >= 3 and crest <= y <= foot:
                v = (y - crest) / (foot - crest) * 4 + (B[y % 4, x % 4] - .5) * .9 + math.sin(d * 1.3) * .5
                a[y, x] = ramp[int(np.clip(round(v), 0, 4))]
            if d >= 3 and (abs(y - crest) < 1.3 or abs(y - foot) < .9):
                a[y, x] = hx('f4fbfa')[0]
    over(a, moses_staff()[2], 13, 23)
    return a


if __name__ == '__main__':
    save('panoramas/red_sea_parting', [red_sea(t, False) for t in range(8)])
    save('panoramas/red_sea_closing', [red_sea(t, True) for t in range(8)])
    save('avatars/israelite', [israelite_avatar()])
    save('covers/red_sea', [cover()])
    save('backgrounds/egypt_gate', [egypt()])
    save('backgrounds/sea_path_night', [sea_path()])
    for kind in SHORES:
        save(f'backgrounds/seashore_{kind}', [seashore(kind)])
        save(f'props/waves_{kind}', [waves(t, kind) for t in range(8)])
    save('props/water_wall', [water_wall(t) for t in range(8)])
    save('props/tent', [tent()])
    save('props/army_far', [army_far(t) for t in range(8)])
    save('characters/kneeling_moses', kneeling(MOSES_COLOURS))
    save('characters/kneeling_man', kneeling(MAN))
    save('characters/kneeling_man_2', kneeling(MAN2))
    save('characters/kneeling_woman', kneeling(WOMAN, veil=True))
    save('characters/kneeling_child', kneeling(CHILD_COLOURS, small=True))
    save('props/cloud_pillar_day', [cloud_pillar(t, False) for t in range(8)])
    save('props/cloud_pillar_night', [cloud_pillar(t, True) for t in range(8)])
    save('characters/moses_staff', moses_staff())
    save('characters/israelite_man', people(MAN))
    save('characters/israelite_man_2', people(MAN2))
    save('characters/israelite_woman', people(WOMAN, VEIL))
    save('characters/israelite_child', child())
    save('characters/egyptian_soldier', people(SOLDIER, SHAVEN))
    save('characters/pharaoh_chariot', chariot(PHARAOH, SHAVEN, 'c2413f', 'f2ead6'))
    save('characters/egyptian_chariot', chariot(SOLDIER, SHAVEN, '3f7f9c', '9a6238'))
