"""Tranh cho truyện "Bảy ngày sáng tạo".

Chạy từ thư mục gốc của dự án: python3 tool/art/creation.py
Cần numpy và pillow. Cả truyện dùng tranh toàn cảnh 180×240. Từ ngày thứ ba,
mọi trang nhìn cùng một vùng đất từ cùng một chỗ, để trẻ thấy nó đầy dần lên.
"""
import math

import pixelart

pixelart.set_canvas(180, 240)
from pixelart import *  # noqa: E402  phải sau set_canvas
from burning_bush import light_rays  # noqa: E402

INK = '2a1a30'
HY = 118  # đường chân trời
ALL = np.ones((H, W), bool)

THEMES = {
    'day': dict(
        sky='4f97c9 6fb0d8 92c6e2 b8dcea dcecec', cloud='a9d3e6 d6ebf2 fbfbf4',
        sea='17507e 22699a 3a8ab4 62b0cc 9ad4de', foam='f4fbfa',
        hills='4f7f8c 6b9c98 8db8a4 b4d2b0', grass='2f6b3a 468a40 68a848 93c456 c2dc74',
        bare='7a5644 9a7050 ba8e62 d6b07c ecd09c', far='6b6a80 8c8290 b09c98 d0b8a4',
        leaf='1f5236 2f7040 4c9246 78b450 aed468', bark='4a2c28 6e4634 966648'),
    'night': dict(
        sky='0b1036 121a4a 1c2a64 2c4282 4a64a2', cloud='1c2a64 2c4282 4a64a2',
        sea='0a1838 10264e 1a3a6c 2c5890 5484b4', foam='a8c8e8',
        hills='1a2a50 24385e 30486c 3e5a7a', grass='10283a 183a46 24504e 346858 4c8264',
        bare='1a1c3c 28284c 38365c 4a486e 605e82', far='1c2448 28325a 36426c 48567e',
        leaf='0c2030 143040 1e444a 2c5a54 44765e', bark='14142c 20203c 30304e'),
    'dusk': dict(
        sky='45488c 7a62a0 b877a0 e8957e f8bc78 fce0a0', cloud='c87a98 f0a088 fcd8a4',
        sea='2c3a70 4a5088 7c6a98 c08a94 f4bc8c', foam='fff0cc',
        hills='5a5484 74668c 94788e b4908e', grass='2c4a40 446444 688048 9a9c50 d0bc64',
        bare='5a4050 7a5458 9c6e60 c08e6c e0b484', far='5c5080 786488 987c90 b89894',
        leaf='1e3a38 2e5440 4c7044 7c9048 bcb45c', bark='3a2230 5a3638 80503e'),
    'dawn': dict(
        sky='86b4dc a8c8e0 cadce0 ecdfc8 fae4b4 fff4cc', cloud='e4d4cc f8e8d0 fffdf0',
        sea='3a6e9c 5a92b4 86b6c4 b8d4cc f4ecc8', foam='fffdf0',
        hills='7c98ac 9cb4b4 bccab8 dadcbc', grass='3c7444 5a9448 82b250 b0cc62 dce484',
        bare='8a6450 aa8060 c8a074 e2c08c f4dcac', far='8c8c9c aca4a4 ccbcac e4d4b8',
        leaf='2a5e3e 40804a 649e4e 94be5a c8dc78', bark='54342c 7a523c a27450'),
}


def phase(t):
    return 2 * math.pi * t / N


# ---------- Bầu trời và biển ----------
def sky(c, th, bottom=HY):
    c.paint(Y < bottom, th['sky'], Y / bottom)


def clouds(c, th, t, seed=31, low=62, cover=.56):
    n = fbm(seed, 48, 12)
    n -= np.clip((Y - low) / 30, 0, 1) + np.clip((8 - Y) / 30, 0, 1)
    n += .012 * math.sin(phase(t))
    c.paint((Y < HY) & (n > cover), th['cloud'], (n - cover) * 5 + .15, .6)


def sea(c, th, t, top=HY, mask=None, sparkle=True):
    m = (Y >= top) if mask is None else mask
    k = np.clip((Y - top) / (H - top), 0, 1)
    ph = phase(t)
    wave = np.sin(X / (3 + 16 * k) + np.sin(Y * .9) * 2 + ph) * np.sin(np.maximum(Y - top, 0) ** .7 * 3.1 - ph)
    c.paint(m, th['sea'], .86 - k * .75 + wave * .13, .8)
    if not sparkle:
        return
    r = np.random.RandomState(5)
    for i in range(60):
        z = r.rand() ** 1.5
        x, y, n = r.randint(0, W), int(top + 2 + z * (H - top - 4)), int(2 + z * 8)
        if (i + t) % 8 < 5:
            for q in range(n):
                xx = x + q + int(round(math.sin(ph + i)))
                if 0 <= xx < W and m[y, xx]:
                    c.px(xx, y, th['foam'] if i % 3 == 0 else th['sea'].split()[-1])


def rays(c, t, x0=112, y0=-46, reach=215, colour='fff6cc', power=.62):
    """Ánh sáng từ trên chiếu xuống khi Thiên Chúa phán."""
    v = light_rays(c.a, t, x0, y0, lambda x, y: np.clip((reach - y) / 100, 0, 1))
    c.a = np.round(c.a + (np.array(hx(colour)[0]) - c.a) * v[..., None] * power).astype(np.uint8)


def glow(c, cx, cy, radius, colours, squash=1.0):
    """Quầng sáng gồm vài vòng chấm, vòng ngoài thưa hơn vòng trong."""
    d = np.hypot(X - cx, (Y - cy) * squash)
    for i, k in enumerate(colours.split()):
        rad = radius * (1 - i / len(colours.split()))
        c.a[(d < rad) & (BAY < (rad - d) / rad * 1.3)] = hx(k)[0]


# ---------- Vùng đất ----------
def coast(y, t=0):
    """Mép nước: phía trái là vịnh biển, càng gần người xem đất càng chiếm hết bề ngang."""
    u = (y - HY) / 60
    edge = 104 - 118 * np.clip(u, 0, 2) ** 1.35 + 7 * np.sin(y * .16) + 3 * np.sin(y * .43 + 1)
    return edge + 1.4 * math.sin(phase(t))


def land(c, th, t, green, sink=0):
    """[sink] > 0: đất mới nhô lên, còn thấp dưới mặt nước bấy nhiêu pixel."""
    x = np.arange(W)
    base = np.interp(x, [0, 78, 104, 126, 146, 164, 180], [140, 128, 104, 78, 62, 74, 66])
    peak = base + ridge(7, 6, 10, 16) + sink * 1.3
    n = fbm(12, 8, 14)
    far = Y < HY + sink * .2
    c.paint((Y >= peak) & far, th['hills'] if green else th['far'],
            np.clip(.5 - slope(peak) * .3, .05, .95)[None, :] * .8 + (n - .5) * .6 - (Y - peak) / 260 + .1)
    if green and th is not THEMES['night']:  # chỏm sáng trên đỉnh núi
        c.paint((Y >= peak) & (Y < peak + (86 - peak) * (.15 + n * .75)), th['cloud'], .95 - (Y - peak) / 22)
    edge = coast(Y - sink, t)
    m = (Y >= HY) & (X > edge) if not sink else (Y >= HY + sink * .2) & (X > edge + sink)
    k = (Y - HY) / (H - HY)
    ramp = th['grass'] if green else th['bare']
    roll = np.sin(X * .035 + Y * .05) * .12 + np.sin(np.maximum(Y - HY, 0) ** .8 * .9 + X * .02) * .05
    c.paint(m, ramp, .74 - k * .34 + roll + (fbm(50, 16, 5) - .5) * .55)
    beach = m & (X < edge + (2 + 10 * k + (0 if green else 3)) + (sink and sink * .4))
    c.paint(beach, th['bare'], .85 + (noise(8, 4, 3) - .5) * .4)
    foam = (Y >= HY) & (np.abs(X - edge - (sink or 0)) < 1 + 3 * k + sink * .16)
    c.paint(foam, th['sea'].split()[-1] + ' ' + th['foam'], .7 + np.sin(Y * .8 + phase(t)) * .4)
    return m & ~beach & ~foam


def rocks(c, th, places):
    for x, y, a, b in places:
        p = [(x - a, y + b * .6), (x - a * .7, y - b * .4), (x - a * .1, y - b), (x + a * .6, y - b * .5), (x + a, y + b * .6)]
        c.poly(p, th['far'], .5 - (X - x) / a * .3 - (Y - y) / b * .25 + (noise(60, 4, 4) - .5) * .3)


ROCKS = ((150, 208, 17, 12), (120, 160, 7, 5), (22, 222, 14, 9), (84, 186, 6, 4))


def tree(c, th, x, y, size, seed, t, fruit=None):
    """Cây tán tròn, gốc ở (x, y); tán gồm nhiều cụm lá."""
    r = np.random.RandomState(seed)
    hgt = size * 1.25
    wdt = max(1, size * .13)
    c.poly([(x - wdt * 1.7, y), (x - wdt * .7, y - hgt * .5), (x - wdt * .8, y - hgt), (x + wdt * .8, y - hgt),
            (x + wdt * .7, y - hgt * .5), (x + wdt * 1.7, y)], th['bark'], .9 - (X - x + wdt) / (wdt * 3 + 1))
    sway = math.sin(phase(t) + seed) * (.7 if size > 14 else 0)
    tufts = [(0, -1.0, .72)] + [(r.uniform(-.75, .75), r.uniform(-1.55, -.75), r.uniform(.34, .5)) for _ in range(9)]
    tufts.sort(key=lambda q: -q[1])
    tex = (noise(seed + 90, 3, 2.5) - .5)
    for dx, dy, rad in tufts:
        cx, cy, rr = x + dx * size + sway, y + dy * size - size * .25, rad * size
        d = ((X - cx) / rr) ** 2 + ((Y - cy) / (rr * .85)) ** 2 + tex * .5
        c.paint(d <= 1, th['leaf'], .5 - (X - cx) / rr * .22 - (Y - cy) / rr * .34 + tex * .5, .7)
    if fruit:
        for i in range(int(size * .55)):
            a, q = r.uniform(0, 6.3), r.uniform(.1, .8)
            fx, fy = x + math.cos(a) * q * size + sway, y - size * 1.3 + math.sin(a) * q * size * .7
            for ox, oy, k in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)):
                c.px(fx + ox, fy + oy, fruit.split()[k])


def palm(c, th, x, y, hgt, t):
    pts = [(x + 5 * math.sin(u * 1.5) * hgt / 40, y - u * hgt) for u in np.linspace(0, 1, 8)]
    c.line(pts, th['bark'].split()[0], 4); c.line(pts, th['bark'].split()[2], 2)
    tx, ty = pts[-1]
    for i, a in enumerate((-2.9, -2.4, -1.8, -1.2, -.6, -.1, .35, 2.8)):
        s = math.sin(phase(t) + i) * .05
        q = [(tx + math.cos(a + s) * u * 17, ty + math.sin(a + s) * u * 13 + u * u * 11) for u in np.linspace(0, 1, 7)]
        c.line(q, th['leaf'].split()[1 + i % 3], 3); c.line(q, th['leaf'].split()[3], 1)


def meadow(c, th, m, t, flowers=True):
    """Cỏ và hoa rải trên thảm cỏ [m]."""
    r = np.random.RandomState(17)
    g = th['leaf'].split()
    dots = ('f27a7a fff0f0', 'fbd65a fff6c0', 'f4f0fa ffd86a', 'c48ae0 f4dcfa')
    if th is THEMES['night']:
        dots = ('5a5488 7a78a8',) * 4
    for i in range(210):
        x, y = r.randint(3, W - 3), int(HY + 6 + r.rand() ** .7 * 112)
        if y >= H or not m[y, x]:
            continue
        big = y > 170
        s = int(round(math.sin(phase(t) + x * .1) * .6)) if big else 0
        if i % 3 or not flowers:
            for ox in ((-2, 0, 2) if big else (0,)):
                hgt = (5 if ox == 0 else 3) if big else 2
                for q in range(hgt):
                    c.px(x + ox + (s if q > 2 else 0), y - q, g[1 if q < hgt - 1 else 3])
        else:
            a, b = dots[i % 4].split()
            if big:
                c.line([(x, y), (x + s, y - 4)], g[1])
                for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    c.px(x + s + ox, y - 5 + oy, a)
                c.px(x + s, y - 5, b)
            else:
                c.px(x, y, a); c.px(x + 1, y, a)


def bush(c, th, x, y, rx, ry, seed, berries=None):
    tex = noise(seed, 3, 2.5) - .5
    r = np.random.RandomState(seed)
    for dx, dy, q in ((0, 0, 1), (-.6, .25, .7), (.6, .25, .7), (-.2, .4, .75), (.35, .45, .7)):
        cx, cy = x + dx * rx, y + dy * ry
        d = ((X - cx) / (rx * q)) ** 2 + ((Y - cy) / (ry * q)) ** 2 + tex * .6
        c.paint((d <= 1) & (Y <= y + ry), th['leaf'], .55 - (Y - cy) / ry * .35 - (X - cx) / rx * .15 + tex * .7, .7)
    for _ in range(9 if berries else 0):
        c.px(x + r.uniform(-.8, .8) * rx, y + r.uniform(-.6, .7) * ry, berries)


def garden(c, th, m, t, behind=None):
    """Cây cối ở xa, rồi cây lớn đứng bên phải. [behind] vẽ con vật đứng xa hơn cây lớn, để tán lá che lên nó."""
    for x, y, s, q in ((118, 124, 5, 1), (128, 126, 6, 2), (142, 125, 5, 3), (156, 128, 7, 4), (172, 128, 7, 5), (106, 131, 6, 6),
                       (134, 135, 8, 7), (168, 140, 10, 8), (112, 144, 9, 9), (92, 152, 8, 12)):
        tree(c, th, x, y, s, q, t)
    palm(c, th, 58, 176, 40, t)
    meadow(c, th, m, t)
    if behind:
        behind()
    tree(c, th, 152, 206, 34, 21, t, 'e0483c ff9a70' if th is not THEMES['night'] else '4a3a6a 6a5a8a')
    bush(c, th, 6, 226, 16, 11, 40, 'f27a7a')
    bush(c, th, 172, 226, 18, 12, 41, 'fbd65a')


# ---------- Hình có viền: muông thú, chim, cá, người ----------
class Stamp:
    """Hình nhỏ vẽ riêng trên nền trong suốt rồi đặt lên tranh, có viền đậm cho rõ."""

    def __init__(s, w, h):
        s.w, s.h = w, h
        s.a = np.zeros((h, w, 4), np.uint8)
        s.y, s.x = np.mgrid[0:h, 0:w].astype(float)
        s.b = np.tile(B, (h // 4 + 1, w // 4 + 1))[:h, :w]

    def fill(s, m, ramp, v):
        q = np.array(hx(ramp))
        i = np.clip(np.floor(np.clip(v, 0, 1) * (len(q) - 1) + (s.b - .5) * .6 + .5), 0, len(q) - 1).astype(int)
        s.a[m, :3] = q[i][m]
        s.a[m, 3] = 255

    def oval(s, cx, cy, rx, ry, ramp):
        m = ((s.x - cx) / rx) ** 2 + ((s.y - cy) / ry) ** 2 <= 1
        s.fill(m, ramp, .55 - (s.y - cy) / ry * .45 - (s.x - cx) / rx * .1)

    def poly(s, pts, ramp, v=.5):
        i = Image.new('1', (s.w, s.h)); ImageDraw.Draw(i).polygon([tuple(p) for p in pts], fill=1)
        s.fill(np.array(i), ramp, np.full((s.h, s.w), v) if isinstance(v, float) else v)

    def line(s, pts, colour, w=1):
        i = Image.new('1', (s.w, s.h)); ImageDraw.Draw(i).line([tuple(p) for p in pts], fill=1, width=w)
        s.a[np.array(i)] = (*hx(colour)[0], 255)

    def dot(s, x, y, colour):
        s.a[int(y), int(x)] = (*hx(colour)[0], 255)

    def outline(s, colour=INK):
        f = np.pad(s.a[..., 3] > 0, 1)
        near = f[:-2, 1:-1] | f[2:, 1:-1] | f[1:-1, :-2] | f[1:-1, 2:]
        s.a[near & (s.a[..., 3] == 0)] = (*hx(colour)[0], 255)
        return s

    def on(s, c, x, y, flip=False, tint=None, amount=.35):
        """Đặt lên tranh, (x, y) là giữa cạnh dưới."""
        a = s.a[:, ::-1] if flip else s.a
        x, y = int(x - s.w // 2), int(y - s.h)
        for j, i in zip(*np.nonzero(a[..., 3])):
            if 0 <= j + y < H and 0 <= i + x < W:
                p = a[j, i, :3].astype(float)
                if tint:
                    p += (np.array(hx(tint)[0]) - p) * amount
                c.a[j + y, i + x] = p


def legs(s, xs, y0, y1, colour, w=3):
    """Chân thú: bốn chân dồn về hai đầu thân, chừa khoảng trống ở giữa."""
    for x in xs:
        s.line([(x, y0), (x, y1)], colour, w)


def elephant(n):
    s = Stamp(62, 50); g = '5a5a74 7a7c92 9a9eb0 bcc2cc'
    legs(s, (18, 30), 34, 47, '6a6a82', 6)
    legs(s, (13, 35), 34, 47, '8a8ca2', 6)
    s.oval(25, 26, 17, 13, g)
    s.line([(8, 24), (5, 33)], '6a6a82', 2)
    s.poly([(47, 20 + n), (54, 22 + n), (55, 34 + n), (52, 42 + n), (48, 41 + n), (50, 34 + n), (46, 28 + n)], g, .55)
    s.oval(43, 19 + n, 9, 10, g)
    s.oval(36, 20 + n, 7, 10, '6a6a82 8a8ca2 aeb2c2')
    s.line([(47, 28 + n), (53, 30 + n)], 'fff6e4', 2)
    s.outline(); s.dot(47, 17 + n, INK); s.dot(47, 18 + n, INK)
    return s


def lion(n):
    s = Stamp(48, 36); g = 'b87838 d89a4c f0be6c'
    legs(s, (13, 27), 22, 33, 'b87838', 3)
    legs(s, (10, 30), 22, 33, 'd89a4c', 3)
    s.line([(8, 19), (4, 14), (3, 8)], 'd89a4c', 2); s.oval(3, 7, 2, 2.5, '7a4428 9a5a30')
    s.oval(20, 20, 13, 7, g)
    s.oval(33, 14 + n, 10, 11, '7a3c24 9a5230 c07038')
    s.oval(35, 14 + n, 6, 6.5, g)
    s.oval(38, 17 + n, 3, 2.4, 'f0be6c fce0a4')
    s.outline(); s.dot(35, 12 + n, INK); s.dot(38, 12 + n, INK); s.dot(39, 15 + n, INK); s.dot(38, 15 + n, INK)
    return s


def deer(n):
    s = Stamp(36, 42); g = '9a5c34 bc7c48 dca268'
    legs(s, (11, 21), 28, 39, '8a5030', 2)
    legs(s, (9, 23), 28, 39, 'bc7c48', 2)
    s.oval(16, 25, 10, 6, g); s.oval(6, 22, 2, 2, 'fff0d8 fff0d8')
    s.poly([(20, 24), (24, 12 + n), (28, 12 + n), (26, 27)], g, .6)
    s.oval(28, 12 + n, 5, 3.4, g)
    for q in (0, 4):
        s.line([(24 + q, 9 + n), (22 + q, 4 + n), (24 + q, 1 + n)], 'e8d0a0'); s.line([(22 + q, 5 + n), (19 + q, 3 + n)], 'e8d0a0')
    for x, y in ((11, 22), (15, 21), (19, 23), (13, 25)):
        s.dot(x, y, 'fff0d8')
    s.outline(); s.dot(28, 11 + n, INK); s.dot(32, 12 + n, INK)
    return s


def cow(n):
    s = Stamp(50, 36); g = 'd8ccc0 f0e8dc fffaf0'
    legs(s, (12, 28), 23, 33, 'c8b8ac', 3)
    legs(s, (9, 31), 23, 33, 'f0e8dc', 3)
    s.line([(6, 14), (4, 24)], 'd8ccc0'); s.oval(20, 18, 15, 8, g)
    s.oval(14, 15, 5, 4, '6a4434 7e5440'); s.oval(27, 20, 4, 4, '6a4434 7e5440')
    s.oval(38, 13 + n, 6, 6, '6a4434 7e5440 946650'); s.oval(41, 17 + n, 4, 3, 'e8a898 f8c8b8')
    s.line([(33, 8 + n), (31, 4 + n)], 'fff0c8', 2); s.line([(42, 7 + n), (44, 4 + n)], 'fff0c8', 2)
    s.outline(); s.dot(37, 12 + n, 'fffaf0'); s.dot(38, 12 + n, INK); s.dot(42, 17 + n, INK)
    return s


def ewe(n):
    s = Stamp(30, 24)
    legs(s, (10, 18), 15, 21, '5b464c', 2)
    for x, y, q in ((9, 11, 6), (15, 10, 7), (20, 12, 5), (13, 14, 6)):
        s.oval(x, y, q, q * .8, 'c8b8ac ece0ca fff8e8')
    s.oval(24, 10 + n, 4, 3.6, '4a3840 6b5058'); s.oval(21, 8 + n, 2.4, 1.6, '6b5058 7d646a')
    s.outline(); s.dot(25, 9 + n, 'fffaf0')
    return s


def rabbit(n):
    s = Stamp(18, 20); g = 'b09078 d0b49c ecd8c4'
    s.oval(8, 14, 5.5, 4, g); s.oval(12, 10 + n, 3.4, 3, g); s.oval(3, 13, 1.6, 1.6, 'fffaf0 fffaf0')
    s.line([(11, 8 + n), (10, 3 + n)], 'd0b49c', 2); s.line([(14, 8 + n), (14, 3 + n)], 'ecd8c4', 2)
    s.outline(); s.dot(13, 9 + n, INK)
    return s


def tortoise(n):
    s = Stamp(30, 18); g = '6a8a4c 8cac5c b0cc78'
    s.oval(8, 14, 3, 2, g); s.oval(18, 14, 3, 2, g); s.oval(24 + n, 9, 3.6, 3, g)
    s.oval(13, 9, 9, 6, '5a3c28 7e5834 a87c48 c89c60')
    for x in (9, 13, 17):
        s.line([(x, 5), (x - 1, 11)], '5a3c28')
    s.outline(); s.dot(25 + n, 8, INK)
    return s


def lizard(n):
    s = Stamp(32, 14); g = '2f8a5c 4cb070 84d48c'
    s.line([(3, 10 - n), (7, 8), (12, 8)], '4cb070', 2)
    for x in (12, 20):
        s.line([(x, 8), (x - 2, 12)], '2f8a5c', 2)
    s.oval(16, 8, 7, 2.6, g); s.oval(25, 7, 3.6, 2.5, g)
    s.outline(); s.dot(26, 6, INK)
    return s


# Mỗi loài: thân trên, bụng, cánh gần, lông mép cánh, cánh xa, mỏ, mắt.
DOVE = ('f8f4f0', 'd4d8e4', 'ffffff', 'b8c4d8', 'a4b0c8', 'f0a030', INK)
RAVEN = ('4a4862', '343248', '5c5a7a', '2e2c42', '343248', '8a8698', 'fff0c8')
FEATHERS = (DOVE, ('e8604a', 'f0b088', 'f0705a', 'a83440', '9a2c3c', 'f0c050', INK),
            ('4a8cd0', 'c8dcf0', '5a9cdc', '2a5a9c', '28508c', 'f0a030', INK),
            ('f4bc40', 'fce498', 'fccc58', 'b87828', 'a86a28', 'd8702c', INK))
# Bốn thế cánh: (cánh gần, cánh xa), chóp cánh vuốt ra sau đuôi.
WINGS = (
    (((9, 13), (14, 13), (12, 8), (7, 3), (5, 2), (6, 7)), ((12, 11), (15, 11), (16, 7), (14, 3), (12, 2), (12, 7))),
    (((9, 13), (14, 13), (11, 9), (5, 6), (2, 6), (5, 10)), ((12, 11), (15, 11), (15, 8), (12, 5), (10, 5), (11, 8))),
    (((9, 13), (14, 13), (12, 16), (7, 18), (4, 18), (7, 15)), ((12, 11), (15, 11), (14, 9), (11, 8), (10, 9))),
    (((9, 13), (14, 13), (13, 17), (9, 21), (6, 22), (7, 17)), ((13, 14), (16, 14), (17, 17), (15, 20), (14, 18))),
)
BEATS = (0, 1, 2, 3, 3, 2, 1, 0)


def small_bird(t, colours, k=1.):
    """Chim bay nhìn ngang, khung 24×24 (nhân [k]): thân thon, đuôi xoè, hai cánh tách rời."""
    back, belly, wing, edge, far, beak, eye = colours
    size = math.ceil(24 * k); near, away = WINGS[BEATS[t % N]]
    a = np.zeros((size, size, 4), np.uint8)

    def layer(draw):
        s = Stamp(size, size); draw(s); s.outline()
        a[s.a[..., 3] > 0] = s.a[s.a[..., 3] > 0]

    def at(points):
        return [(round(x * k), round(y * k)) for x, y in points]

    def body(s):
        s.poly(at(((1, 11), (8, 12), (8, 14), (1, 14), (3, 13))), edge)
        s.poly(at(((6, 12), (10, 10), (16, 10), (18, 12), (16, 15), (11, 15), (7, 14))), back)
        s.oval(17.5 * k, 10.8 * k, 2.6 * k, 2.4 * k, back)
        s.line(at(((8, 14), (11, 15), (15, 15))), belly)
        s.dot(round(20.6 * k), round(11 * k), beak)
        if k == 1:
            s.dot(21, 11, beak)

    def front(s):
        s.poly(at(near), wing)
        s.line(at((near[4], near[5], near[0])), edge)  # mép sau cánh sẫm hơn

    layer(lambda s: s.poly(at(away), far))
    layer(body)
    a[round(10 * k), round(18 * k)] = (*hx(eye)[0], 255)
    layer(front)
    return a


def birds(c, t, flock, tint=None):
    """Đàn chim trên tranh lớn: (x, y, loài, lệch nhịp, quay trái, to)."""
    for x, y, kind, shift, flip, big in flock:
        s = Stamp(1, 1); s.a = small_bird(t + shift, FEATHERS[kind], 1. if big else .7); s.h, s.w = s.a.shape[:2]
        s.on(c, x + 1.5 * math.sin(phase(t) + shift), y + (0, 1, 0, -1)[BEATS[(t + shift) % N]], flip, tint)


def fish(colour, fin, wag, size=1.0):
    s = Stamp(int(26 * size), int(18 * size)); k = size
    s.poly([(7 * k, 9 * k), (1 * k, (4 + wag) * k), (2 * k, (9 + wag) * k), (1 * k, (14 + wag) * k)], fin, .6)
    s.poly([(10 * k, 6 * k), (15 * k, 2 * k), (18 * k, 6 * k)], fin, .7)
    s.oval(14 * k, 9 * k, 8 * k, 4.6 * k, colour)
    if size >= 1:
        s.line([(12, 5), (12, 13)], fin.split()[-1], 2)
    s.outline(); s.dot(18 * k, 8 * k, INK)
    return s


def whale(t):
    """Cá voi lưng gù nhìn ngang, đầu bên phải. Thân là vùng giữa hai đường cong lưng và bụng."""
    s = Stamp(124, 66); g = '1c3060 27467e 38669e 5488bc 7eb0d4'
    w = 2.2 * math.sin(phase(t))
    xs = np.arange(-12, 136)

    def curve(points):
        y = np.interp(xs, *zip(*points))
        for _ in range(3):
            y = np.convolve(np.pad(y, 4, 'edge'), np.ones(9) / 9, 'valid')
        return y[12:12 + s.w][None, :]

    k = np.clip((40 - s.x) / 30, 0, 1) ** 1.5 * w  # chỉ phần đuôi đưa lên xuống
    top = curve([(8, 22), (22, 25), (40, 21), (58, 14), (76, 11), (94, 14), (108, 21), (120, 30)]) + k
    low = curve([(8, 26), (22, 31), (40, 38), (58, 45), (76, 48), (94, 46), (108, 40), (120, 32)]) + k
    u = (s.y - top) / np.maximum(low - top, 1)
    body = (s.x >= 14) & (s.x <= 117) & (u >= 0) & (u <= 1)
    body &= (s.x < 104) | (((s.x - 104) / 14) ** 2 + ((s.y - 30) / 13) ** 2 <= 1)  # mõm tròn
    # vây đuôi: hai thuỳ cong, khuyết ở giữa
    s.poly([(20, 25 + w), (13, 21 + w), (9, 13 + w), (3, 7 + w), (1, 8 + w), (2, 16 + w), (7, 23 + w), (13, 28 + w), (20, 30 + w)], g, .6)
    s.poly([(18, 26 + w), (11, 26 + w), (4, 30 + w), (0, 36 + w), (2, 38 + w), (10, 36 + w), (17, 32 + w), (21, 30 + w)], g, .3)
    s.poly([(38, 24), (36, 17), (39, 16), (48, 21)], g, .55)  # vây lưng nhỏ
    s.fill(body, g, .95 - u * .85)
    # hàm dưới và bụng trắng, có các rãnh dọc chạy theo thân
    jaw = np.interp(s.x, [44, 60, 76, 86, 96, 108, 118], [47, 41, 37, 36, 34, 32, 30])
    pale = body & (s.y > jaw) & (s.x > 46)
    s.fill(pale, '8cacc8 b8d0de dce8ec f6faf6', 1.05 - (s.y - jaw) / 17)
    for q in (.3, .52, .74):
        line = jaw + (low - jaw) * q
        s.a[pale & (np.abs(s.y - line) < .5) & (s.x > 56) & (s.x < 112 - q * 8)] = (*hx('8cacc8')[0], 255)
    s.a[body & (np.abs(s.y - jaw) < .6) & (s.x > 84)] = (*hx('1c3060')[0], 255)  # miệng
    s.line([(84, 36), (81, 34)], '1c3060')
    # vây ngực dài, cong về phía sau
    f = 1.5 * math.sin(phase(t) + 1)
    s.poly([(80, 41), (73, 40), (64, 46), (56, 54 + f), (50, 62 + f), (54, 63 + f), (64, 58 + f), (74, 51)], g, .75 - (s.y - 40) / 40)
    s.outline('14224a')
    s.line([(73, 40), (64, 46), (57, 53 + f)], '14224a')
    for x, y in ((79, 30), (80, 30), (81, 30), (79, 31), (80, 31), (81, 31), (80, 32)):  # mắt nhỏ, có đốm sáng
        s.dot(x, y, '0c1430')
    s.dot(80, 30, 'fffaf0'); s.line([(78, 28), (82, 28)], '7eb0d4')
    r = np.random.RandomState(9)
    for _ in range(9):  # đốm sáng trên lưng
        x = r.randint(48, 98); s.dot(x, top[0, x] + r.randint(4, 9), 'a4cce4')
    return s


def turtle(t):
    s = Stamp(34, 24); f = 2 * math.sin(phase(t)); g = '4a8a5c 74b070 a4d088'
    s.poly([(20, 13), (27, 19 + f), (22, 21 + f), (15, 15)], g, .4); s.poly([(9, 13), (4, 18 - f), (3, 14 - f)], g, .4)
    s.oval(28, 9, 4, 3, g); s.oval(15, 10, 10, 6.5, '5a4428 86683a b08e50 d0b46c')
    s.line([(11, 5), (10, 14)], '5a4428'); s.line([(17, 4), (18, 15)], '5a4428')
    s.outline(); s.dot(29, 8, INK)
    return s


def couple(c, th, t, x, y, tint=None, alone=False):
    """Hai người đầu tiên đứng nắm tay, quay lưng lại; hoa cỏ cao ngang hông. [alone]: chỉ có người nam."""
    s = Stamp(60, 62)
    skin, skin2 = '9c5a38 c47e50 e6a470 f4bc8a', 'a8643e d08c5c eeb07c fccc9c'
    n, m = nod(t, 0), nod(t, 2)
    # người nam: tay trái giơ lên chỉ ra biển
    s.poly([(14, 25), (10, 25), (2, 15), (4, 13), (13, 20)], skin, .75); s.oval(3, 13, 2, 2, skin)
    s.poly([(12, 20), (26, 20), (28, 24), (25, 38), (25, 61), (14, 61), (14, 38), (11, 25)], skin, .8 - (s.x - 11) / 34)
    s.line([(19, 24), (19, 38)], 'c47e50')
    s.poly([(17, 15 + n), (22, 15 + n), (22, 21), (17, 21)], skin, .4)
    s.oval(19.5, 11 + n, 5.6, 6.4, '3a2420 5a3a2c 7a5238')
    if alone:
        s.line([(26, 23), (30, 31), (29, 39)], 'd89460', 3)
    else:
        # người nữ: tóc dài phủ kín lưng
        s.poly([(35, 24), (47, 24), (48, 28), (46, 38), (48, 46), (48, 61), (34, 61), (34, 46), (36, 38), (34, 28)], skin2, .8 - (s.x - 34) / 34)
        s.poly([(46, 24), (49, 27), (51, 42), (49, 44), (46, 32)], skin2, .5)
        s.oval(41, 15 + m, 5.6, 6.2, '5a2c1c 86482a b06a3c')
        s.poly([(35.5, 15 + m), (46.5, 15 + m), (48, 30), (47, 44), (41, 47), (35, 44), (34, 30)], '5a2c1c 86482a b06a3c', .55 + np.sin(s.x * 1.5) * .35)
        # hai tay nắm nhau
        s.line([(26, 23), (30, 38)], 'd89460', 3); s.line([(35, 27), (31, 38)], 'eeb07c', 3)
    s.outline(); s.a[52:] = 0  # phần dưới khuất hẳn sau hoa cỏ
    s.on(c, x, y + 4, tint=tint, amount=.25)
    c.paint(((X - x) / 31) ** 2 + ((Y - y + 6) / 9) ** 2 + (noise(64, 3, 3) - .5) * .7 <= 1, th['leaf'], .45 - (Y - y + 6) / 30 + (noise(65, 3, 2) - .5) * .5)
    leaf = th['leaf'].split(); r = np.random.RandomState(33)
    for k in range(120):  # hoa cỏ mọc che từ hông trở xuống, hàng sau trước, hàng trước sau
        u = r.uniform(-1, 1); base = y - 8 + (k / 10 + r.uniform(-1.5, 1.5)) * (1 - .6 * u * u)
        gx, hgt = x + u * 29, (20 - 9 * u * u) * r.uniform(.5, 1.05)
        lean = r.uniform(-5, 5) + .8 * math.sin(phase(t) + gx * .15)
        c.line([(gx, base), (gx + lean * .4, base - hgt * .6), (gx + lean, base - hgt)], leaf[1 + k % 4], 2 if k % 3 else 1)
        if k % 5 == 0:
            a = ('fff6f0', 'f79ab0', 'fbd65a', 'd0a0ec')[k // 5 % 4]
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                c.px(gx + lean + ox, base - hgt + oy, a)
            c.px(gx + lean, base - hgt, 'f0a030')


# ---------- Từng trang ----------
def deep(t):
    """Trang 1: vực nước tối, làn gió sáng lướt trên mặt nước."""
    c = C(); ph = phase(t)
    dark = dict(sky='05060f 080a18 0c1024 121833', sea='05070f 080d1c 0d1730 162647 27406a', foam='4a6c98')
    c.paint(ALL, dark['sky'], .1 + Y / 190 + (fbm(3, 60, 18) - .5) * 1.1)
    top = 104
    sea(c, dark, t, top, sparkle=False)
    for i in range(9):  # sóng lớn
        y0 = top + 4 + i * i * 1.9
        crest = y0 + (1 + i * .8) * np.sin(X / (9 + i * 3.4) + i * 2.1 + ph) + i * .5 * np.sin(X / 7 - ph + i)
        c.paint(np.abs(Y - crest) < .6 + i * .16, '162647 27406a 4a6c98', .5 + np.sin(X * .05 + i * 1.7) * .5)
        c.paint((Y > crest) & (Y < crest + 3 + i), '05070f 0d1730 162647', .8 - (Y - crest) / (4 + i))
    for i, (y0, amp, wide) in enumerate(((84, 7, 3.2), (94, 5, 2.2), (72, 8, 1.6), (103, 3, 1.4))):
        line = y0 + amp * np.sin(X * .035 + i * .9) + 2 * np.sin(X * .08 - ph + i)
        fade = np.clip(np.sin((X / W) * math.pi) * 1.2, 0, 1) * (.7 + .3 * np.sin(X * .06 - ph + i * 2))
        d = np.abs(Y - line) / (wide * (1 + fade * 1.8))
        c.a[(d < 2.2) & (BAY < fade * (1.1 - d / 2.2) * .8)] = hx('3c5a94')[0]
        c.a[(d < 1) & (BAY < fade * (1.3 - d))] = hx('a8c8f0')[0]
        c.a[(d < .4) & (BAY < fade * 1.1)] = hx('f4f8ff')[0]
    return c.a


def first_light(t):
    """Trang 2: ánh sáng bừng lên giữa bóng tối."""
    c = C(); ph = phase(t); cx, cy = 90, 92
    d = np.hypot(X - cx, (Y - cy) * .95); ang = np.arctan2(Y - cy, X - cx)
    beam = np.sin(ang * 12 + .6 * math.sin(ph)) * .10 + np.sin(ang * 7 + 1) * .07
    ramp = '0a0c20 1a1e48 3c3a78 7a5a94 c8868c f4b878 fcdc94 fff4c8 fffef4'
    c.paint(ALL, ramp, 1.12 - d / (152 + 5 * math.sin(ph)) + beam * np.clip(d / 50, 0, 1), .9)
    m = Y >= HY
    k = (Y - HY) / (H - HY)
    streak = np.exp(-((X - cx) / (16 + 62 * k)) ** 2)
    wave = np.sin(X / (3 + 14 * k) + np.sin(Y) * 2 + ph) * np.sin(np.maximum(Y - HY, 0) ** .7 * 3 - ph)
    c.paint(m, '0a1028 162450 34407c 7a6a98 d89c8c fcd89c fffbe0', .12 + streak * .82 - k * .2 + wave * .16, .8)
    r = np.random.RandomState(8)
    for i in range(46):
        a, q = r.uniform(0, 6.28), (r.rand() + t / N) % 1
        x, y = cx + math.cos(a) * (14 + q * 100), cy + math.sin(a) * (14 + q * 90)
        if y < HY:
            c.px(x, y, 'fffef4' if q < .6 else 'fcdc94')
    return c.a


def day_and_night(t):
    """Trang 3: một bên sáng, một bên tối."""
    d, n = C(), C()
    light = dict(THEMES['day'], sky='8cc4e4 b0d8ea d4e8e4 f6ecc4 fff6d4')
    sky(d, light); clouds(d, light, t); glow(d, 10, HY, 120, 'f4eccc fbf0cc', 1.5); sea(d, light, t)
    dark = dict(THEMES['night'], sky='070a20 0b1030 121a46 1c2860')
    sky(n, dark); clouds(n, dark, t, 47, 80, .52); sea(n, dark, t)
    edge = 92 + 9 * np.sin(Y * .035 + .6) + 4 * np.sin(Y * .11 + phase(t))
    v = (X - edge) / 46 + .5
    a = np.where((v > BAY)[..., None], n.a, d.a)
    mid = (np.abs(v - .5) < .34) & (BAY < .42 - np.abs(v - .5))
    a[mid & (Y < HY)] = hx('c890a8')[0]
    a[mid & (Y >= HY)] = hx('7a78a8')[0]
    return a


def water_above(t):
    """Trang 4: bầu trời ở giữa, nước ở dưới và nước ở trên."""
    c = C(); th = THEMES['day']; ph = phase(t)
    sky(c, th)
    c.paint(Y < HY, '3f8cc4 5fa8d6 88c4e4 b4dcee e4f2ee', (Y - 40) / 78)
    for i, (y0, amp, ramp) in enumerate(((66, 11, '9cc8e0 c4e0ec eef8f8'), (50, 11, '6aa6d0 98c8e2 d0e8f0'), (32, 10, '4684b8 6eaad2 a4d0e6'))):
        r = np.random.RandomState(20 + i); low = np.full((H, W), 0.)
        for x in range(-8, 196, 15):
            rad = r.uniform(11, 17); cx, cy = x + r.uniform(-4, 4) + 1.5 * math.sin(ph + i * 2), y0 - rad + r.uniform(-amp, amp) * .6
            m = ((X - cx) / (rad * 1.25)) ** 2 + ((Y - cy) / rad) ** 2 <= 1
            c.paint(m, ramp, .5 + (Y - cy) / rad * .42 - (X - cx) / rad * .15, .7)
            low = np.where(m, 1, low)
        c.paint((Y < y0 - 14), ramp, .3 + np.sin(X * .09 + Y * .3 + i) * .2)
    wave = np.sin(X * .13 + np.sin(Y * .4) + ph) * np.sin(Y * .8 - ph)
    c.paint(Y < 17, '22699a 3a8ab4 62b0cc', .45 + wave * .5)
    c.paint(np.abs(Y - 17 - 2 * np.sin(X * .12 + ph) - np.sin(X * .31)) < 1.3, '9ad4de f4fbfa', .7)
    sea(c, th, t)
    return c.a


def gathering(t):
    """Trang 5: nước dồn về một phía, đất ló lên."""
    c = C(); th = THEMES['day']; sky(c, th); clouds(c, th, t); sea(c, th, t)
    land(c, th, t, False, 24)
    ph = phase(t)
    for i in range(10):  # dòng nước chảy khỏi đất
        y = np.linspace(134 + i * 9, 150 + i * 11, 30); u = np.linspace(0, 1, 30)
        x = coast(y - 24) + 22 - u * 46 + 3 * np.sin(u * 8 - ph + i)
        for q in range(30):
            if (q + t * 2 + i * 3) % 16 < 9:
                c.px(x[q], y[q], 'f4fbfa'); c.px(x[q] + 1, y[q], '9ad4de')
    rays(c, t)
    return c.a


def scene(name):
    return C(), THEMES[name]


def bare_land(t):
    c, th = scene('day'); sky(c, th); clouds(c, th, t); sea(c, th, t); land(c, th, t, False); rocks(c, th, ROCKS)
    return c.a


def plants(t):
    c, th = scene('day'); sky(c, th); clouds(c, th, t); sea(c, th, t); garden(c, th, land(c, th, t, True), t)
    return c.a


def sun(t):
    c, th = scene('day'); sky(c, th); clouds(c, th, t, low=50)
    ph = phase(t); cx, cy = 66, 52
    glow(c, cx, cy, 44 + 2 * math.sin(ph), 'c4e2e8 e8ecc8 fbe8a0')
    for i in range(12):
        a = i * math.pi / 6; q = 27 + (4 if i % 2 else 0) + 2 * math.sin(ph + i * math.pi)
        for z in np.linspace(21, q, 14):
            for o in (0, 1):
                c.px(cx + math.cos(a) * z + o, cy + math.sin(a) * z, 'fff0a0')
    c.paint(np.hypot(X - cx, Y - cy) < 17, 'f8a83c fcc850 ffe680 fffbd8', 1.05 - np.hypot(X - cx + 4, Y - cy + 4) / 24)
    sea(c, th, t)
    r = np.random.RandomState(2)
    for i in range(60):  # vệt nắng trên biển
        y = HY + 1 + r.rand() ** 1.4 * 44; x = cx + r.normal() * (5 + (y - HY) * .32)
        if (i + t) % 8 < 5:
            for q in range(3 + int((y - HY) / 9)):
                c.px(x + q, y, 'fff4b8')
    garden(c, th, land(c, th, t, True), t)
    return c.a


def moon_and_stars(t):
    c, th = scene('night'); sky(c, th)
    v = fbm(66, 40, 16) - np.abs((Y - 20) - (X - 20) * .42) / 60  # dải sao mờ vắt ngang trời
    c.paint((Y < 105) & (v > .34) & (BAY < (v - .2) * 1.6), '2c4282 4a5a9c 7a7cb8', (v - .3) * 3)
    r = np.random.RandomState(21)
    for i in range(150):
        x, y = r.randint(0, W), int(r.rand() ** 1.2 * 108)
        lit = (i + t) % 8 or i % 3
        if lit:
            c.px(x, y, ('fff6dc', '8ea6d8', 'c8d8f8')[i % 3])
        if i % 15 == 0:
            for o in ((-1, 0), (1, 0), (0, -1), (0, 1)) + (((2, 0), (-2, 0), (0, 2), (0, -2)) if lit and (t + i) % 8 < 4 else ()):
                c.px(x + o[0], y + o[1], 'c8d8f8')
            c.px(x, y, 'ffffff')
    cx, cy = 66, 48
    glow(c, cx, cy, 36, '2c4282 4a64a2 8494c4')
    d = np.hypot(X - cx, Y - cy)
    c.paint(d < 16, 'b8c0d8 dcdcdc f4f0dc fffdf0', .95 - (X - cx) / 44 - (Y - cy) / 50)
    for x, y, q in ((-5, -4, 3.4), (5, 3, 4), (-3, 7, 2.4), (6, -7, 2)):
        c.paint(np.hypot(X - cx - x, Y - cy - y) < q, 'c4c8d8 dcdcdc', .4)
    sea(c, th, t)
    r = np.random.RandomState(2)
    for i in range(56):
        y = HY + 1 + r.rand() ** 1.4 * 44; x = cx + r.normal() * (4 + (y - HY) * .26)
        if (i + t) % 8 < 5:
            for q in range(3 + int((y - HY) / 10)):
                c.px(x + q, y, 'dce8f8')
    garden(c, th, land(c, th, t, True), t)
    return c.a


FISH = (('e87838 fca050', 'c85028 fff0e0'), ('e8b830 fce070', 'c88a20 4a5a9c'), ('d8587c f48ca4', 'a83860 fcd4dc'), ('5ac0a8 98e4cc', '2c8a80 e4fcf0'))


def sea_and_birds(t, divine=False):
    """Trang 10-11: cắt ngang mặt nước để thấy cả trời lẫn lòng biển."""
    c, th = scene('day'); ph = phase(t); top = 96
    sky(c, th, top + 5); clouds(c, th, t, low=44)
    x = np.arange(W); peak = np.interp(x, [0, 100, 122, 146, 164, 180], [130, 100, 78, 60, 70, 62]) + ridge(7, 6, 10, 16)
    c.paint((Y >= peak) & (Y < top + 5), th['hills'], np.clip(.5 - slope(peak) * .3, .05, .95)[None, :] * .8 + (fbm(12, 8, 14) - .5) * .5 + .1)
    surf = top + 2.4 * np.sin(X * .07 + ph) + 1.2 * np.sin(X * .19 - ph)
    v = (Y - surf) / (H - top)
    beams = np.sin((X + Y * .55) * .09 + .3 * math.sin(ph)) * np.sin((X + Y * .55) * .037 + 1)
    c.paint(Y >= surf, '123a68 184e80 22699a 3488b0 58acc8 94d4dc', .92 - v * .95 + beams * .16 * (1 - v), .8)
    c.paint(np.abs(Y - surf) < 1.6, '9ad4de f4fbfa', .8)
    bed = 222 + 5 * np.sin(X * .05 + 1) + 2 * np.sin(X * .17)
    c.paint(Y >= bed, '5a7a80 86a090 b4bc98 d4d0a4', .8 - (Y - bed) / 30 + (noise(9, 4, 3) - .5) * .5)
    r = np.random.RandomState(6)
    for i, (px, hgt) in enumerate(((8, 44), (14, 32), (20, 24), (168, 48), (174, 34), (160, 26), (112, 20))):  # rong biển
        q = [(px + 2.6 * math.sin(u * 5 + ph + i) * u, 230 - u * hgt) for u in np.linspace(0, 1, 14)]
        c.line(q, '1f6a58', 4); c.line(q, ('4cb070', '78c468')[i % 2], 2)
    for px, py, k, col in ((36, 228, 9, 'c84c5c f07a78 fcb0a0'), (142, 230, 10, 'd87038 f49a50 fcc880'), (126, 232, 6, 'a05cb0 c888d0 e8bce8')):
        for a in np.linspace(-1.1, 1.1, 5):  # san hô
            tip = (px + math.sin(a) * k * 1.2, py - math.cos(a) * k * 1.7)
            c.line([(px, py), tip], col.split()[0], 4); c.line([(px, py), tip], col.split()[1], 2)
            c.px(*tip, col.split()[2])
    whale(t).on(c, 82 + 2 * math.sin(ph), 186 + round(2 * math.sin(ph)), False)
    shoal = [(34, 208, 0, 0, 1), (150, 134, 1, 0, 1), (128, 208, 2, 1, 1), (60, 212, 3, 0, 1), (30, 124, 3, 1, 1), (92, 200, 1, 0, .6)]
    shoal += [(138 + dx, 176 + dy, 0, 1, .6) for dx, dy in ((0, 0), (12, 5), (14, -5), (25, 1), (27, 10))]
    if divine:
        shoal += [(18, 192, 1, 0, 1), (160, 154, 2, 1, 1), (100, 220, 0, 0, 1)]
        shoal += [(52 + dx, 116 + dy, 1, 0, .6) for dx, dy in ((0, 0), (12, 5), (14, -4), (25, 1), (38, 4), (36, -4))]
    for i, (fx, fy, k, flip, size) in enumerate(shoal):
        wag = 1.6 * math.sin(phase((t * 2 + i) % N))
        fish(*FISH[k], wag, size).on(c, fx + 2 * math.sin(ph + i), fy, bool(flip))
    turtle(t).on(c, 154, 222, True)
    for i in range(16):  # bọt khí
        u = (r.rand() + t / N) % 1; bx = r.choice([26, 104, 158]) + r.uniform(-4, 4); by = 214 - u * 108
        c.px(bx + math.sin(u * 9) * 2, by, 'd8f4f8')
    flock = [(52, 52, 0, 0, False, True), (104, 40, 2, 3, True, True), (82, 74, 1, 5, False, True), (146, 58, 3, 2, True, True),
             (114, 80, 0, 1, False, False), (136, 90, 0, 4, False, False), (24, 84, 0, 2, False, False)]
    if divine:
        flock += [(28, 66, 3, 4, False, True), (72, 28, 0, 6, False, True), (152, 26, 1, 1, True, True), (108, 66, 2, 7, False, False), (60, 88, 1, 3, False, False)]
    birds(c, t, flock)
    if divine:
        rays(c, t, 90, reach=230)
    return c.a


def nod(t, i):
    return 1 if (t + i * 3) % N < 4 else 0


def herd(c, t):
    deer(nod(t, 1)).on(c, 47, 194)
    lion(nod(t, 2)).on(c, 118, 212, True)
    cow(nod(t, 3)).on(c, 34, 222)
    ewe(nod(t, 4)).on(c, 74, 224)
    rabbit(nod(t, 5)).on(c, 90, 234)
    tortoise(nod(t, 6)).on(c, 130, 234, True)
    lizard(nod(t, 7)).on(c, 158, 222, True)


FLOCK = [(84, 60, 0, 0, False, True), (112, 44, 2, 3, True, True), (34, 84, 0, 2, False, False), (54, 73, 0, 5, False, False), (74, 86, 0, 7, False, False)]


def animals(t):
    c, th = scene('day'); sky(c, th); clouds(c, th, t); sea(c, th, t)
    garden(c, th, land(c, th, t, True), t, lambda: elephant(nod(t, 0)).on(c, 98, 180, True))
    birds(c, t, FLOCK); herd(c, t)
    return c.a


def far_elephant(c, t, tint=None):
    elephant(nod(t, 0)).on(c, 108, 168, True, tint=tint, amount=.22)


def around(c, t, tint=None):
    """Vài con vật đứng quanh khoảng trống ở giữa, nơi con người sẽ đứng."""
    k = dict(tint=tint, amount=.22)
    deer(nod(t, 1)).on(c, 26, 200, **k)
    ewe(nod(t, 4)).on(c, 30, 226, **k)
    lion(nod(t, 2)).on(c, 144, 222, True, **k)
    rabbit(nod(t, 5)).on(c, 104, 237, True, **k)


def before_people(t):
    c, th = scene('day'); sky(c, th); clouds(c, th, t); sea(c, th, t)
    garden(c, th, land(c, th, t, True), t, lambda: far_elephant(c, t))
    birds(c, t, FLOCK); around(c, t); rays(c, t, 90, reach=235)
    return c.a


def people(t, divine=False):
    c, th = scene('day'); sky(c, th); clouds(c, th, t); sea(c, th, t)
    garden(c, th, land(c, th, t, True), t, lambda: far_elephant(c, t))
    birds(c, t, FLOCK); around(c, t); couple(c, th, t, 90, 214)
    if divine:
        rays(c, t, 90, reach=235)
    return c.a


def evening(t):
    """Trang 16: chiều ngày thứ sáu, mọi loài cùng có mặt."""
    c, th = scene('dusk'); sky(c, th); clouds(c, th, t, low=70)
    cx, cy = 52, 108
    glow(c, cx, cy, 52, 'f8bc78 fcd48c ffeab0')
    c.paint(np.hypot(X - cx, Y - cy) < 14, 'f88c48 fcb458 ffe08c', .9 - (Y - cy) / 30)
    sea(c, th, t)
    r = np.random.RandomState(2)
    for i in range(60):
        y = HY + 1 + r.rand() ** 1.4 * 44; x = cx + r.normal() * (5 + (y - HY) * .3)
        if (i + t) % 8 < 5:
            for q in range(3 + int((y - HY) / 9)):
                c.px(x + q, y, 'ffe8a8')
    garden(c, th, land(c, th, t, True), t, lambda: far_elephant(c, t, 'c86a70'))
    birds(c, t, FLOCK, 'e8957e'); around(c, t, 'c86a70'); couple(c, th, t, 90, 214, 'e88a60')
    return c.a


def seventh_day(t):
    """Trang 17: sáng ngày thứ bảy, yên tĩnh, tràn ánh sáng."""
    c, th = scene('dawn'); sky(c, th); clouds(c, th, t, 77, 70, .5)
    ph = phase(t); cx, cy = 62, 84
    glow(c, cx, cy, 80 + 2 * math.sin(ph), 'fae8c0 fff2cc fffae4 fffef8', .9)
    sea(c, th, t); garden(c, th, land(c, th, t, True), t)
    birds(c, t, [(104, 46, 0, 0, True, True), (130, 64, 0, 4, True, True)])
    couple(c, th, t, 90, 214)
    k = dict(tint='fff0c0', amount=.15)
    deer(nod(t, 1)).on(c, 26, 198, **k)
    ewe(nod(t, 4)).on(c, 138, 222, True, **k); ewe(nod(t, 2)).on(c, 24, 226, **k); rabbit(nod(t, 5)).on(c, 100, 236, True, **k)
    rays(c, t, 62, -60, 200, 'fffbe0', .5)
    return c.a


def cover():
    """Bìa 48×48: mặt trời, mặt trăng, đất, biển và cây."""
    y, x = np.mgrid[0:48, 0:48].astype(float)
    b = np.tile(B, (12, 12))
    a = np.zeros((48, 48, 3), np.uint8)

    def fill(m, ramp, v):
        q = np.array(hx(ramp)); i = np.clip(np.floor(np.clip(v, 0, 1) * (len(q) - 1) + b * .99), 0, len(q) - 1).astype(int)
        a[m] = q[i][m]

    day = x + y * .3 < 31
    fill(day, '6fb0d8 92c6e2 b8dcea dcecec', y / 32); fill(~day, '121a4a 1c2a64 2c4282 4a64a2', y / 32)
    for i, k in enumerate(('dcecc8', 'ffe680')):
        a[(np.hypot(x - 13, y - 12) < 10 - i * 3)] = hx(k)[0]
    fill(np.hypot(x - 13, y - 12) < 6, 'f8a83c fcc850 fff0a0', 1 - np.hypot(x - 11, y - 10) / 9)
    m = np.hypot(x - 39, y - 9) < 5.6
    a[m & ~(np.hypot(x - 41.6, y - 7.4) < 4.8)] = hx('fff8dc')[0]
    for sx, sy in ((30, 5), (45, 21), (29, 14), (45, 27), (26, 4)):
        a[sy, sx] = hx('fff6dc')[0]
    fill(y >= 29, '17507e 22699a 3a8ab4 62b0cc', .9 - (y - 29) / 22 + np.sin(x * .9 + y * 1.7) * .12)
    hill = 47 - 17 * np.exp(-((x - 31) / 15) ** 2)
    fill(y >= hill, '2f6b3a 468a40 68a848 a8d060', .95 - (y - hill) / 16)
    a[(np.abs(y - hill) < .8) & (y > 29)] = hx('c2dc74')[0]
    s = Stamp(48, 48)
    s.poly([(29, 39), (30, 30), (33, 30), (34, 39)], '6e4634 966648', .8)
    for px, py, q in ((26, 28, 4.5), (37, 28, 4.5), (31, 24, 6), (31, 29, 5.5)):
        s.oval(px, py, q, q * .85, '1f5236 2f7040 4c9246 78b450 aed468')
    s.outline()
    for px, py in ((26, 27), (33, 23), (36, 28), (30, 30)):
        s.a[py:py + 2, px:px + 2] = (*hx('e0483c')[0], 255)
    return np.where(s.a[..., 3:] > 0, s.a[..., :3], a)


PAGES = {
    'creation_deep': deep,
    'creation_light': first_light,
    'creation_day_night': day_and_night,
    'creation_sky': water_above,
    'creation_gathering': gathering,
    'creation_land': bare_land,
    'creation_plants': plants,
    'creation_sun': sun,
    'creation_moon': moon_and_stars,
    'creation_sea_life': sea_and_birds,
    'creation_sea_blessing': lambda t: sea_and_birds(t, True),
    'creation_animals': animals,
    'creation_before_people': before_people,
    'creation_people': people,
    'creation_people_blessing': lambda t: people(t, True),
    'creation_evening': evening,
    'creation_seventh_day': seventh_day,
}

if __name__ == '__main__':
    for name, draw in PAGES.items():
        save(f'panoramas/{name}', [draw(t) for t in range(N)])
    save('covers/creation', [cover()])
