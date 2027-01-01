"""Tranh cho truyện "Con tàu Nô-ê".

Chạy từ thư mục gốc của dự án: python3 tool/art/noah.py
Cần numpy và pillow. Muông thú ở gần trong toàn cảnh lấy từ creation.py, dáng người lấy từ red_sea.py.

Cả con tàu trong truyện, ở cảnh lớn lẫn cảnh nhỏ, đều do một hàm [ark] vẽ, để trang nào cũng là cùng một con tàu.
Từ lúc Nô-ê dỡ mái (St 8,13) trở đi, tàu luôn được vẽ không mái.
"""
from creation import *  # noqa: F403  đặt khung vẽ 180×240
from burning_bush import divine_light
from adam_eve import canopy_row, lawn, sprouts, tuft
from red_sea import SHAVEN, VEIL, kneeling, over, palette, people, put, shadow, stroke

# ---------- Con tàu ----------
WOOD = '5a3426 7c4a30 9c6540 bc8450 d8a868 ecc88c'
PITCH = '2c1c24 42282a 5a3830 74503c'
ROOF = '5e2c2a 803c30 a05238 bc6c44 d48c58'


def ark(a, cx, keel, half, t=None, tilt=0., door='shut', roof=True, built=1., tint=None, amount=.3):
    """Vẽ con tàu lên ảnh RGB hoặc RGBA, trả về vùng nó chiếm.

    (cx, keel) là giữa đáy tàu, [half] là nửa chiều dài. [door]: 'shut', 'open' hoặc None.
    [built] < 1: mới đóng ván tới chừng đó, phía trên còn là khung sườn.
    """
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = xx - cx, yy - keel
    px = dx * math.cos(tilt) + dy * math.sin(tilt)
    py = -dx * math.sin(tilt) + dy * math.cos(tilt)
    s = half / 70
    tall = 38 * s
    u, v = px / half, -py / tall  # v: 0 ở đáy, 1 ở boong
    bay = np.tile(B, (h // 4 + 1, w // 4 + 1))[:h, :w]
    whole = np.zeros((h, w), bool)

    def fill(m, ramp, val, d=.5):
        q = np.array(hx(ramp))
        i = np.clip(np.floor(np.clip(val, 0, 1) * (len(q) - 1) + (bay - .5) * d + .5), 0, len(q) - 1).astype(int)
        a[m, :3] = q[i][m]
        if a.shape[2] == 4:
            a[m, 3] = 255
        whole[m] = True

    def flat(m, colour):
        fill(m, colour, np.zeros((h, w)))

    # nhà trên boong, rồi mái
    top = 1 + .34 * np.abs(u) ** 4
    cab, wall = .66, 1 + .42
    m = (np.abs(u) < cab) & (v > .9) & (v < wall)
    if built >= 1:
        fill(m, WOOD, .62 - u * .15 - (np.abs(((u + 2) * half) % (6 * s) - 0) < max(1, s)) * .3)
        for k in np.linspace(-.5, .5, 5):
            flat((np.abs(px - k * half) < 2.2 * s + .3) & (np.abs(v - 1.24) < .075), '3a2030')
        if roof:
            r = (v - wall + .03) / .42
            m = (r >= 0) & (r <= 1) & (np.abs(u) < .78 - r * .16)
            fill(m, ROOF, .25 + r * .6 - u * .12 + (((v * tall) % max(3, 3.4 * s)) < 1) * -.25)
            flat((np.abs(r - 1) < .06 + .02 / s) & (np.abs(u) < .63), 'e8b878')
        else:
            flat((np.abs(u) < cab - .03) & (np.abs(v - wall + .05) < .08), '3a2030')
            flat((np.abs(u) < cab + .01) & (np.abs(v - wall) < .035), 'ecc88c')
    # thân tàu
    wide = .74 + .26 * np.sqrt(np.clip(v, 0, 1)) + .03 * np.clip(v - 1, 0, 1)
    hull = (v >= 0) & (v <= top) & (np.abs(u) <= wide)
    rows = v / top * 9
    seam = (rows % 1) < max(1 / (tall / 9), .2)
    butt = (np.abs((px + 400 + np.floor(rows) * 17 * s) % (31 * s)) < .8) & (s > .5)
    shade = .34 + .36 * np.clip(v, 0, 1) - u * .12 - seam * .3 - butt * .22 + .1 * np.sin(np.floor(rows) * 2.4 + px * .05 / s)
    planked = hull & (v <= built * top)
    if built < 1:
        ribs = hull & (v > built * top) & ((np.abs((px + 400) % (11 * s) - 2) < 1.3 * s + .2) | (v > top - .07))
        fill(ribs, WOOD, .75 - (np.abs((px + 400) % (11 * s) - 2)) * .3)
    fill(planked, WOOD, shade + .12)
    fill(planked & (v < .26), PITCH, .7 - seam * .45 - u * .12 + .5 * v)
    fill(planked & (v > top - .1), WOOD, .98 - u * .1)
    if s > .32:
        for lev in (.5, .78):  # cùng với nhà trên boong là ba tầng
            for k in np.linspace(-.78, .78, 9):
                if lev < built and not (door and abs(k) < .2):
                    flat((np.abs(px - k * half) < 1.5 * s + .2) & (np.abs(v - lev) < 1.5 * s / tall + .01) & planked, '3a2030')
    if door:
        dw = 9 * s
        frame = (np.abs(px) < dw + 1.6 * s) & (v > .12) & (v < .88)
        gap = (np.abs(px) < dw) & (v > .15) & (v < .83)
        flat(frame, 'ecc88c')
        if door == 'open':
            fill(gap, '24141e 3a2030 6a4030', .1 + (.8 - v) * .5)
        else:
            fill(gap, WOOD, .5 - (np.abs(px % max(3, 4 * s)) < 1) * .3)
            flat(gap & (np.abs(np.abs(v - .49) - .2) < .035), '5a3426')
    # viền
    f = np.pad(whole, 1)
    near = (f[:-2, 1:-1] | f[2:, 1:-1] | f[1:-1, :-2] | f[1:-1, 2:]) & ~whole
    flat(near, INK)
    if tint:
        a[whole, :3] = np.round(a[whole, :3] + (np.array(hx(tint)[0]) - a[whole, :3]) * amount)
    return whole


# ---------- Người ----------
NOAH = palette('ece6da', '8a5a34', 'f8f4ec', '3f7a55', 'd9a85a')
FAMILY = {
    'noah_wife': (palette('f0dca8', 'b5533f', INK, 'c98f4a', '9c5a6c'), VEIL),
    'shem': (palette('c7a27a', '3f6f9f', '4a2f22', '35607a', '8fb0a8'), None),
    'ham': (palette('e0b04c', '7a3a2c', '2f201c', '8a4a34', 'c9bfa0', 'd09a68'), None),
    'japheth': (palette('5a3a2a', '5a3a2a', INK, '6f5a8a', 'd8c8a0'), SHAVEN),
    'shem_wife': (palette('9cc4c8', 'f0d080', INK, '4f8088', 'e0d4b0'), VEIL),
    'ham_wife': (palette('e8a070', 'fff0c8', INK, 'b86848', '6f8a5a', 'd09a68'), VEIL),
    'japheth_wife': (palette('c4a4d4', 'f4e0a0', INK, '8a6aa0', 'd0a080'), VEIL),
}
TOWN = {
    'townsman': (palette('7d7480', 'a03a3a', '2a2024', '54485c', '8a6a6a'), None),
    'townsman_2': (palette('b0604c', 'e0b04c', '3a2420', '6e3a34', '7a7a58', 'd09a68'), None),
    'townswoman': (palette('8a9070', 'd8c8a0', INK, '5c6448', 'a07868'), VEIL),
}


TINY = """..kkk..
.khhhk.
.khssk.
.khssk.
..kkk..
.krrrk.
krrrrrk
krrrrrk
krrrrrk
.kkkkk.""".split()
TINY_UP = {3: '.khsskk', 4: '..kkksk', 5: '.krrrk.'}


def tiny(c, x, y, robe, head='ece6da', up=False):
    """Người rất xa, cao 10 pixel. [up]: giơ tay."""
    rows = [TINY_UP.get(i, r) if up else r for i, r in enumerate(TINY)]
    over(c.a, sprite(rows, dict(k=INK, h=head, s='eeb07c', r=robe), 8, 10), int(x) - 3, int(y) - 10)


CROWD = (('d9a85a', 'ece6da'), ('9c5a6c', 'f0dca8'), ('8fb0a8', 'c7a27a'), ('e0d4b0', '9cc4c8'), ('c9bfa0', 'e0b04c'),
         ('6f8a5a', 'e8a070'), ('d8c8a0', '5a3a2a'), ('d0a080', 'c4a4d4'))


# ---------- Muông thú cỡ chibi, đầu quay sang phải ----------
def beast(w, h, draw):
    """0-1 đứng (gật đầu), 2-3 bước đi."""
    frames = []
    for n, step in ((0, 0), (1, 0), (0, 1), (1, -1)):
        s = Stamp(w, h)
        draw(s, n, step)
        a = np.zeros((h, w, 4), np.uint8)
        shadow(a, w / 2 - .5, w * .38, 1.6, h - 1.6)
        over(a, s.a, 0, -1)
        frames.append(a)
    return frames


def feet(s, back, front, y0, y1, colour, far, step, w=2):
    """Bốn chân; [step] làm hai chân chéo nhau đưa tới, lui.

    [back], [front] là cột ngoài cùng của chân sau và chân trước. Hai chân phía bên kia chỉ ló ra
    một chút bên trong và ngắn hơn, để giữa bụng và mặt đất luôn có khoảng trống nhìn xuyên qua.
    """
    def leg(x0, x1, k, y2, c):
        for y in range(y0, y2 + 1):
            d = round(k * (y - y0) / (y2 - y0))
            for x in range(x0, x1 + 1):
                s.dot(x + d, y, c)

    inner = max(1, w // 2)
    leg(back + w, back + w + inner - 1, -step, y1 - 1, far)
    leg(front - w - inner + 1, front - w, step, y1 - 1, far)
    leg(back, back + w - 1, step, y1, colour)
    leg(front - w + 1, front, -step, y1, colour)


def small_elephant(s, n, step):
    g = '5a5a74 7a7c92 9a9eb0 bcc2cc'
    feet(s, 6, 26, 20, 29, '8a8ca2', '6a6a82', step, 4)
    s.oval(16, 16, 12, 9, g); s.line([(4, 14), (2, 20)], '6a6a82')
    s.poly([(30, 13 + n), (35, 15 + n), (36, 23 + n), (34, 27 + n), (32, 26 + n), (32, 20 + n)], g, .55)
    s.oval(28, 12 + n, 6, 7, g); s.oval(23, 13 + n, 4.5, 6.5, '6a6a82 8a8ca2 aeb2c2')
    s.outline(); s.line([(31, 19 + n), (34, 20 + n)], 'fff6e4'); s.dot(30, 11 + n, INK)


def small_lion(s, n, step):
    g = 'b87838 d89a4c f0be6c'
    feet(s, 4, 16, 14, 21, 'd89a4c', 'b87838', step)
    s.line([(4, 12), (2, 9), (2, 6)], 'd89a4c'); s.oval(2, 5, 1.2, 1.4, '7a4428 9a5a30')
    s.oval(10, 13, 7, 4, g); s.oval(17, 10 + n, 5.4, 6, '7a3c24 9a5230 c07038'); s.oval(18, 10 + n, 3.2, 3.6, g)
    s.outline(); s.dot(18, 9 + n, INK); s.dot(20, 9 + n, INK); s.dot(20, 12 + n, '7a3c24')


def small_deer(s, n, step):
    g = '9a5c34 bc7c48 dca268'
    feet(s, 5, 15, 15, 21, 'bc7c48', '8a5030', step, 1)
    s.oval(10, 14, 6.5, 3.4, g); s.poly([(13, 14), (16, 7 + n), (18, 7 + n), (17, 15)], g, .6); s.oval(18, 8 + n, 3, 2.2, g)
    for x in (15, 18):
        s.line([(x, 6 + n), (x - 1, 3 + n), (x + 1, 1 + n)], 'e8d0a0')
    s.outline()
    for x, y in ((7, 13), (10, 12), (12, 14)):
        s.dot(x, y, 'fff0d8')
    s.dot(18, 7 + n, INK)


def small_cow(s, n, step):
    g = 'd8ccc0 f0e8dc fffaf0'
    feet(s, 5, 17, 14, 21, 'f0e8dc', 'c8b8ac', step)
    s.line([(3, 10), (2, 16)], 'd8ccc0'); s.oval(11, 12, 8, 4.6, g); s.oval(8, 11, 2.6, 2.2, '6a4434 7e5440')
    s.oval(19, 9 + n, 3.2, 3.2, '6a4434 7e5440 946650'); s.oval(20, 11 + n, 2.4, 1.6, 'e8a898 f8c8b8')
    s.dot(17, 5 + n, 'fff0c8'); s.dot(21, 5 + n, 'fff0c8')
    s.outline(); s.dot(19, 8 + n, INK)


def small_giraffe(s, n, step):
    g = 'c88a3c e8b458 fcd888'
    feet(s, 4, 16, 26, 37, 'e8b458', 'b87830', step)
    s.oval(10, 25, 6.5, 4.4, g); s.poly([(11, 25), (15, 8 + n), (18, 8 + n), (17, 27)], g, .6); s.oval(18, 7 + n, 3.4, 2.3, g)
    s.line([(15, 5 + n), (15, 2 + n)], '7a4428'); s.line([(17, 5 + n), (17, 2 + n)], '7a4428')
    s.outline()
    for x, y in ((6, 24), (9, 23), (12, 25), (8, 27), (14, 21), (15, 17), (14, 24), (16, 12)):
        s.dot(x, y, 'a05c2c'); s.dot(x + 1, y, 'a05c2c')
    s.dot(18, 6 + n, INK)


def small_rabbit(s, n, step):
    g = 'b09078 d0b49c ecd8c4'
    up = 1 if step else 0
    s.oval(6, 11 - up, 4, 3, g); s.oval(9, 8 + n - up, 2.5, 2.2, g); s.oval(2, 10 - up, 1.2, 1.2, 'fffaf0 fffaf0')
    s.line([(8, 6 + n - up), (7, 3 + n - up)], 'd0b49c'); s.line([(10, 6 + n - up), (10, 3 + n - up)], 'ecd8c4')
    s.outline(); s.dot(10, 8 + n - up, INK)


def small_tortoise(s, n, step):
    g = '6a8a4c 8cac5c b0cc78'
    s.oval(4 + step * .5, 13, 1.6, 1.2, g); s.oval(10 - step * .5, 13, 1.6, 1.2, g); s.oval(13, 9 + n, 2, 1.8, g)
    s.oval(7, 10, 5.2, 3.6, '5a3c28 7e5834 a87c48 c89c60')
    s.outline(); s.dot(6, 8, '5a3c28'); s.dot(8, 10, '5a3c28'); s.dot(13, 8 + n, INK)


BEASTS = {'elephant': (40, 32, small_elephant), 'lion': (24, 24, small_lion), 'deer': (24, 24, small_deer), 'cow': (24, 24, small_cow),
          'giraffe': (24, 40, small_giraffe), 'rabbit': (16, 16, small_rabbit), 'tortoise': (16, 16, small_tortoise)}
SMALL = {k: beast(w, h, f) for k, (w, h, f) in BEASTS.items()}


def small(c, name, x, y, t, flip=False, walk=True):
    """Đặt một con vật cỡ nhỏ lên toàn cảnh."""
    a = SMALL[name][(2 + t // 2 % 2) if walk else nod(t, x)]
    a = a.copy(); a[a[..., 3] < 255] = 0
    over(c.a, a[:, ::-1] if flip else a, int(x) - a.shape[1] // 2, int(y) - a.shape[0])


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


def small_bird(t, colours, olive=False, k=1.):
    """Chim bay nhìn ngang, khung 24×24 (nhân [k]): thân thon, đuôi xoè, hai cánh tách rời."""
    back, belly, wing, edge, far, beak, eye = colours
    size = math.ceil(24 * k); near, away = WINGS[BEATS[t % N]]
    a = np.zeros((size, size, 4), np.uint8)

    def layer(draw):
        s = Stamp(size, size); draw(s); s.outline(); over(a, s.a, 0, 0)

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
    put(a, round(18 * k), round(10 * k), eye)
    layer(front)
    if olive:
        stroke(a, (20, 12), (22, 16), '2f6b3a')
        for x, y in ((18, 13), (21, 13), (19, 15), (22, 15), (20, 17), (22, 18)):
            put(a, x, y, 'c0f070'); put(a, x + (1 if x < 22 else -1), y, '8cc05a'); put(a, x, y + 1, '2f6b3a')
    return a


def birds(c, t, flock):
    """Đàn chim trên tranh lớn: (x, y, loài, lệch nhịp, quay trái, to)."""
    for x, y, kind, shift, flip, big in flock:
        s = Stamp(1, 1); s.a = small_bird(t + shift, FEATHERS[kind], k=1. if big else .7); s.h, s.w = s.a.shape[:2]
        s.on(c, x + 1.5 * math.sin(phase(t) + shift), y + (0, 1, 0, -1)[BEATS[(t + shift) % N]], flip)


# ---------- Đồ vật ----------
def logs():
    a = np.zeros((24, 40, 4), np.uint8)
    shadow(a, 20, 19, 2.4, 21)
    s = Stamp(40, 24)
    for x, y in ((3, 18), (6, 13), (9, 8)):  # ba lớp gỗ chồng lên nhau
        n = 34 - (18 - y)
        s.poly([(x, y - 2), (n, y - 2), (n, y + 2), (x, y + 2)], WOOD, .75 - (s.y - y + 2) / 9)
        s.line([(x + 6, y), (n - 4, y)], '7c4a30')
        s.oval(n, y, 2.4, 2.8, 'bc8450 ecc88c'); s.dot(n, y, '7c4a30')
    s.outline(); over(a, s.a, 0, 0)
    return a


def pitch_pot(t):
    """Nồi nhựa đen đang sủi bọt."""
    s = Stamp(16, 16)
    s.oval(7.5, 10, 5.5, 4.6, '6a4038 965a44 bc7a54'); s.oval(7.5, 6.5, 4.6, 1.6, '1c141c 1c141c')
    s.line([(12, 5), (10, 1)], 'bc8450')
    s.outline()
    s.dot(5 + t % 4, 6, '5a5060'); s.dot(9 - t // 2 % 3, 7, '7a7084')
    return s.a


def ark_vision(t):
    """Hình con tàu bằng nét sáng, như Nô-ê hình dung khi nghe lời dặn."""
    a = np.zeros((56, 80, 4), np.uint8)
    m = ark(a, 40, 50, 37)
    solid = a.copy(); a[:] = 0
    lum = solid[..., :3].astype(int).sum(-1)
    ink = (np.abs(solid[..., :3].astype(int) - hx(INK)[0]).sum(-1) == 0) & m
    y, x = np.mgrid[0:56, 0:80]
    a[m | (solid[..., 3] > 0)] = (*hx('fff0b0')[0], 120)
    a[m & (lum < 260)] = (*hx('f0b840')[0], 200)
    a[ink] = (*hx('fffef0')[0], 255)
    a[ink & ((x + y + t * 4) % 32 < 5)] = (*hx('f8c850')[0], 255)
    r = np.random.RandomState(3)
    for i in range(14):
        px, py = r.randint(2, 78), r.randint(2, 54)
        if (i + t) % 8 < 3:
            for ox, oy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                put(a, px + ox, py + oy, 'fffef0')
    return a


def altar(t):
    """Bàn thờ bằng đá, lửa nhỏ và làn khói thơm bay lên."""
    a = np.zeros((64, 32, 4), np.uint8); ph = phase(t)
    shadow(a, 15.5, 14, 2.4, 61)
    for i in range(22):  # khói
        q = ((i + t * 22 / 8) % 22) / 22
        disc(a, 15.5 + 4 * math.sin(q * 6 + 1) * q * 1.6, 40 - q * 38, 1.4 + 2.6 * math.sin(min(q * 1.3, 1) * 2.6), 1.6, 'f4f0ea' if i % 2 else 'dcd8dc')
    s = Stamp(32, 64); stone = '5f5668 857c8c aaa2ac cec8c8'
    for x0, x1, y0, y1 in ((3, 11, 54, 60), (12, 20, 54, 60), (21, 28, 54, 60), (5, 15, 48, 53), (16, 26, 48, 53), (3, 28, 44, 47)):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], stone, .9 - (s.y - y0) / 12 - (s.x - x0) / 40)
        s.line([(x0, y1), (x1, y1)], '5f5668')
    s.outline()
    for x in (8, 12, 16, 20):
        s.line([(x, 42), (x + 4, 43)], '7c4a30', 2)
    for x, k in ((10, 4), (14, 7), (18, 6), (21, 4)):
        q = k + round(1.4 * math.sin(ph + x))
        s.poly([(x - 2, 42), (x + 2, 42), (x + .5, 42 - q)], 'e8622f', .5); s.line([(x, 42), (x, 43 - q // 2)], 'fdcc55')
    over(a, s.a, 0, 0)
    return a


def stall_rail():
    a = np.zeros((16, 88, 4), np.uint8)
    s = Stamp(88, 16)
    for y in (5, 11):
        s.poly([(0, y - 1), (87, y - 1), (87, y + 1), (0, y + 1)], WOOD, .7)
    for x in range(3, 88, 20):
        s.poly([(x, 1), (x + 3, 1), (x + 3, 15), (x, 15)], WOOD, .85)
    over(a, s.outline().a, 0, 0)
    return a


# ---------- Nền chibi ----------
def dots(a, colours, seed, count, top=0):
    r = np.random.RandomState(seed)
    for i in range(count):
        x, y = r.randint(0, 88), r.randint(top, 120)
        a[y, x:x + 2] = hx(colours[i % len(colours)])[0]


def town():
    """Thành phố cũ: nhà gạch bùn san sát, đồ đạc vỡ ngổn ngang."""
    a = np.zeros((120, 90, 3), np.uint8); a[:] = hx('b89a78')[0]
    dots(a, ('a58866', 'cbb08c', '9a7c5e'), 3, 260, 46)
    for y in range(20):
        a[y] = hx('8a98a8 9caab4 b4bcbc c8c8bc'.split()[min(3, y // 5)])[0]
    for x, y, w, h, k in ((-4, 12, 26, 30, 0), (20, 6, 22, 34, 1), (40, 14, 20, 26, 2), (58, 4, 24, 36, 0), (78, 13, 20, 30, 1),
                          (-8, 26, 22, 26, 2), (68, 30, 30, 22, 2)):
        wall = ('c09468 a87c54 dcb488', 'ab8460 936c4c c8a078', 'cca67c b48c64 e4c498')[k].split()
        for j in range(y, y + h):
            for i in range(x, x + w):
                edge = i in (x, x + w - 1) or j in (y, y + h - 1)
                put(a, i, j, INK if edge else wall[2] if j < y + 3 else wall[1] if i > x + w - 6 else wall[0])
        for i in range(x + 2, x + w - 2, 4):  # gờ mái
            put(a, i, y - 1, INK); put(a, i + 1, y - 1, INK)
        for i in (x + 5, x + w - 10):
            for j in range(y + 8, y + 13):
                for q in range(4):
                    put(a, i + q, j, '4a2f3a')
        for j in range(y + h - 10, y + h - 1):
            for q in range(6):
                put(a, x + w // 2 - 3 + q, j, '4a2f3a')
    for x, y in ((12, 66), (78, 74), (16, 112), (70, 114)):  # bình vỡ
        disc(a, x, y + 1, 5, 2, '9a7c5e'); disc(a, x, y, 3, 2.4, INK); disc(a, x, y, 2.2, 1.7, 'b5603f')
        for ox, oy in ((5, 1), (-5, 2), (4, -2)):
            put(a, x + ox, y + oy, 'b5603f'); put(a, x + ox + 1, y + oy, '7a3c2c')
    return a


def field():
    """Đồng cỏ nơi gia đình Nô-ê ở."""
    a = lawn(21); a[:12] = hx('2f6b3a')[0]
    canopy_row(a, 20, 31); canopy_row(a, 30, 32, xs=range(3, 96, 15))
    for y in range(44, 62, 4):  # luống rau
        for x in range(60, 90):
            a[y:y + 2, x] = hx('8a6440')[0]
            if x % 4 == 1:
                put(a, x, y - 1, '2f7040'); put(a, x + 1, y - 2, 'aed468'); put(a, x - 1, y - 2, '78b450')
    sprouts(a, 23, 46, 42, lambda x, y: not (x > 56 and y < 64))
    return a


def ark_side(opened):
    """Ngay cạnh con tàu: vách ván cao quá khung hình, cửa ở giữa."""
    a = lawn(25); w = hx(WOOD); pit = hx(PITCH)
    yy, xx = np.mgrid[0:120, 0:90]
    for y in range(64):
        for x in range(90):
            row = y // 8; seam = y % 8 == 7; butt = (x + row * 37) % 46 == 0
            v = 3.1 - (y % 8) * .16 + .5 * math.sin(row * 2.3 + x * .05) + (B[y % 4, x % 4] - .5) * .7
            k = 0 if seam or butt else int(np.clip(round(v), 1, 4))
            a[y, x] = (pit[min(3, max(0, k))] if y >= 48 else w[k])
    for y in range(3, 64, 8):  # đinh gỗ
        for x in range(4, 90, 23):
            put(a, x + y // 8 * 5 % 11, y, '5a3426')
    for x in (10, 74):  # cửa sổ
        a[8:18, x - 4:x + 6] = hx(INK)[0]; a[9:17, x - 3:x + 5] = hx('ecc88c')[0]; a[11:16, x - 2:x + 4] = hx('3a2030')[0]
    a[14:64, 26:64] = hx(INK)[0]; a[15:64, 27:63] = hx('ecc88c')[0]; a[17:64, 27:28] = hx('d8a868')[0]
    for y in range(18, 64):
        for x in range(30, 60):
            if opened:
                v = (y - 18) / 46 + (B[y % 4, x % 4] - .5) * .4
                a[y, x] = hx('24141e 2f1a26 46282c 6a4030')[int(np.clip(v * 3, 0, 3))]
            else:
                k = 1 if (x - 30) % 6 == 5 else 3 + (B[y % 4, x % 4] > .6) * 1
                a[y, x] = w[k]
    a[64:66] = hx('2c4a34')[0]; a[66:68] = hx('468a40')[0]
    if opened:
        for y in range(62, 86):  # cầu ván, rộng dần về phía người xem
            e = 15 + (y - 62) * .28
            for x in range(90):
                d = abs(x - 44.5)
                if d <= e + 1:
                    a[y, x] = hx(INK)[0] if d > e or y == 85 else w[1] if (y - 62) % 5 == 4 else w[4] if d > e - 2 else w[3]
    else:
        for y in (26, 50):
            a[y:y + 4, 30:60] = hx('7c4a30')[0]; a[y, 30:60] = hx('d8a868')[0]
        a[17, 29:61] = hx(INK)[0]; a[17:64, 29] = hx(INK)[0]; a[17:64, 60] = hx(INK)[0]; a[62:64, 29:61] = hx(INK)[0]
        for y in range(36, 41):
            a[y, 52:56] = hx('f0b840' if y in (36, 40) else '5a3426')[0]
    sprouts(a, 27, 44, 88 if opened else 70)
    return a


def planks(a, y0, seed=0):
    """Sàn gỗ từ dòng [y0] trở xuống."""
    w = hx(WOOD)
    for y in range(y0, 120):
        for x in range(90):
            row = (y - y0) // 9
            v = 2.9 + .35 * math.sin(row * 1.9 + x * .07) + (B[y % 4, x % 4] - .5) * .5
            a[y, x] = w[1] if (y - y0) % 9 == 8 or (x + row * 31) % 52 == 0 else w[int(np.clip(round(v), 2, 3))]


def ark_inside():
    """Trong lòng tàu: cửa sổ nhỏ trên cao, chuồng thú, sàn gỗ có rơm."""
    a = np.zeros((120, 90, 3), np.uint8); w = hx('3a2228 4e2e2c 643e34 7c5040 946448')
    for y in range(70):
        for x in range(90):
            v = 2.2 + .4 * math.sin(y // 7 * 2.1 + x * .06) + (B[y % 4, x % 4] - .5) * .7
            a[y, x] = w[0] if y % 7 == 6 else w[int(np.clip(round(v), 1, 3))]
    planks(a, 66)
    for x in (4, 43, 82):  # cột
        a[0:66, x - 1:x + 6] = hx(INK)[0]; a[0:66, x:x + 5] = hx('7c4a30')[0]; a[0:66, x:x + 2] = hx('a8703f')[0]
    a[0:8] = hx(INK)[0]; a[0:7] = hx('7c4a30')[0]; a[5:7] = hx('5a3426')[0]
    a[11:25, 56:74] = hx(INK)[0]; a[12:24, 57:73] = hx('d8a868')[0]; a[14:22, 59:71] = hx('b8dcea')[0]; a[14:17, 59:71] = hx('e4f2ee')[0]
    a[14:22, 64:66] = hx('9c6540')[0]
    for y in range(8, 15):  # đèn dầu treo
        put(a, 25, y, INK)
    disc(a, 25, 19, 10, 8, '7c5040'); disc(a, 25, 19, 6, 5, 'a8703f'); disc(a, 25, 18, 3.4, 4, INK); disc(a, 25, 18, 2.4, 3, 'fdcc55'); disc(a, 25, 18.6, 1.1, 1.6, 'fff8d8')
    r = np.random.RandomState(5)
    for i in range(190):  # rơm
        x, y = r.randint(0, 88), 60 + int(r.rand() ** 1.6 * 24)
        stroke(a, (x, y), (x + r.randint(-3, 4), y + r.randint(-1, 2)), ('e8c868', 'c8a04c', 'f4dc90')[i % 3])
    for x, y in ((8, 108), (80, 104)):  # bao lương thực
        disc(a, x, y + 3, 9, 3, '7c4a30'); disc(a, x, y - 2, 7.6, 7, INK); disc(a, x, y - 2, 6.6, 6, 'c8ac7c'); disc(a, x - 1, y - 3, 4, 3.6, 'dcc498')
        disc(a, x, y - 9, 2.6, 1.8, INK); disc(a, x, y - 9, 1.7, 1, 'e8c868')
    return a


def ark_window(kind):
    """Bên cửa sổ trên tàu. [kind]: 'sea' nước mênh mông, 'dusk' chiều tối, 'green' đất đã xanh lại."""
    a = np.zeros((120, 90, 3), np.uint8); w = hx(WOOD)
    sky_, sea_, hill = {
        'sea': ('7ab6da 98c9e2 b8dae6 dcecec', '2f6f9f 3a86b4 4a9cc4 63b4d2', '6b6a80 8c8290 b09c98'),
        'dusk': ('7a62a0 b877a0 e8957e f8bc78', '4a5088 7c6a98 c08a94 f4bc8c', '4a4470 6a5884 947090'),
        'green': ('7ab6da 98c9e2 b8dae6 dcecec', '3a86b4 4a9cc4 63b4d2 8fd0e0', '3c7a44 5a9a4c 8cc05a')}[kind]
    for y in range(66):
        for x in range(90):
            p = (sky_, y / 46) if y < 46 else (sea_, (y - 46) / 20)
            q = hx(p[0]); a[y, x] = q[int(np.clip(round(p[1] * (len(q) - 1) + (B[y % 4, x % 4] - .5) * .9), 0, len(q) - 1))]
    hk = hx(hill); tall = {'sea': .55, 'dusk': .8, 'green': 1.1}[kind]
    for cx, h, wd in ((22, 14, 13), (40, 9, 12), (66, 19, 17), (80, 11, 14)):  # núi nhô khỏi mặt nước
        for x in range(90):
            top = 47 - h * tall * (1 - abs(x - cx) / wd) - (x * 7 % 3) * .5
            for y in range(int(max(top, 0)), 48):
                if abs(x - cx) < wd:
                    a[y, x] = hk[2 if x < cx - wd * .15 and y < top + 7 else 1 if x < cx + 2 else 0]
    for x in range(90):
        if kind != 'green' or x % 5:
            a[47 + (x // 3) % 2, x] = hx('f4fbfa' if kind != 'dusk' else 'fff0cc')[0]
    if kind == 'green':
        for x in range(90):
            top = 55 + round(2 * math.sin(x * .13)); a[top:66, x] = hx('5a9a42' if (x + top) % 3 else '8cc05a')[0]
    for i, (x, y) in enumerate(((16, 14), (58, 9), (74, 20))):  # mây
        for ox, oy, q in ((0, 0, 4), (5, 1, 3), (-5, 1, 3)):
            disc(a, x + ox, y + oy, q * 1.5, q * .6, 'f6f7ee' if kind != 'dusk' else 'fcd8a4')
    for y in range(66):  # khung cửa
        for x in range(90):
            if x < 8 or x > 81 or y < 5 or y > 60:
                a[y, x] = w[1] if (x + y) % 9 == 0 else w[2]
            if x in (8, 81) and 4 < y < 61 or y in (5, 60) and 7 < x < 82:
                a[y, x] = hx(INK)[0]
            if (x in (6, 7, 82, 83) and 2 < y < 63) or (y in (3, 4, 61, 62) and 5 < x < 84):
                a[y, x] = w[4]
    for y in range(66, 76):
        a[y] = w[2 if y % 5 else 1]
    a[75] = hx(INK)[0]
    planks(a, 76)
    if kind == 'dusk':
        a[:] = np.round(a + (np.array(hx('c86a70')[0]) - a) * .14)
    return a


def new_land():
    """Vùng đất mới dưới chân núi; con tàu đậu ở phía xa."""
    a = lawn(41, '74b44c', ('66a444', '8cc85a'))
    for y in range(34):
        q = hx('7ab6da 98c9e2 b8dae6 dcecec'); a[y] = q[min(3, y // 9)]
    for x in range(90):
        top = int(25 - 11 * max(0, 1 - abs(x - 62) / 34) - 7 * max(0, 1 - abs(x - 14) / 22) - (x * 5 % 3) * .5)
        a[top:40, x] = hx('7c98a0' if x > 62 or 14 < x < 30 else '94b0a8')[0]; a[top:top + 2, x] = hx('dcecec')[0]
        low = 32 + round(1.6 * math.sin(x * .09)); a[low:44, x] = hx('5a9a4c')[0]; a[low, x] = hx('a4d060')[0]
    ark(a, 62, 33, 21, door=None, roof=False)
    for x, y in ((6, 42), (18, 40), (34, 41), (88, 43)):
        disc(a, x, y - 4, 6, 5, INK); disc(a, x, y - 4, 5, 4, '4c9246'); disc(a, x - 1, y - 5.5, 3, 2, '8cc05a')
        for q in range(3):
            put(a, x, y + q, '4a2c28'); put(a, x + 1, y + q, '6e4634')
    sprouts(a, 43, 70, 50)
    return a


# ---------- Toàn cảnh ----------
DAY = THEMES['day']
STORM = dict(sky='141a30 1e2844 2c3a58 44546e 64748a', cloud='1e2640 303c58 485870', sea='0c1a34 142a4a 204264 345f80 5a8aa0', foam='c8dce4',
             hills='1e2c40 2a3c4e 38505c 4a666a', grass='16302e 1e4034 2c543c 406a44 5a8050', bare='2c2a38 403a44 585058 746a6a',
             far='262a40 363c54 4a5068 646a80', leaf='0e2428 183430 264838 386040 54784a', bark='1c1822 2e2630 443840')
DULL = dict(DAY, sky='5a7490 7890a4 98acb4 b8c4c0 d0d4c8', cloud='6c7c90 8c9aa6 acb4b8', sea='1e4868 2c6080 447c98 6c9cac 9cbcc0')


def swells(c, th, t, top, count=10, step=1.7, high=1.):
    """Sóng lớn nhấp nhô, càng gần càng cao."""
    ramp = th['sea'].split(); ph = phase(t)
    for i in range(count):
        y0 = top + 5 + i * i * step
        crest = y0 + high * ((1 + i * .9) * np.sin(X / (9 + i * 3.4) + i * 2.1 + ph) + i * .5 * np.sin(X / 7 - ph + i))
        c.paint((Y > crest) & (Y < crest + 4 + i * 1.6), ' '.join(ramp[:4]), .9 - (Y - crest) / (4 + i * 1.6))
        c.paint((np.abs(Y - crest) < .7 + i * .16) & (np.sin(X * .07 + i * 1.7) > -.5), ramp[4] + ' ' + th['foam'], .5 + np.sin(X * .11 + i * 1.7) * .5)


def rain(c, t, count=170, colour='9cb8cc', faint='5c7890', lean=.28):
    r = np.random.RandomState(13)
    for i in range(count):
        x, y = r.randint(-10, W + 60), (r.randint(0, 240) + t * 30 * (1 + i % 2)) % 240
        n = 7 + i % 5
        c.line([(x - y * lean, y), (x - (y + n) * lean, y + n)], colour if i % 3 == 0 else faint)


def heavy_clouds(c, th, t, low=70, seed=31):
    n = fbm(seed, 44, 16) - np.clip((Y - low + 14) / 34, 0, 1) + .012 * math.sin(phase(t))
    c.paint((Y < low + 24) & (n > .2), th['cloud'], .1 + (n - .2) * 1.7, .8)


def splash(c, x, y, rx, t, foam='c8dce4'):
    r = np.random.RandomState(int(x + y))
    for i in range(int(rx * 1.5)):
        q = (r.rand() + t / N) % 1
        c.px(x + r.uniform(-1, 1) * rx, y - math.sin(q * 3.1) * r.uniform(2, 7), foam)


def meadow_view(c, th, t, trees=True, hill=84):
    """Đồng cỏ nhìn xa, dãy núi phía sau."""
    sky(c, th)
    x = np.arange(W)
    for base, amp, seed, v in ((hill + 6, 16, 7, .75), (104, 8, 9, .35)):
        peak = base + 9 * np.sin(x * .03 + seed) + ridge(seed, 0, amp, 26)
        c.paint((Y >= peak) & (Y < HY + 8), th['hills'], v - (Y - peak) / 90 + (fbm(seed, 10, 8) - .5) * .5)
    k = (Y - HY) / (H - HY)
    m = Y >= HY
    c.paint(m, th['grass'], .76 - k * .34 + np.sin(X * .035 + Y * .05) * .12 + (fbm(50, 16, 5) - .5) * .55)
    if trees:
        for xx, y, s, q in ((4, 126, 8, 1), (16, 123, 6, 2), (166, 124, 6, 3), (177, 128, 8, 4)):
            tree(c, th, xx, y, s, q, t)
    return m


def ramp_way(c, x0, y0, x1, y1, wide=8):
    """Cầu ván từ cửa tàu (x0, y0) xuống đất (x1, y1)."""
    w0, w1 = wide, wide * 1.5
    c.poly([(x0 - w0 - 1, y0 - 1), (x0 + w0 + 1, y0 - 1), (x1 + w1 + 1, y1 + 1), (x1 - w1 - 1, y1 + 1)], INK, 0.)
    c.poly([(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)], WOOD, .8 - (np.floor(Y) % 4 == 0) * .35)


def warning(t):
    """Trang 7: trời còn sáng, nhưng mây đen đã kéo tới."""
    c = C(); th = DULL
    m = meadow_view(c, th, t); meadow(c, th, m, t)
    n = fbm(38, 40, 16) + np.clip((X - 62) / 130, -.4, .5) - np.clip((Y - 58) / 42, 0, 1) + .01 * math.sin(phase(t))
    c.paint((Y < 112) & (n > .5), '141a30 1e2844 2c3a58 4c5c76 8090a0', .95 - (n - .5) * 2.1, .8)
    r = np.random.RandomState(4)
    for i in range(80):  # mưa ở rất xa
        x, y = r.randint(118, 180), 84 + (r.randint(0, 30) + t * 4) % 30
        c.line([(x, y), (x - 1, y + 4)], '5c7088')
    if t in (5,):
        c.line([(146, 74), (141, 86), (147, 90), (140, 108)], 'fff8d0', 2)
    tree(c, th, 36, 190, 24, 30, t); bush(c, th, 166, 226, 18, 12, 41)
    a = people(NOAH)[nod(t, 0)]; a = a.copy(); a[a[..., 3] < 255] = 0
    over(c.a, a, 88, 176)
    rays(c, t, 78, -60, 220)
    return c.a


def building(t):
    """Trang 10: con tàu đang được đóng, người nhỏ xíu bên cạnh."""
    c = C(); th = DAY
    m = meadow_view(c, th, t); clouds(c, th, t, low=52); meadow(c, th, m & (Y > 196), t)
    c.paint((Y > 168) & (((X - 90) / 92) ** 2 + ((Y - 182) / 17) ** 2 < 1), th['bare'], .6 + (noise(8, 4, 3) - .5) * .5)
    for x in range(24, 170, 22):  # trụ chống
        c.line([(x, 180), (x + (5 if x < 90 else -5), 160)], INK, 4); c.line([(x, 180), (x + (5 if x < 90 else -5), 160)], '9c6540', 2)
    ark(c.a, 90, 176, 78, door='open', built=.66)
    for x in (34, 62, 118, 146):  # giàn giáo
        c.line([(x, 184), (x, 128)], INK, 3); c.line([(x, 183), (x, 129)], 'd8a868')
    for x0, x1, y in ((28, 68, 150), (112, 152, 150), (28, 68, 132), (112, 152, 132)):
        c.line([(x0, y), (x1, y)], INK, 4); c.line([(x0, y), (x1, y)], 'd8a868', 2)
    for y in range(133, 184, 5):  # thang
        c.line([(74, y), (80, y)], 'ecc88c')
    c.line([(73, 184), (73, 130)], 'bc8450'); c.line([(81, 184), (81, 130)], 'bc8450')
    hit = t % 4 < 2
    for i, (x, y) in enumerate(((44, 148), (136, 130), (126, 148), (54, 130))):
        tiny(c, x, y, *CROWD[(2, 4, 6, 0)[i]], up=hit if i % 2 else not hit)
    for x, y, k in ((24, 204, 1), (150, 206, 3), (96, 200, 5), (112, 212, 7)):
        tiny(c, x, y, *CROWD[k])
    over(c.a, logs(), 30, 196); over(c.a, logs(), 122, 212); over(c.a, pitch_pot(t), 82, 206)
    return c.a


def boarding(t):
    """Trang 14: từng đôi thú kéo nhau lên tàu."""
    c = C(); th = DULL
    m = meadow_view(c, th, t); heavy_clouds(c, dict(th, cloud='4a5a74 66788e 8c9aa6 b4bcbc'), t, 52)
    meadow(c, th, m & (Y > 158), t)
    ark(c.a, 92, 150, 78, door='open')
    ramp_way(c, 92, 145, 92, 166)
    birds(c, t, [(34, 64, 0, 0, False, False), (54, 54, 0, 2, False, False), (132, 56, 2, 3, True, False), (154, 64, 2, 5, True, False),
                 (30, 84, 1, 4, False, False), (18, 78, 1, 1, False, False)])
    small(c, 'rabbit', 86, 156, t); small(c, 'rabbit', 97, 160, t, True)
    tiny(c, 110, 166, *CROWD[0]); tiny(c, 118, 168, *CROWD[1])
    small(c, 'deer', 70, 174, t); small(c, 'deer', 54, 178, t)
    small(c, 'cow', 134, 176, t, True); small(c, 'cow', 152, 180, t, True)
    small(c, 'giraffe', 34, 186, t); small(c, 'giraffe', 20, 190, t)
    for i, (x, y) in enumerate(((108, 198), (146, 208))):
        elephant(nod(t, i * 2), True).on(c, x + 6, y, True)
    lion(nod(t, 1), True).on(c, 66, 210); lion(nod(t, 3), True).on(c, 28, 218)
    tortoise(nod(t, 6)).on(c, 96, 232); tortoise(nod(t, 2)).on(c, 66, 236)
    ewe(nod(t, 4)).on(c, 130, 236, True); ewe(nod(t, 1)).on(c, 160, 238, True)
    return c.a


def gush(c, x, y, high, t, seed):
    """Nước từ lòng đất trào lên: lõi bọt trắng, tia nước toả ra rồi rơi xuống thành vòng cung."""
    r = np.random.RandomState(seed + 70); reach = high * .42
    u = (y - Y) / high; side = (X - x) / reach
    veil = .84 - u - .8 * np.abs(side) ** 2.4 + .05 * np.sin(X * 1.9 + seed)  # màn nước mỏng phía sau
    c.paint((u > 0) & (veil > 0), '2c5674 4a7f9a 78aabf', veil * 1.1, .45)
    jets = sorted((r.uniform(-1, 1) * r.uniform(.3, 1) for _ in range(46)), key=lambda v: -abs(v))
    for v in jets:  # mỗi tia là một đường đạn đạo, từng vệt nước chạy dọc theo tia
        top = high * (1 - .45 * abs(v)) * r.uniform(.72, 1.04); start = r.rand()
        colours = ('5a8fa8', '86b8cc', 'b4d8e4') if abs(v) > .45 else ('9cc8d8', 'cce6ee', 'f2fafc')
        for z in np.linspace(0, 1, 90):
            wave = (z * 3 - t / N * 2 + start) % 1
            if wave < .62 + .3 * (z < .3):
                c.px(x + v * reach * z * 1.15, y - 4 * top * z * (1 - z), colours[2 if wave > .42 else 1 if wave > .2 else 0])
    core = np.abs(X - x) / (2.2 + 2.6 * np.clip(u, 0, 1))
    c.paint((u > 0) & (u < .74 + .08 * np.sin(X * 2.1 + phase(t))) & (core < 1), '86b8cc b4d8e4 e4f2f6 ffffff', 1 - core * .6 + np.sin(Y * .5 + phase(t) * 2 + X * 1.3) * .2)
    for _ in range(int(high * .5)):  # bụi nước
        z = (r.rand() + t / N) % 1; v = r.uniform(-1.3, 1.3)
        c.px(x + v * reach * z, y - high * (1.1 * z * (1 - z) * 4) * r.uniform(.8, 1), 'e4f2f6')
    for dx, wide in ((0, reach * .62), (-reach * .8, 6), (reach * .8, 6)):  # chỗ nước rơi xuống tung bọt
        foam = ((X - x - dx) / wide) ** 2 + ((Y - y) / 3.2) ** 2
        c.paint(foam < 1 + .35 * np.sin(X * 1.4 + phase(t) + dx), '78aabf b4d8e4 f2fafc', 1 - foam * .6 + np.sin(X * .9 - phase(t)) * .2)
    splash(c, x, y + 2, reach * 1.2, t, 'e4f2f6')


def first_rain(t):
    """Trang 16: mưa trút xuống, nước phun lên từ lòng đất."""
    c = C(); th = STORM; ph = phase(t)
    meadow_view(c, th, t); heavy_clouds(c, th, t, 74)
    if t == 2:
        c.line([(38, 50), (32, 70), (40, 76), (30, 104)], 'f0f4ff', 2); c.line([(40, 76), (50, 92)], 'c8d8f8')
    ark(c.a, 94, 164, 66, tint='1e2844', amount=.34)
    flood = 164 + 3 * np.sin(X * .06 + 1) + 1.2 * np.sin(X * .2 + ph)
    c.paint(Y > flood, th['sea'], .75 - (Y - flood) / 120 + np.sin(X * .25 + Y * .8 - ph) * .14)
    c.paint(np.abs(Y - flood) < 1, th['foam'], .5)
    swells(c, th, t, 170, 6, 2.4, .5)
    for i, (x, y, hgt) in enumerate(((20, 192, 58), (164, 198, 66), (58, 226, 46), (122, 232, 38))):
        gush(c, x, y, hgt, t, i)
    rain(c, t, 200)
    return c.a


def afloat(t):
    """Trang 17: tàu nổi lên giữa sóng."""
    c = C(); th = STORM; ph = phase(t)
    sky(c, th); heavy_clouds(c, th, t, 84, 35)
    for cx, h, wd in ((18, 26, 30), (164, 34, 36)):  # núi còn nhô lên
        peak = HY + 2 - h * np.clip(1 - np.abs(X - cx) / wd, 0, 1) - (noise(4, 5, 200) - .5) * 5
        c.paint((Y > peak) & (Y < HY + 4) & (np.abs(X - cx) < wd), th['far'], .7 - (X - cx) / wd * .4)
    sea(c, th, t, sparkle=False); swells(c, th, t, HY, 6, 1.9)
    bob = 2 * math.sin(ph)
    ark(c.a, 90, 178 + bob, 66, tilt=.045 * math.sin(ph + 1), tint='1e2844', amount=.26)
    front = 168 + 4 * np.sin(X * .055 + ph) + 1.6 * np.sin(X * .17 - ph)
    c.paint(Y > front, th['sea'], .8 - (Y - front) / 100 + np.sin(X * .2 + Y * .7 - ph) * .12)
    c.paint(np.abs(Y - front) < 1.5, th['sea'].split()[4] + ' ' + th['foam'], .5 + np.sin(X * .3 + ph) * .5)
    swells(c, th, t, 176, 6, 2.2)
    splash(c, 30, 172, 12, t); splash(c, 150, 172, 12, t)
    rain(c, t, 150)
    return c.a


def covered(t):
    """Trang 18: nước phủ kín núi cao, chỉ còn con tàu bé nhỏ."""
    c = C(); th = STORM; ph = phase(t); top = 104
    sky(c, th, top + 4); heavy_clouds(c, th, t, 74, 39)
    bob = 1.3 * math.sin(ph)
    ark(c.a, 92, 112 + bob, 32, tilt=.05 * math.sin(ph + 1), tint='1e2844', amount=.2)
    surf = top + 2 * np.sin(X * .07 + ph) + 1.1 * np.sin(X * .19 - ph)
    k = (Y - surf) / (H - top)
    c.paint(Y >= surf, '081226 0c1e3a 14304e 204866 346884 5a90a4', .92 - k * .9 + np.sin((X + Y * .5) * .08 + .3 * math.sin(ph)) * .07, .8)
    c.paint(np.abs(Y - surf) < 1.3, '5a8aa0 c8dce4', .8)
    for cx, peak, wd, v in ((40, 150, 62, .62), (142, 138, 70, .7), (92, 176, 80, .42)):  # dãy núi chìm sâu dưới nước
        line = peak + np.abs(X - cx) * (H - peak + 14) / wd + (fbm(int(cx), 9, 300) - .5) * 16
        side = np.where(X > cx + (fbm(7, 30, 9) - .5) * 14, -.22, .12)
        c.paint(Y > line, '0a1830 10263e 1a3a52 2a5468 3e7080', v + side - (Y - line) / 150 + (noise(9, 5, 7) - .5) * .2)
    r = np.random.RandomState(6)
    for i in range(24):  # bọt khí
        u = (r.rand() + t / N) % 1
        c.px(r.randint(10, 170) + 2 * math.sin(u * 9), 230 - u * 116, '7ab0c0')
    dry = c.a.copy(); rain(c, t, 130); c.a = np.where((Y < surf)[..., None], c.a, dry)
    return c.a


CALM = dict(DAY, sky='5a8cb4 7ca8c8 a4c8d8 c8dcdc ecead0', cloud='7c90a8 a8b8c4 dce0dc', sea='1e5078 2c6c94 4a90ae 78b4c4 b4dcdc')


def open_sea(c, th, t, ark_x=90, keel=170, half=60, line=162):
    ph = phase(t)
    sea(c, th, t); bob = math.sin(ph)
    ark(c.a, ark_x, keel + bob, half, tilt=.018 * math.sin(ph + 1))
    front = line + 1.6 * np.sin(X * .06 + ph) + .8 * np.sin(X * .2 - ph)
    m = (Y > front) & (np.abs(X - ark_x) < half + 12)
    c.paint(m, th['sea'], .86 - np.clip((Y - HY) / (H - HY), 0, 1) * .75 + np.sin(X * .2 + Y * .9 - ph) * .1)
    c.paint((np.abs(Y - front) < 1) & (np.abs(X - ark_x) < half * .97), th['foam'], .5)
    for y in range(line + 4, line + 30, 3):  # bóng tàu trên nước
        for x in range(int(ark_x - half * .8), int(ark_x + half * .8)):
            if (x + y * 3 + t) % 7 < 3 and abs(x - ark_x) < half * (.85 - (y - line) / 60):
                c.px(x, y, '5a5860')


def wind_blows(t):
    """Trang 20: mưa tạnh, gió thổi, mây tan."""
    c = C(); th = CALM; ph = phase(t)
    sky(c, th); glow(c, 128, 44, 62, 'b8d4d8 dce4d0 f8ecc0 fff8dc', 1.1)
    n = fbm(35, 44, 15) - np.clip((Y - 62) / 34, 0, 1) - np.exp(-((X - 128) / 46) ** 2 - ((Y - 44) / 34) ** 2) * .5
    c.paint((Y < HY - 8) & (n > .36), '4a5c78 6c8098 98a8b4 d0d8d8', .05 + (n - .36) * 2.6)
    open_sea(c, th, t)
    for i, (y0, x0) in enumerate(((66, 20), (86, 80), (104, 10), (132, 110), (190, 40), (212, 120))):  # luồng gió
        for q in range(70):
            x = (x0 + q + t * W // N) % W
            y = y0 + 4 * math.sin(q * .12 + i)
            if q > 36:  # cuộn lại ở đầu
                a = (q - 36) * .15; x = (x0 + 36 + t * W // N + 5 * math.sin(a)) % W; y = y0 + 4 * math.sin(36 * .12 + i) - 5 + 5 * math.cos(a)
            c.px(x, y, 'fffdf0'); c.px(x, y + 1, 'd8ecf0')
    return c.a


def massif(c, pts, th, seed, v=.55, snow=True, until=H, grass=0.):
    """Khối núi theo đường đỉnh [pts]; [grass]: tỉ lệ sườn núi đã xanh."""
    peak = np.interp(np.arange(W), *zip(*pts)) + ridge(seed, 3, 6, 14)
    n = fbm(seed + 5, 8, 14)
    d = Y - peak
    m = (d >= 0) & (Y < until)
    shade = np.clip(v - slope(peak) * .3, .05, .95)[None, :] * .8 + (n - .5) * .7 - d / 300 + .1
    c.paint(m, th['far'], shade)
    if grass:
        c.paint(m & (n + d / 160 > 1 - grass), th['grass'], shade + .1)
    if snow:
        c.paint(m & (d < 4 + n * 16), th['cloud'], .95 - d / 24)
    return peak


def rests(t):
    """Trang 21: tàu mắc lại trên núi A-ra-rát, các đỉnh núi hiện ra."""
    c = C(); th = CALM; ph = phase(t)
    sky(c, th); clouds(c, th, t, 47, 60)
    massif(c, [(0, 112), (16, 98), (34, 116), (120, 118), (150, 92), (170, 104), (180, 98)], th, 3, until=HY + 4)
    sea(c, th, t)
    for cx, y, hgt, wd in ((26, 148, 16, 20), (160, 150, 20, 24)):  # đỉnh núi vừa ló
        pk = y - hgt * np.clip(1 - np.abs(X - cx) / wd, 0, 1) - (noise(4, 4, 300) - .5) * 5
        c.paint((Y > pk) & (Y < y) & (np.abs(X - cx) < wd), th['far'], .75 - (X - cx) / wd * .4 + (noise(6, 4, 4) - .5) * .3)
        c.paint((np.abs(Y - y) < 1.2) & (np.abs(X - cx) < wd + 2), 'b4dcdc f4fbfa', .5 + np.sin(X * .7 + ph) * .5)
    top = [(0, 250), (14, 226), (30, 192), (46, 176), (134, 176), (152, 194), (168, 222), (180, 250)]
    ark(c.a, 90, 180, 62, tilt=-.035)
    massif(c, top, th, 11, .6, snow=False)
    edge = 206 + 10 * np.abs(np.sin(X * .045 + 1)) + 1.5 * math.sin(ph) + 2 * np.sin(X * .2)
    edge = edge + 13 * np.exp(-((X - 90) / 44) ** 4)
    low = Y > edge
    c.paint(low, th['sea'], .7 - (Y - edge) / 90 + np.sin(X * .2 + Y * .8 - ph) * .14)
    c.paint(np.abs(Y - edge) < 1.5, 'b4dcdc f4fbfa', .5 + np.sin(X * .6 + ph) * .5)
    return c.a


def mountain_ark(c, t, roof=True, door='shut', green=.6):
    """Con tàu trên sườn núi khi đất đã khô."""
    th = DAY
    sky(c, th); clouds(c, th, t, low=52)
    massif(c, [(0, 92), (30, 74), (62, 98), (110, 92), (146, 62), (180, 88)], th, 3, until=150, grass=.15)
    massif(c, [(0, 118), (50, 126), (100, 120), (180, 112)], th, 8, .6, snow=False, until=170, grass=.55)
    hill = 158 + 7 * np.sin(X * .022 + .6) + 2 * np.sin(X * .09)
    k = (Y - hill) / (H - 158)
    c.paint(Y >= hill, th['grass'], .8 - k * .34 + np.sin(X * .035 + Y * .05) * .12 + (fbm(50, 16, 5) - .5) * .55)
    c.paint((Y >= hill) & (fbm(70, 14, 6) > green + .05), th['bare'], .6 + (noise(8, 4, 3) - .5) * .5)
    ark(c.a, 92, 166, 74, door=door, roof=roof, tilt=-.02)
    tuft_line = 164 + 2 * np.sin(X * .2)
    c.paint((Y > tuft_line) & (Y < 172) & (np.abs(X - 92) < 62), th['grass'], .45 + (noise(65, 3, 2) - .5) * .7)
    return th, Y >= hill


def roof_off(t):
    """Trang 26: Nô-ê dỡ mái tàu nhìn ra."""
    c = C(); th, m = mountain_ark(c, t, roof=False, green=.5)
    meadow(c, th, m & (Y > 176), t)
    for i, x in enumerate((72, 84, 96, 108)):  # mọi người ló ra trên boong
        robe, head = CROWD[i]
        body = sprite(TINY[:7], dict(k=INK, h=head, s='eeb07c', r=robe), 8, 7)
        over(c.a, body, x - 3, 101 - nod(t, i))
    for x, y, w_, a in ((30, 190, 34, .16), (150, 196, 30, -.2)):  # tấm mái đã tháo đặt dưới đất
        q = [(x - w_ / 2, y + w_ * a / 2), (x + w_ / 2, y - w_ * a / 2), (x + w_ / 2 - 5, y - 13 - w_ * a / 2), (x - w_ / 2 + 5, y - 13 + w_ * a / 2)]
        c.poly([(p[0] + (1.5 if p[0] > x else -1.5), p[1] + (1.5 if j < 2 else -1.5)) for j, p in enumerate(q)], INK, 0.)
        c.poly(q, ROOF, .8 - (np.floor(Y) % 4 == 0) * .3)
    birds(c, t, [(34, 62, 0, 0, False, False), (56, 52, 0, 3, False, False)])
    bush(c, th, 14, 230, 16, 10, 40, 'fbd65a'); tree(c, th, 166, 226, 14, 21, t)
    return c.a


def leaving(t):
    """Trang 28: cả nhà và muông thú ra khỏi tàu."""
    c = C(); th, m = mountain_ark(c, t, roof=False, door='open')
    meadow(c, th, m & (Y > 172), t)
    ramp_way(c, 92, 160, 92, 180)
    birds(c, t, [(36, 44, 0, 0, True, True), (60, 62, 1, 3, True, False), (138, 40, 2, 5, False, True), (118, 60, 3, 2, False, False), (76, 36, 3, 6, True, False)])
    for i, (x, y) in enumerate(((88, 176), (97, 178), (80, 190), (89, 193), (98, 192), (107, 190), (84, 204), (100, 205))):
        tiny(c, x, y, *CROWD[7 - i])
    small(c, 'giraffe', 64, 192, t, True); small(c, 'giraffe', 50, 196, t, True)
    small(c, 'deer', 124, 188, t); small(c, 'deer', 140, 192, t)
    elephant(nod(t, 0), True).on(c, 148, 220); cow(nod(t, 3), True).on(c, 36, 218, True); cow(nod(t, 1), True).on(c, 60, 226, True)
    lion(nod(t, 2), True).on(c, 116, 226); ewe(nod(t, 4)).on(c, 22, 236, True)
    rabbit(nod(t, 5)).on(c, 90, 234); rabbit(nod(t, 2)).on(c, 78, 238, True); tortoise(nod(t, 6)).on(c, 146, 238)
    return c.a


def seasons(t):
    """Trang 31: gieo và gặt, nóng và lạnh, hè và đông, ngày và đêm."""
    ph = phase(t)
    parts = []
    spring = dict(DAY, sky='86b4dc a8c8e0 cadce0 ecdfc8 fae4b4', leaf='c86a90 e890ac f4b0c4 fcd0dc fff0f4')
    autumn = dict(THEMES['dusk'], sky='7a62a0 b877a0 e8957e f8bc78 fce0a0', grass='9c6c28 c08c34 dcb048 f0d068 fce898', leaf='8a3420 b04c28 d87030 f09c40 fcc860',
                  hills='8a6a78 a8807c c89c80 e0b888')
    winter = dict(THEMES['night'], grass='7488b0 94a8c8 b4c8dc d4e4ee f4faff', leaf='7c94b4 a0b8d0 c4d8e6 e4f0f6 ffffff', hills='3a4a78 5a6c98 8498bc b4c8dc')
    for k, th in enumerate((spring, DAY, autumn, winter)):
        c = C(); x0 = 24 + k * 44
        meadow_view(c, th, t, False)
        if k < 2:
            clouds(c, th, t, low=54)
        if k == 1:
            glow(c, x0 + 2, 46, 30, 'c4e2e8 e8ecc8 fbe8a0'); c.paint(np.hypot(X - x0 - 2, Y - 46) < 12, 'f8a83c fcc850 ffe680 fffbd8', 1.05 - np.hypot(X - x0 + 1, Y - 43) / 17)
        if k == 3:
            r = np.random.RandomState(2)
            for i in range(60):
                if (i + t) % 8:
                    c.px(r.randint(130, 180), r.randint(2, 84), 'fff6dc')
            glow(c, x0, 42, 22, '2c4282 4a64a2 8494c4')
            c.paint(np.hypot(X - x0, Y - 42) < 9, 'b8c0d8 f4f0dc fffdf0', .95 - (X - x0) / 24)
        if k == 0:  # luống đất mới gieo
            f = (Y > 176) & (np.sin(np.maximum(Y - 176, 0) ** .9 * .75) > -.1)
            c.paint(f, DAY['bare'], .5 - (Y - 170) / 200 + (noise(8, 4, 3) - .5) * .4)
            for y in range(180, 238, 9):
                for x in range(2, 50, 7):
                    c.px(x, y, '4c9246'); c.px(x - 1, y - 1, '93c456'); c.px(x + 1, y - 1, '93c456')
        if k == 1:
            meadow(c, th, Y > 160, t)
        if k == 2:  # lúa chín
            r = np.random.RandomState(8)
            for i in range(420):
                y = 176 + i * 64 / 420; x = r.uniform(86, 138); s = .8 * math.sin(ph + x * .2)
                c.line([(x, y + 4), (x + s, y - 9)], 'b07c28'); c.line([(x + s, y - 9), (x + s + 1, y - 13)], 'fce898' if i % 2 else 'f0b840', 2)
        tree(c, th, x0, 172, 15, 40 + k, t, {1: 'e0483c ff9a70'}.get(k))
        if k == 3:
            r = np.random.RandomState(5)
            for i in range(70):  # tuyết rơi
                x, y = r.randint(130, 180), (r.randint(0, 240) + t * 30) % 240
                c.px(x + 1.5 * math.sin(y * .1), y, 'ffffff')
        parts.append(c.a)
    out = parts[0].copy()
    for k in (1, 2, 3):
        edge = 2 + k * 44 + 3 * np.sin(Y * .05 + k * 2)
        out[X >= edge] = parts[k][X >= edge]
        d = np.abs(X - edge)
        out[(d < 5) & (BAY < .75 - d / 7)] = hx('fff8dc')[0]
    c = C(); c.a = out
    rays(c, t, 90, reach=170, power=.5)
    return c.a


BOW = 'd8485c f08048 fcd458 68c070 4aa4dc 5468c4 9058b8'


def rainbow(c, t, cx=90, cy=146, rad=92, mask=None, strength=.72):
    d = np.hypot(X - cx, (Y - cy) * 1.05)
    cols = hx(BOW); wide = 3.
    k = np.floor((rad - d) / wide).astype(int)
    m = (k >= 0) & (k < 7) & (Y < (cy if mask is None else H))
    if mask is not None:
        m &= mask
    s = strength + .06 * math.sin(phase(t))
    q = np.array(cols, float)[np.clip(k, 0, 6)]
    c.a[m] = np.round(c.a[m] + (q[m] - c.a[m]) * s)
    for r0, colour in ((rad + .8, 'fffdf0'), (rad - 21.5, 'f4ecf4')):
        e = (np.abs(d - r0) < 1) & (Y < cy) & (BAY < .5)
        if mask is not None:
            e &= mask
        c.a[e] = hx(colour)[0]


AFTER = dict(DAY, sky='5c8cbc 80b0d4 a8cfe0 cfe4e4 f4f0d4', cloud='8c9cb4 bcc8d4 f4f4f0')


def covenant_view(c, t, bow=True, dark=False, wide=False):
    """Đồng cỏ mới, tàu trên núi xa, cầu vồng bắc ngang trời."""
    th = AFTER
    sky(c, th)
    if dark:
        heavy_clouds(c, dict(th, cloud='5a6c88 7c8ca4 a8b4c0 dce0e0'), t, 50)
    else:
        clouds(c, th, t, 47, 50)
    if bow:
        rainbow(c, t, 90, 142, 98 if wide else 88, mask=Y < 130)
    massif(c, [(0, 110), (26, 92), (52, 112), (120, 114), (150, 88), (180, 106)], th, 3, until=HY + 12, grass=.3)
    k = (Y - HY) / (H - HY)
    line = 124 + 4 * np.sin(X * .03 + 2)
    m = Y >= line
    c.paint(m, th['grass'], .8 - k * .36 + np.sin(X * .035 + Y * .05) * .12 + (fbm(50, 16, 5) - .5) * .55)
    return th, m


def company(c, t, y):
    """Cả nhà quỳ nhìn lên trời, quay lưng về phía người xem."""
    order = ('shem_wife', 'shem', 'noah_wife', 'noah', 'japheth', 'japheth_wife', 'ham', 'ham_wife')
    for i, who in enumerate(order):
        x = 27 + i * 18
        a = KNEELERS[who][1 if (t + i * 3) % 8 < 4 else 0].copy(); a[a[..., 3] < 255] = 0
        over(c.a, a, x - 11, y - 24 + (i % 2) * 5)


KNEELERS = {'noah': kneeling(NOAH), **{k: kneeling(p, veil=f is VEIL) for k, (p, f) in FAMILY.items()}}


def promise(t):
    """Trang 35: trời quang, nước yên, đất bình an."""
    c = C(); th = AFTER; ph = phase(t)
    sky(c, th); clouds(c, th, t, 47, 50); sea(c, th, t)
    m = land(c, th, t, True); meadow(c, th, m, t)
    ark(c.a, 142, 133, 26, door=None, roof=False)
    for x, y, s, q in ((112, 134, 6, 1), (172, 150, 10, 3), (160, 142, 7, 2), (106, 148, 7, 4)):
        tree(c, th, x, y, s, q, t)
    birds(c, t, [(40, 70, 0, 0, False, True), (62, 84, 0, 4, False, False)])
    deer(nod(t, 1), True).on(c, 120, 186); ewe(nod(t, 4)).on(c, 144, 204, True); rabbit(nod(t, 5)).on(c, 98, 214)
    a = people(NOAH)[nod(t, 2)].copy(); a[a[..., 3] < 255] = 0
    over(c.a, a, 60, 196)
    a = people(*FAMILY['noah_wife'])[nod(t, 5)].copy(); a[a[..., 3] < 255] = 0
    over(c.a, a, 42, 200)
    rays(c, t, 76, reach=235)
    return c.a


def sign(t):
    """Trang 36: cầu vồng hiện ra trước mặt cả nhà."""
    c = C(); th, m = covenant_view(c, t)
    ark(c.a, 128, 126, 26, door=None, roof=False, tilt=.02)
    for x, y, s, q in ((10, 136, 9, 1), (26, 132, 7, 2), (172, 138, 9, 3)):
        tree(c, th, x, y, s, q, t)
    meadow(c, th, m & (Y > 140), t)
    small(c, 'giraffe', 20, 176, t, walk=False); small(c, 'elephant', 152, 176, t, True, False)
    small(c, 'deer', 46, 170, t, walk=False); small(c, 'lion', 124, 172, t, True, False)
    company(c, t, 214)
    rays(c, t, 90, reach=215, power=.5)
    return c.a


def remember(t):
    """Trang 37: mây kéo đến, cầu vồng sáng giữa mây."""
    c = C(); th = CALM; ph = phase(t)
    sky(c, th, 180)
    heavy_clouds(c, dict(th, cloud='3c4c6c 586a88 8494ac b8c4cc'), t, 92, 52)
    glow(c, 40, 92, 60, 'a4c8d8 d8e4d4 f8ecc0', 1.2)
    rainbow(c, t, 96, 176, 112, mask=Y < 168, strength=.8)
    puffs = ((18, 158, 20), (40, 166, 15), (0, 166, 18), (170, 156, 20), (152, 166, 15), (186, 168, 18))
    for x, y, q in puffs:
        x += 1.5 * math.sin(ph + x)
        c.paint(((X - x) / (q * 1.3)) ** 2 + ((Y - y) / q) ** 2 <= 1, '98a8bc c4d0d8 ecf0f0 fffef8', .6 - (Y - y) / q * .45 - (X - x) / q * .1)
    line = 172 + 5 * np.sin(X * .04 + 1)
    c.paint(Y >= line, DAY['grass'], .8 - (Y - line) / 130 + (fbm(50, 16, 5) - .5) * .55)
    for x, y, s, q in ((14, 186, 10, 1), (34, 182, 8, 2), (150, 182, 8, 3), (168, 188, 11, 4), (90, 180, 6, 5)):
        tree(c, DAY, x, y, s, q, t)
    meadow(c, DAY, Y > 184, t)
    small(c, 'giraffe', 58, 212, t, walk=False); small(c, 'giraffe', 74, 216, t, True, False)
    small(c, 'deer', 112, 210, t, walk=False); small(c, 'deer', 130, 214, t, True, False)
    rays(c, t, 60, reach=215, power=.55)
    return c.a


def covenant(t):
    """Trang 38: cầu vồng trọn vẹn trên đất mới, muôn loài bình an."""
    c = C(); th, m = covenant_view(c, t, wide=True)
    ark(c.a, 90, 126, 30, door=None, roof=False)
    for x, y, s, q in ((8, 140, 11, 1), (26, 134, 8, 2), (172, 142, 11, 3), (154, 134, 8, 4)):
        tree(c, th, x, y, s, q, t)
    meadow(c, th, m & (Y > 140), t)
    birds(c, t, [(74, 92, 0, 0, False, True), (108, 84, 0, 4, True, False), (40, 40, 2, 2, False, False)])
    elephant(nod(t, 0), True).on(c, 146, 192, True); deer(nod(t, 1), True).on(c, 26, 188)
    small(c, 'giraffe', 54, 178, t, walk=False); small(c, 'cow', 108, 172, t, True, False)
    company(c, t, 210)
    small(c, 'lion', 126, 236, t, True, False); ewe(nod(t, 4)).on(c, 40, 238); rabbit(nod(t, 5)).on(c, 88, 238)
    return c.a


def noah_cover():
    """Bìa 48×48: con tàu trên sóng dưới cầu vồng."""
    a = np.zeros((48, 48, 3), np.uint8)
    for y in range(48):
        a[y] = hx(['7ab6da', '98c9e2', 'b8dae6', 'd8e6dc'][min(3, y // 9)])[0]
    y, x = np.mgrid[0:48, 0:48].astype(float)
    k = np.floor((23.5 - np.hypot(x - 23.5, y - 27)) / 1.5).astype(int)
    for i, colour in enumerate(BOW.split()[:6]):
        a[(k == i) & (y < 34)] = hx(colour)[0]
    ark(a, 23.5, 39, 19, door=None)
    surf = 36 + 1.3 * np.sin(x * .5)
    ramp = hx('8fd0e0 63b4d2 4a9cc4 3a86b4 2f6f9f')
    for j in range(48):
        for i in range(48):
            if j >= surf[j, i]:
                v = (j - surf[j, i]) / 12 * 4 + (B[j % 4, i % 4] - .5) * .9 + math.sin(i * .7 + j * 1.3) * .5
                a[j, i] = ramp[int(np.clip(round(v), 0, 4))]
            if abs(j - surf[j, i]) < .8:
                a[j, i] = hx('f4fbfa')[0]
    return a


PAGES = {'noah_warning': warning, 'noah_building': building, 'noah_boarding': boarding, 'noah_rain': first_rain, 'noah_afloat': afloat,
         'noah_covered': covered, 'noah_wind': wind_blows, 'noah_ararat': rests, 'noah_roof_off': roof_off, 'noah_leaving': leaving,
         'noah_seasons': seasons, 'noah_promise': promise, 'noah_rainbow_sign': sign, 'noah_rainbow_clouds': remember, 'noah_rainbow': covenant}

if __name__ == '__main__':
    for name, draw in PAGES.items():
        save(f'panoramas/{name}', [draw(t) for t in range(N)])
    save('characters/noah', people(NOAH))
    for who, (colours, face) in {**FAMILY, **TOWN}.items():
        save(f'characters/{who}', people(colours, face))
    for who in ('noah', *FAMILY):
        save(f'characters/kneeling_{who}', KNEELERS[who])
    for name, frames in SMALL.items():
        save(f'characters/{name}', frames)
    save('props/divine_light_tall', [divine_light(t, 104) for t in range(N)])  # cho cảnh có người đứng thấp
    save('characters/raven', [small_bird(t, RAVEN) for t in range(N)])
    save('characters/dove', [small_bird(t, DOVE) for t in range(N)])
    save('characters/dove_olive', [small_bird(t, DOVE, True) for t in range(N)])
    save('props/logs', [logs()])
    save('props/pitch_pot', [pitch_pot(t) for t in range(N)])
    save('props/ark_vision', [ark_vision(t) for t in range(N)])
    save('props/altar', [altar(t) for t in range(N)])
    save('props/stall_rail', [stall_rail()])
    save('backgrounds/old_town', [town()])
    save('backgrounds/noah_field', [field()])
    save('backgrounds/ark_side_open', [ark_side(True)])
    save('backgrounds/ark_side_shut', [ark_side(False)])
    save('backgrounds/ark_inside', [ark_inside()])
    for kind in ('sea', 'dusk', 'green'):
        save(f'backgrounds/ark_window_{kind}', [ark_window(kind)])
    save('backgrounds/new_land', [new_land()])
    save('covers/noah_ark', [noah_cover()])
