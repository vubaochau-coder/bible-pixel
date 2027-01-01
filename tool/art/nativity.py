"""Tranh cho truyện "Chúa Giáng Sinh".

Chạy từ thư mục gốc của dự án: python3 tool/art/nativity.py
Cần numpy và pillow. Dáng người lấy từ red_sea.py; cảnh nhìn xa dùng lại bầu trời và cây cỏ của creation.py.

Lu-ca không nhắc hang đá, bò và lừa: chúng chỉ có trong tranh. Không vẽ ngôi sao lạ, vì đó là chuyện của Mát-thêu.
"""
from creation import *  # noqa: F403  đặt khung vẽ 180×240
from adam_eve import EVE
from red_sea import CHILD_COLOURS, HORSE, LEGS, VEIL, child, figure, kneeling, over, palette, people, put, shadow, staff, stroke
import red_sea

# ---------- Nhân vật chibi ----------
JOSEPH = palette('efe0bc', '7a4630', '6b4230', '7a4630', 'd0a24c')
MARY = palette('5f9ad6', 'f4e0a0', INK, '3f6fb4', 'f6ece0', 'f4bc8a')
ELDER = palette('a8a294', '5a3a2c', 'd8d2cc', '6f5a48', '7f9468')
SHEPHERD = palette('cf7f56', 'f0d080', '4a2c22', '8a6a44', 'dcb878')
BOY = dict(CHILD_COLOURS, h='3a2420', m='8cb070', r='5a3a2c')
ROMAN = palette('b8c0cc', 'c2413f', INK, 'b03038', 'f2ead6', 'd89c6c')
HELMET = {0: '....rrrrrrr.....', 1: '...kwwwwwwwk....', 7: '.kwwsssssssk....', 8: '.kkkkssssssk....', 9: '..kkkssssskkk...',
          10: '..kuummmmkmssk..', 11: '.kuuummmkmmssk..', 12: '.kuuummmkmmkk...'}


def crook(frames, hand='eeb07c'):
    """Người chăn chiên chống gậy móc; chỉ cho hai khung đứng yên."""
    for a in frames[:2]:
        staff(a, (19, 4), (19, 21))
        for p, q in (((19, 4), (20, 2)), ((20, 2), (22, 3))):
            stroke(a, (p[0], p[1] - 1), (q[0], q[1] - 1), INK)
            stroke(a, p, q, 'c98046')
        put(a, 23, 3, INK); put(a, 22, 4, INK)
        for x in (17, 18, 19):
            put(a, x, 12, hand); put(a, x, 13, hand)
        for x, y in ((20, 12), (20, 13), (18, 11), (19, 11), (18, 14), (19, 14)):
            put(a, x, y, INK)
    return frames


def nimbus(a, cx, cy, rad):
    """Vòng thánh: một vành vàng tròn sau đầu, bên trong rỗng. Chỉ vẽ vào chỗ còn trống của khung, nên luôn nằm sau nhân vật."""
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(float)
    d = np.hypot(x - cx, y - cy); free = a[..., 3] < 255
    for m, colour in ((np.abs(d - rad - 1) <= .5, '9a6420'), (np.abs(d - rad) <= .5, 'ffd84a')):
        a[m & free] = (*hx(colour)[0], 255)
    return a


def herald():
    """Sứ giả La Mã đọc chiếu chỉ."""
    frames = []
    for a in people(ROMAN, HELMET)[:2]:
        for y in range(8, 19):
            for x in range(14, 23):
                edge = y in (8, 18) or x in (14, 22)
                put(a, x, y, INK if edge else 'd8b878' if y in (9, 17) else 'fff4d8')
        for y in (11, 13, 15):
            stroke(a, (16, y), (20 - (y == 15) * 2, y), '8a6a50')
        for y in (13, 14):
            put(a, 14, y, 'd89c6c'); put(a, 13, y, 'd89c6c'); put(a, 15, y, INK)
        frames.append(a)
    return frames


SKIRT = ['.kuuummmmmmkkk..', 'kuuuummmmmmmmmk.', 'kuuummmmmmmmmmmk', '.kkkkkkkkkkkkkk.']


def mary_kneeling():
    """0-1 nhìn Hài Nhi, 2-3 nhắm mắt suy nghĩ, tay đặt lên ngực."""
    frames = []
    for shut in (False, True):
        for bob in (0, 1):
            rows = red_sea.MOSES[:14]
            for i, row in VEIL.items():
                rows[i] = row
            if shut:
                rows[5] = rows[5][:4] + rows[5][4:].replace('sskssk', 'ssssss'); rows[6] = '.kwwskksskksk...'
                rows[9:13] = ['.kwwwwssswkk....', '.kwwwkkksmmmk...', '.kwwwmmkssmmk...', '.kwwwwmmkkmmk...']
            if bob:
                rows = ['.' * 16] + rows[:7] + rows[8:]
            a = np.zeros((24, 24, 4), np.uint8)
            shadow(a, 11, 9, 2)
            over(a, sprite(rows + SKIRT, MARY, 24, 24, 4, 4), 0, 0)
            frames.append(nimbus(np.pad(a, ((8, 0), (0, 0), (0, 0))), 10.5, 15.5 + bob, 7.5))  # khung cao 32 để đủ chỗ cho vòng thánh
    return frames


DONKEY = dict(k=INK, h='9a8c90', e='5c5058', r='c2413f')
EARS = ['............kk.kk.....', '...........kehkehk....', '...........kehkehk....', '............khhhhhkk..', '...........kehhhkhhhk.',
        '...........kehhhhhddk.', '..........kehhhhkkkk..']


def donkey_rows(leg):
    return EARS + HORSE[6:] + list(LEGS[leg])


def donkey(t):
    """Con lừa đứng, tai ve vẩy; khung 2-3 đang bước đi."""
    a = np.zeros((24, 24, 4), np.uint8)
    shadow(a, 10, 9, 1.8)
    rows = [r.replace('r', 'h') for r in donkey_rows((0, 0, 1, 2)[t])]
    over(a, sprite(rows, {**DONKEY, 'd': 'd8ccc4'}, 24, 24, 1, 6 + t % 2), 0, 0)
    if t % 2:
        a[22:] = 0
    return a


# Ngồi nghiêng trên lưng lừa: vạt áo phủ qua sườn lừa, hai chân buông phía trước.
SEATED = ['.kuummmmmmmkk...', '.kuummmmmmmmmk..', '.kuuummmmmmmmmk.', '..kuummmmmmmmmk.', '..kkkkmmmmmmmmk.', '.....kmmmmmmmmk.',
          '.....kmmmmmmmmk.', '......kmmmmmmmk.', '......kkkkkkkkk.', '.......ksk.ksk..', '.......kkk.kkk..']


def mary_donkey(t, riding=True):
    """Bà Ma-ri-a cưỡi lừa, 48×48; [riding] là False thì chỉ có con lừa. Lừa đủ dài để lộ đầu, cổ, mông hai bên người ngồi."""
    a = np.zeros((48, 48, 4), np.uint8)
    shadow(a, 21, 18, 2.4, 45)
    lift = t % 2
    s = Stamp(48, 48); g = '6e6268 90848a b0a4a8'
    swing = (0, 2, 0, -2)[t]
    for x, k, d in ((13, '6e6268', -swing), (29, '6e6268', swing), (9, '90848a', swing), (25, '90848a', -swing)):  # chân
        s.line([(x, 33 - lift), (x, 37 - lift), (x + d, 43)], k, 3); s.line([(x + d - 1, 44), (x + d + 1, 44)], '4a3e46')
    s.line([(7, 30 - lift), (5, 33 - lift), (5, 37 - lift)], '6e6268', 2); s.dot(5, 38 - lift, '4a3e46')
    s.oval(19, 32 - lift, 12.5, 4.4, g)
    s.poly([(26, 34 - lift), (25, 29 - lift), (33, 23 - lift), (38, 25 - lift), (33, 32 - lift)], g, .6)
    s.line([(26, 28 - lift), (33, 22 - lift)], '4a3e46', 2)  # bờm
    s.line([(33, 22 - lift), (31, 16 - lift)], '90848a', 2); s.line([(37, 21 - lift), (37, 15 - lift)], 'b0a4a8', 2)  # tai
    s.oval(38, 25 - lift, 5, 3.6, g); s.oval(43, 27 - lift, 2.6, 2.4, 'd8ccc4 ece4dc')
    s.poly([(9, 28 - lift), (25, 28 - lift), (25, 33 - lift), (9, 33 - lift)], 'a83238 c8484a', .7)  # tấm phủ lưng
    s.line([(9, 33 - lift), (25, 33 - lift)], 'f0c860')
    s.outline()
    s.dot(39, 23 - lift, INK); s.dot(39, 24 - lift, INK); s.dot(44, 26 - lift, INK)
    s.line([(41, 23 - lift), (40, 28 - lift)], 'c2413f'); s.line([(40, 28 - lift), (24, 26 - lift)], 'c2413f')  # dây cương
    over(a, s.a, 0, 0)
    if not riding:
        return a
    rider = red_sea.MOSES[:14]
    for i, row in VEIL.items():
        rider[i] = row
    over(a, sprite(rider + SEATED, MARY, 48, 48), 8, 15 - lift)
    return nimbus(a, 14.5, 18.5 - lift, 7.5)


# ---------- Máng cỏ, bò, đống lửa ----------
def manger(t):
    """Máng cỏ với Hài Nhi quấn tã, ánh sáng dịu toả ra."""
    a = np.zeros((32, 40, 4), np.uint8)
    y, x = np.mgrid[0:32, 0:40].astype(float)
    d = np.hypot((x - 19.5) / 1.25, y - 14) + .6 * math.sin(phase(t))
    bay = np.tile(B, (8, 10))
    for rad, alpha in ((16, 70), (12.5, 90)):
        a[(d < rad) & (bay < (rad - d) / rad * 1.6)] = (*hx('ffe9a0')[0], alpha)
    s = Stamp(40, 32)
    s.line([(9, 21), (13, 30)], '6e4634', 3); s.line([(30, 21), (26, 30)], '6e4634', 3)
    s.poly([(6, 17), (33, 17), (29, 26), (10, 26)], '7e5034 a06c42 c08a54', .6)
    s.line([(8, 20), (31, 20)], 'c89660'); s.line([(9, 23), (30, 23)], '6e4634')
    r = np.random.RandomState(3)
    for i in range(34):  # cỏ khô
        px = r.uniform(5, 34)
        s.line([(px, 18), (px + r.uniform(-3, 3), 18 - r.uniform(1, 5))], ('d8a840', 'f4d468', 'fff0a0')[i % 3])
    b = Stamp(40, 32)
    b.oval(23, 13.5, 8, 4, 'c8cce0 f0f0f8 ffffff')
    b.oval(13, 12, 4.4, 4.4, 'e8a47c fcc8a0 ffdcb8')
    b.outline()
    for px in (19, 23, 27):  # dải tã quấn
        b.line([(px, 10), (px - 2, 17)], 'a8b0d0')
    # Nằm ngửa, đỉnh đầu về bên trái: tóc ở mép trái, hai mắt xếp dọc, miệng về phía thân.
    b.line([(9, 10), (9, 14)], '7a4a30'); b.line([(10, 9), (10, 15)], '7a4a30'); b.dot(11, 12, '7a4a30')
    for py in (10, 14):
        b.dot(13, py, INK)
    b.dot(15, 12, 'c8605c')
    s.outline()
    over(a, s.a, 0, 0); over(nimbus(a, 11.5, 10.5, 6.5), b.a, 0, 0)
    for i in range(12):  # cọng cỏ trước mặt
        px = 8 + i * 2
        stroke(a, (px, 18), (px + (i % 3) - 1, 16), ('f4d468', 'd8a840')[i % 2])
    return a


def ox(t):
    """Con bò nằm nghỉ, nhìn sang phải."""
    s = Stamp(32, 24); n = t // 4
    s.oval(13, 15, 12, 7, '6a3c28 8e5636 ae7448')
    s.poly([(4, 19), (22, 19), (24, 22), (6, 22)], '6a3c28 8e5636', .5)
    s.line([(18, 6 + n), (16, 3 + n)], 'fff0c8', 2); s.line([(27, 6 + n), (29, 3 + n)], 'fff0c8', 2)
    s.oval(22.5, 10 + n, 6, 5.5, '8e5636 ae7448 c88c58')
    s.oval(24, 13 + n, 4.5, 2.8, 'e8b8a0 f8d8c4')
    s.outline()
    for x in (21, 26):
        s.dot(x, 9 + n, INK)
    s.dot(23, 13 + n, INK); s.dot(26, 13 + n, INK)
    a = np.zeros((24, 32, 4), np.uint8); shadow(a, 14, 14, 2); over(a, s.a, 0, 0)
    return a


def campfire(t):
    a = np.zeros((24, 24, 4), np.uint8); ph = phase(t)
    disc(a, 11.5, 20, 10, 3.2, '6a5a4c')
    for i, x in enumerate((3, 7, 12, 17, 20)):
        disc(a, x, 21 - (i in (0, 4)), 2.2, 1.6, INK); disc(a, x, 20.6 - (i in (0, 4)), 1.5, 1, '9a94a8')
    for p, q in (((5, 19), (17, 15)), ((6, 15), (18, 19))):
        stroke(a, (p[0], p[1] + 1), (q[0], q[1] + 1), INK); stroke(a, p, q, '8a5634')
    for y in range(3, 19):
        u = (19 - y) / 16
        for x in range(24):
            w = 5.4 * math.sin(min(1, u * 1.15 + .25) * math.pi * .86) * (1 + .12 * math.sin(ph + y))
            v = 1 - abs(x - 11.5 - 1.6 * u * math.sin(ph + u * 5)) / max(w, .1)
            if v > 0:
                put(a, x, y, ('e8522f', 'f89a37', 'fdcc55', 'fff4b0')[int(min(3, v * (1.25 - u * .6) * 4))])
    return a


# ---------- Thiên thần chibi ----------
ANGEL_ROWS = EVE[:9] + '''.khhhhmmmkkk....
.khjhmmmmmksk...
..khmmmmmmkssk..
...kmmmmmmksk...
...krrrrrrkk....
...kmmnmmmk.....
...kmmnmmmk.....
..kmmnmmnmmk....
..kmmnmmnmmk....
..kmnmmmnmmmk...
..kkkkkkkkkkk...'''.split()
ANGEL = dict(k='5a4a6a', h='e8b040', j='fce088', s='fcd0a4', m='fffdf4', n='d8d8ee', r='f0b840')
RAISED = '''.kkk.
.kssk
.kssk
.kmmk
.kmmk
kmmk.
kmmk.
mmk..'''.split()


def angel(t, pose=None):
    """Thiên thần hiện đến, cánh đập nhẹ, chân không chạm đất: điểm neo là bóng trên cỏ, thấp hơn chân 24 pixel."""
    a = np.zeros((64, 48, 4), np.uint8); shadow(a, 23.5, 8, 2, 61); f = round(1.6 * math.sin(phase(t))); bob = int(t % 8 > 3)
    s = Stamp(48, 40)
    for side in (-1, 1):
        x = lambda q: 23.5 + side * q
        for n, (tx, ty) in enumerate(((16, 30), (21, 23), (22, 14), (17, 6))):
            s.poly([(x(2), 20), (x(5), 14), (x(tx), ty + f), (x(tx - 3), ty + 5 + f), (x(4), 24)], 'b8c4e4 dce4f6 ffffff', .2 + n * .25)
            s.line([(x(5), 19), (x(tx - 1), ty + 4 + f)], 'a0b0d8')
    s.outline('5a4a6a')
    over(a, s.a, 0, 0)
    rows = ANGEL_ROWS[:]
    if pose == 'point':
        for i, arm in ((9, 'kkkkk.'), (10, 'mmssk.'), (11, 'mmssk.'), (12, 'kkkkk.')):
            rows[i] = rows[i][:10] + arm
    if pose == 'raise':
        for i in range(9, 13):
            rows[i] = rows[i][:9] + 'mk.....'
    over(a, sprite(rows, ANGEL, 48, 40, 16, 12 + bob), 0, 0)
    if pose == 'raise':
        over(a, sprite(RAISED, ANGEL, 48, 40, 27, 15 + bob), 0, 0)
    for x in range(18, 30):  # vầng hào quang
        for y, k in ((9, 'fff6b0'), (11, 'f8d040')):
            if y == 9 and not 19 < x < 28:
                continue
            put(a, x, y + bob, k)
    put(a, 18, 10 + bob, 'fce070'); put(a, 29, 10 + bob, 'fce070'); put(a, 19, 9 + bob, 'fce070'); put(a, 28, 9 + bob, 'fce070')
    return a


def glory(t):
    """Vinh quang chiếu toả quanh thiên thần, đặt chồng lên cánh đồng đêm, 88×96."""
    h, w = 96, 88
    a = np.zeros((h, w, 4), np.uint8)
    y, x = np.mgrid[0:h, 0:w].astype(float)
    d = np.hypot(x - 43.5, (y - 40) * .94); ang = np.arctan2(y - 40, x - 43.5)
    beam = .10 * np.sin(ang * 12 + .5 * math.sin(phase(t))) + .05 * np.sin(ang * 7 + 2)
    v = np.clip(1.05 - d / (45 + 1.2 * math.sin(phase(t))) + beam * np.clip(d / 20, 0, 1), 0, 1)
    bay = np.tile(B, (h // 4, w // 4))
    a[..., :3] = hx('ffe08c')[0]
    a[v > .6, :3] = hx('fff4c0')[0]
    a[..., 3] = np.floor(v * 4 + bay * .95) / 4 * 205
    return a


# ---------- Nền chibi ----------
TOWNS = {
    'day': dict(sky='7ab6da 98c9e2 b8dae6', hill='a8b070', hill2='8c9a5c', ground='dcb878', specks=('c89f60', 'ecd09a'),
                wall='f0dcb4', side='c8a878', roof='fff0d0', line='b08a5c', door='6e4634', glass='4a3a4a', stone='a89478'),
    'dusk': dict(sky='4a4a8a 8a68a4 e09484', hill='6a5a80', hill2='54486e', ground='a07c7c', specks=('8c6a70', 'b8928a'),
                 wall='c8a098', side='94707c', roof='e4bca8', line='7c5c6c', door='4a2f3e', glass='fcd468', stone='7c6878'),
}


def ground(a, top, base, specks, seed, count=190):
    a[top:] = hx(base)[0]
    r = np.random.RandomState(seed)
    for i in range(count):
        x, y = r.randint(0, 88), r.randint(top + 1, 120)
        a[y, x:x + 2] = hx(specks[i % 2])[0]


def house(a, p, x, y, w, h, door=None, windows=(), lit=True):
    """Nhà mái bằng; (x, y) là góc dưới bên trái."""
    if x < 0:  # nhà bị mép tranh cắt bên trái: vẽ trên nền rộng hơn rồi cắt lại
        wide = np.concatenate([a[:, :1].repeat(-x, axis=1), a], axis=1)
        house(wide, p, 0, y, w, h, door, windows, lit)
        a[:] = wide[:, -x:]
        return
    k = hx(INK)[0]
    a[y - h - 5:y, x:x + w] = k
    a[y - h - 4:y - h, x + 1:x + w - 1] = hx(p['roof'])[0]
    a[y - h:y - 1, x + 1:x + w - 1] = hx(p['wall'])[0]
    a[y - h:y - 1, x + w - 4:x + w - 1] = hx(p['side'])[0]
    a[y - h, x + 1:x + w - 1] = hx(p['line'])[0]
    r = np.random.RandomState(x + y)
    for _ in range(w * h // 40):  # gạch lộ ra
        bx, by = x + r.randint(2, w - 6), y - r.randint(3, h - 2)
        a[by, bx:bx + 3] = hx(p['line'])[0]
    if door is not None:
        a[y - 15:y, x + door:x + door + 9] = k
        a[y - 14:y, x + door + 1:x + door + 8] = hx(p['door'])[0]
        a[y - 7, x + door + 6] = hx('f0c060')[0]
    for wx in windows:
        a[y - h + 5:y - h + 11, x + wx:x + wx + 6] = k
        a[y - h + 6:y - h + 10, x + wx + 1:x + wx + 5] = hx(p['glass'] if lit else p['door'])[0]


def town_sky(a, p, horizon):
    c = hx(p['sky'])
    for y in range(horizon):
        for x in range(90):
            a[y, x] = c[int(np.clip(y / horizon * 2.6 + B[y % 4, x % 4] - .5, 0, 2.99))]


def small_rock(a, x, y, dark='5f4a50', mid='94808a', light='c4b4b4', base='b08a50'):
    disc(a, x, y + 2, 6, 3, base); disc(a, x, y, 5.5, 4.2, dark)
    disc(a, x - .5, y - .8, 4.4, 3.1, mid); disc(a, x - 1.5, y - 1.8, 2, 1.2, light)


def city():
    """Quảng trường có cột đá, nơi đọc chiếu chỉ."""
    a = np.zeros((120, 90, 3), np.uint8); p = TOWNS['day']
    town_sky(a, p, 30); ground(a, 30, p['ground'], p['specks'], 4)
    house(a, p, -4, 44, 30, 26, None, (7, 17)); house(a, p, 66, 46, 30, 28, None, (5, 14))
    k = hx(INK)[0]  # đền có cột
    for y in range(6, 15):
        half = (y - 5) * 2.6
        for x in range(90):
            if abs(x - 45.5) <= half:
                a[y, x] = k if abs(x - 45.5) > half - 2.6 else hx('f4e8d4')[0]
    a[14:18, 20:72] = k; a[15:17, 21:71] = hx('fff6e4')[0]
    a[18:42, 23:69] = hx('8a6a68')[0]
    for x in range(23, 68, 11):
        a[18:42, x - 1:x + 6] = k; a[18:42, x:x + 5] = hx('fff6e4')[0]; a[18:42, x + 3:x + 5] = hx('d4c4b4')[0]
    for i in range(3):
        a[41 + i * 3:45 + i * 3, 19 - i * 2:73 + i * 2] = k
        a[42 + i * 3:44 + i * 3, 20 - i * 2:72 + i * 2] = hx(('f4e8d4', 'e4d4bc', 'd4c0a4')[i])[0]
    for y in range(54, 120, 9):  # đá lát
        for x in range((y // 9 % 2) * 8, 90, 16):
            a[y, x:x + 12] = hx('c8a468')[0]; a[y:y + 5, x] = hx('c8a468')[0]
    return a


def olive(a, x, y, leaves='44603c 64804c 8ca264 b8c48c', bark='5a4438 7e6450'):
    s = Stamp(36, 36); r = np.random.RandomState(x + y)
    s.poly([(14, 35), (16, 24), (13, 17), (20, 17), (20, 25), (23, 35)], bark, .6)
    for cx, cy, q in ((11, 15, 8), (25, 15, 8), (18, 10, 10), (18, 18, 8)):
        s.oval(cx, cy, q, q * .8, leaves)
    solid = s.a[..., 3] > 0
    for _ in range(46):
        px, py = r.randint(3, 32), r.randint(3, 24)
        if solid[py, px] and solid[py, px + 1]:
            k = leaves.split()[r.randint(0, 4)]; s.dot(px, py, k); s.dot(px + 1, py, k)
    s.outline(); over(a, s.a, x - 18, y - 35)


def road():
    """Đường đất qua vùng đồi, đi từ trái sang phải."""
    a = np.zeros((120, 90, 3), np.uint8); p = TOWNS['day']
    town_sky(a, p, 40); ground(a, 24, '9cae5c', ('8a9c50', 'b4c470'), 6, 260)
    for x in range(90):
        for base, amp, f, k, edge in ((22, 7, .06, 'a4b88c', 'bccca0'), (31, 4, .09, '8ca664', 'a8c07c')):
            top = int(base - amp * math.sin(x * f + base))
            a[top:44, x] = hx(k)[0]; a[top:top + 2, x] = hx(edge)[0]
    c = hx('dcb878 c89f60 ecd09a b48c54')
    r = np.random.RandomState(3)
    for x in range(90):
        lo, hi = 62 + 3 * math.sin(x * .07), 106 + 3 * math.sin(x * .06 + 2)
        a[int(lo):int(hi), x] = c[0]; a[int(lo):int(lo) + 2, x] = c[3]; a[int(hi) - 1:int(hi) + 1, x] = c[3]
    for i in range(110):
        x, y = r.randint(0, 87), r.randint(67, 102); a[y, x:x + 2] = c[1 + i % 2]
    olive(a, 14, 58); olive(a, 76, 54); small_rock(a, 42, 52, base='8a9c50'); small_rock(a, 80, 112, base='8a9c50')
    for x, y in ((8, 113), (30, 115), (56, 114), (54, 56), (34, 57)):
        for q in (-2, 0, 2):
            a[y - 2 - (q == 0):y + 1, x + q] = hx('5f8a40' if q else '7ca850')[0]
    return a


def nazareth():
    a = np.zeros((120, 90, 3), np.uint8); p = TOWNS['day']
    town_sky(a, p, 36); ground(a, 30, p['ground'], p['specks'], 9)
    for x in range(90):
        top = int(18 + 5 * math.sin(x * .05 + 1)); a[top:40, x] = hx(p['hill'])[0]; a[top:top + 2, x] = hx('c0c888')[0]
    house(a, p, 30, 34, 20, 12, None, (4, 11)); house(a, p, 56, 36, 18, 13, None, (6,))
    house(a, p, -5, 62, 42, 34, 22, (8,)); house(a, p, 60, 58, 36, 30, 6, (20,))
    r = np.random.RandomState(7)
    for y in range(62, 120):  # đường làng
        m = 46 + 5 * math.sin(y * .05)
        for x in range(90):
            if abs(x - m) < 13 + (y - 62) * .22 and r.rand() < .8:
                a[y, x] = hx('e6c890')[0]
    for x, y in ((8, 70), (16, 72)):  # bình gốm
        disc(a, x, y, 4, 5, INK); disc(a, x, y, 3, 4, 'b8683c'); disc(a, x - 1, y - 1, 1, 2, 'e09a68'); a[y - 6:y - 4, x - 2:x + 3] = hx(INK)[0]
    olive(a, 80, 84); small_rock(a, 10, 106); small_rock(a, 82, 110)
    return a


def bethlehem():
    """Phố Bê-lem lúc sẩm tối; nhà trọ bên phải sáng đèn."""
    a = np.zeros((120, 90, 3), np.uint8); p = TOWNS['dusk']
    town_sky(a, p, 36); ground(a, 30, p['ground'], p['specks'], 12)
    for x, y in ((12, 4), (34, 9), (52, 3), (70, 8), (82, 14), (24, 14)):
        a[y, x] = hx('fff0d0')[0]
    for x in range(90):
        top = int(22 + 4 * math.sin(x * .06 + 3)); a[top:40, x] = hx(p['hill2'])[0]; a[top:top + 2, x] = hx(p['hill'])[0]
    house(a, p, 2, 36, 18, 13, None, (5,)); house(a, p, 22, 38, 20, 18, None, (4, 11)); house(a, p, 42, 35, 16, 11, None, (5,))
    house(a, p, -6, 64, 30, 32, 14, (15,)); house(a, p, 50, 62, 46, 40, 8, (7, 20, 31))
    y, x = np.mgrid[0:120, 0:90]
    spill = (y > 61) & (np.hypot((x - 62) * .9, (y - 62) * 1.3) < 17) & (np.tile(B, (30, 23))[:, :90] < .55)
    a[spill] = hx('e8b080')[0]
    a[48:62, 59:66] = hx('fcd468')[0]; a[48:62, 64:66] = hx('f0a850')[0]
    for bx, by in ((84, 70), (76, 72)):
        disc(a, bx, by, 4, 5, INK); disc(a, bx, by, 3, 4, '8c5048'); disc(a, bx - 1, by - 1, 1, 2, 'c08070'); a[by - 6:by - 4, bx - 2:bx + 3] = hx(INK)[0]
    small_rock(a, 9, 104, '3f3048', '6c5a74', '9c88a0', '8c6a70'); small_rock(a, 82, 112, '3f3048', '6c5a74', '9c88a0', '8c6a70')
    return a


def stars(a, seed, count, bottom):
    r = np.random.RandomState(seed)
    for i in range(count):
        x, y = r.randint(1, a.shape[1] - 1), r.randint(1, bottom)
        put(a, x, y, ('fff6dc', '8ea6d8', 'c4d0f0')[i % 3])
        if i % 9 == 0:
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                put(a, x + ox, y + oy, '6a80bc')


def cave():
    """Trong hang đá ban đêm: cửa hang nhìn ra trời sao, đèn dầu treo trên cột."""
    a = np.zeros((120, 90, 3), np.uint8)
    y, x = np.mgrid[0:120, 0:90].astype(float)
    bay = np.tile(B, (30, 23))[:, :90]
    r = np.random.RandomState(5)
    wall = np.array(hx('3a2a3c 4e3a46 6a4e50 8a6858 a88464'))
    a[:] = wall[0]
    lit = 1.05 - np.hypot(x - 45, (y - 62) * .9) / 74
    for cx, cy, rx, ry, k in [(r.uniform(0, 90), r.uniform(0, 52), r.uniform(7, 12), r.uniform(5, 8), r.uniform(-.1, .1)) for _ in range(70)]:
        d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
        v = lit + k - (y - cy) / ry * .14 - (x - cx) / rx * .05
        m = d <= 1
        a[m] = wall[np.clip(np.floor(v * 4 + (bay - .5) * .7 + .3), 0, 4).astype(int)][m]
        a[(d <= 1) & (d > .84) & (y > cy)] = wall[0]
    gap = ((x - 45) / 19) ** 2 + ((y - 34) / 27) ** 2 <= 1
    rim = (((x - 45) / 22) ** 2 + ((y - 34) / 30) ** 2 <= 1) & ~gap
    a[rim & (y < 50)] = hx('2a1a30')[0]
    night = np.array(hx('0f1640 182458 24346e 34488a'))
    a[gap] = night[np.clip(np.floor((y - 6) / 42 * 3.4 + bay - .5), 0, 3).astype(int)][gap]
    b = np.zeros((120, 90, 4), np.uint8); stars(b, 8, 60, 38); m = gap & (b[..., 3] > 0) & (y < 38); a[m] = b[m][:, :3]
    hill = gap & (y > 41 + 3 * np.sin(x * .2)); a[hill] = hx('1c2c50')[0]
    # nền đất phủ rơm
    floor = y > 50 + 1.5 * np.sin(x * .3)
    earth = np.array(hx('5a4048 7a5a50 9c7858 bc9464 d4ac70'))
    v = 1.08 - np.hypot(x - 45, (y - 78) * 1.1) / 66
    a[floor] = earth[np.clip(np.floor(v * 4 + (bay - .5) * .6 + .3), 0, 4).astype(int)][floor]
    for i in range(190):
        px, py = r.randint(3, 86), r.randint(54, 118)
        q = v[py, px]
        stroke(a, (px, py), (px + r.randint(-3, 4), py + r.randint(-1, 2)), ('f4d468' if i % 3 else 'fff0a0') if q > .62 else 'c89c50' if q > .35 else '8c6a50')
    for px in (15, 72):  # cột gỗ và xà ngang
        a[10:58, px:px + 5] = hx(INK)[0]; a[10:57, px + 1:px + 4] = hx('7e5034')[0]; a[10:57, px + 1] = hx('a87448')[0]
    a[8:14, 8:82] = hx(INK)[0]; a[9:13, 9:81] = hx('7e5034')[0]; a[9, 9:81] = hx('b88454')[0]; a[11, 20:40] = hx('5e3a2a')[0]; a[11, 52:70] = hx('5e3a2a')[0]
    for px, py, rad in ((27, 22, 9),):  # đèn dầu
        d = np.hypot(x - px, y - py)
        a[(d < rad) & (bay < (rad - d) / rad * 1.1)] = hx('f0b860')[0]
        a[13:19, px] = hx(INK)[0]; disc(a, px, py, 3, 3.6, INK); disc(a, px, py, 2, 2.6, 'fdcc55'); disc(a, px, py, 1, 1.4, 'fffbe0')
    return a


def field():
    """Cánh đồng đêm ngoài Bê-lem; đèn trong thành lấp lánh phía xa."""
    a = np.zeros((120, 90, 3), np.uint8)
    night = hx('0d1238 141c4c 1e2c66 2e4284')
    for y in range(46):
        for x in range(90):
            a[y, x] = night[int(np.clip(y / 44 * 3.4 + B[y % 4, x % 4] - .5, 0, 3))]
    stars(a, 11, 60, 30)
    ground(a, 46, '2c5458', ('244a50', '386664'), 7, 320)
    for x in range(90):
        far, near = int(34 - 5 * math.sin(x * .05 + 4)), int(44 - 3 * math.sin(x * .07))
        a[far:50, x] = hx('22365e')[0]; a[far:far + 1, x] = hx('3a5480')[0]
        a[near:54, x] = hx('284a58')[0]; a[near:near + 2, x] = hx('3e6a6c')[0]
    for x, y, w, h in ((56, 34, 8, 6), (63, 33, 7, 8), (69, 34, 9, 6), (77, 35, 7, 7), (61, 37, 6, 5), (72, 38, 7, 5)):  # Bê-lem
        a[y - h:y, x:x + w] = hx('16203e')[0]; a[y - h + 1:y, x + 1:x + w - 1] = hx('4a5886')[0]; a[y - h + 1, x + 1:x + w - 1] = hx('7484b0')[0]
        a[y - 3:y - 1, x + w // 2] = hx('fcd468')[0]
    r = np.random.RandomState(8)
    for i in range(70):
        x, y = r.randint(3, 87), r.randint(56, 118)
        for q in (-1, 0, 1):
            a[y - 1 - (q == 0):y + 1, x + q] = hx('1e4248' if q else '5c8c80')[0]
    for x, y in ((8, 62), (83, 96), (10, 112)):
        small_rock(a, x, y, '1c2440', '4a5478', '7886a8', '244a50')
    return a


# ---------- Tranh toàn cảnh ----------
def night_sky(c, t, seed=21, count=120, bottom=HY + 10):
    th = THEMES['night']
    c.paint(Y < bottom, th['sky'], Y / bottom * 1.05 + (fbm(41, 60, 26) - .5) * .25)
    r = np.random.RandomState(seed)
    for i in range(count):
        x, y = r.randint(1, W - 1), int(r.rand() ** 1.2 * (bottom - 12)) + 1
        if (i + t) % 8 or i % 3:
            c.px(x, y, ('fff6dc', '8ea6d8', 'c4d0f0')[i % 3])
        if i % 13 == 0 and (i + t) % 8 > 1:
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                c.px(x + ox, y + oy, '8ea6d8')
            c.px(x, y, 'fffdf0')


def far_hills(c, seed=5, base=112):
    th = THEMES['night']; x = np.arange(W)
    for b, amp, s, v in ((base - 8, 7, seed, .75), (base + 4, 5, seed + 3, .35)):
        peak = b + amp * np.sin(x * .035 + s) + ridge(s, 0, 6, 26)
        c.paint(Y >= peak, th['hills'], v - (Y - peak) / 90 + (fbm(s, 10, 8) - .5) * .4)


def far_town(c, x0, y0):
    """Bê-lem nhìn từ xa, cửa sổ sáng đèn."""
    for i, (x, y, w, h) in enumerate(((0, 0, 13, 9), (10, -3, 12, 12), (20, 0, 14, 10), (31, -2, 11, 13), (39, 1, 13, 8), (6, 6, 12, 8), (17, 7, 15, 9), (33, 7, 13, 8))):
        x, y = x0 + x, y0 + y
        box = (X >= x) & (X < x + w) & (Y >= y - h) & (Y < y)
        c.paint(box, '2a3560 46568c 6476ac', .75 - (X - x) / w * .6, .4)
        c.paint(box & (Y < y - h + 2), '8c9ccc', 0. * X)
        for q in range(x + 3, x + w - 2, 5):
            c.paint((X >= q) & (X < q + 2) & (Y >= y - h + 4) & (Y < y - h + 7), 'fcd468 fff0a0', .5)


def night_grass(c, t, top, seed=50):
    th = THEMES['night']
    c.paint(Y >= top, th['grass'], .72 - (Y - top) / 210 + np.sin(X * .035 + Y * .05) * .1 + (fbm(seed, 16, 5) - .5) * .5)
    r = np.random.RandomState(seed); g = th['leaf'].split()
    for i in range(170):
        x, y = r.randint(2, W - 2), int(HY + 14 + r.rand() * 108)
        if y < np.broadcast_to(top, (H, W))[y, x] + 6:
            continue
        big = y > 175
        for ox in ((-2, 0, 2) if big else (0,)):
            for q in range((5 if ox == 0 else 3) if big else 2):
                c.px(x + ox, y - q, g[1 if q < 2 else 4])


BLUE = '1f3c74 2f5a9c 4a80c4 78aee4'
CREAM = 'b89c98 dcc8b8 f6ece0 ffffff'


def big_mary(n=0):
    """Bà Ma-ri-a quỳ bên máng cỏ, nhìn sang phải."""
    s = Stamp(46, 52)
    s.poly([(14, 24), (28, 22), (33, 34), (42, 46), (42, 51), (4, 51), (7, 40)], CREAM, .75 - (s.x - 28) / 60 + np.sin(s.x * .8) * .14)
    s.poly([(13, 18), (22, 20), (22, 34), (20, 51), (1, 51), (6, 38)], BLUE, .2 + s.x / 30 + np.sin(s.x * .7 + s.y * .1) * .18)
    s.oval(23, 12 + n, 8, 9, 'b8704c e8a878 fcd0a4')
    s.poly([(25, 3 + n), (17, 2 + n), (11, 8 + n), (10, 20), (12, 30), (20, 30), (19, 20), (18, 12 + n), (22, 7 + n), (30, 8 + n)], BLUE, .3 + s.x / 34)
    s.poly([(22, 26), (34, 31), (35, 35), (20, 33)], CREAM, .8); s.oval(35.5, 32, 3, 2.4, 'e8a878 fcd0a4')
    s.outline()
    s.line([(25, 13 + n), (28, 13 + n)], INK); s.dot(29, 17 + n, 'b8504c'); s.dot(28, 17 + n, 'b8504c'); s.dot(25, 16 + n, 'f0a088')
    return s


def big_joseph(n=0):
    """Ông Giu-se đứng bên máng cỏ, nhìn sang trái."""
    s = Stamp(44, 74)
    s.poly([(14, 26), (30, 26), (34, 44), (36, 71), (12, 71), (13, 44)], '8a5c24 b8883c dcae58 f4d48c', .95 - (s.x - 12) / 28 + np.sin(s.x * .8) * .12)
    s.poly([(26, 24), (34, 30), (40, 52), (41, 72), (28, 72), (29, 48)], '4a281e 6e4030 925a40', .8 - (s.x - 26) / 20)
    s.poly([(15, 28), (20, 32), (13, 40), (7, 38), (7, 34)], '8a5c24 b8883c dcae58', .8); s.oval(8, 36, 3, 2.6, 'd8986c f4bc8a')
    s.oval(20, 14 + n, 8, 9, 'b8704c e0a070 f4bc8a')
    s.poly([(12, 17 + n), (17, 19 + n), (27, 15 + n), (26, 25 + n), (19, 30 + n), (13, 25 + n)], '4a2c22 6b4230 8c5c40', .5 + np.sin(s.x * 1.2) * .25)
    s.poly([(12, 9 + n), (16, 3 + n), (26, 3 + n), (31, 10 + n), (32, 28), (26, 28), (25, 14 + n), (22, 9 + n)], 'a89878 d4c4a0 f4e8cc', .8 - (s.x - 12) / 30)
    s.line([(12, 9 + n), (22, 9 + n), (30, 11 + n)], '7a4630', 2)
    s.outline()
    s.line([(14, 14 + n), (17, 14 + n)], INK)
    return s


def big_manger():
    s = Stamp(56, 40)
    s.line([(12, 24), (18, 38)], '6e4634', 4); s.line([(43, 24), (37, 38)], '6e4634', 4)
    s.poly([(6, 18), (49, 18), (43, 33), (12, 33)], '6e4634 946040 b8824e d8a468', .9 - (s.y - 17) / 22)
    for y in (23, 28):
        s.line([(8 + (y - 18) // 3, y), (47 - (y - 18) // 3, y)], '5e3a2a')
    r = np.random.RandomState(5)
    for i in range(90):
        x = r.uniform(5, 50); s.line([(x, 20), (x + r.uniform(-5, 5), 19 - r.uniform(1, 8))], ('c89838', 'f0cc60', 'fff0a0')[i % 3])
    s.outline()
    b = Stamp(56, 40)
    b.oval(31, 12, 12, 6, 'b8bcd8 e8e8f4 ffffff'); b.oval(15, 10, 6, 6, 'e09a74 fcc8a0 ffe0c0')
    b.outline()
    for x in (23, 29, 35):
        b.line([(x, 6), (x - 3, 17)], 'a8b0d0')
    b.line([(10, 7), (10, 13)], '7a4a30', 2); b.line([(11, 5), (12, 5)], '7a4a30'); b.line([(11, 15), (12, 15)], '7a4a30'); b.dot(12, 10, '7a4a30')
    b.line([(15, 6), (15, 8)], INK); b.line([(15, 12), (15, 14)], INK); b.line([(18, 9), (18, 11)], 'c8605c')  # nằm ngửa, mắt khép
    over(s.a, b.a, 0, 0)
    for i in range(22):
        x = 8 + i * 1.9; s.line([(x, 20), (x + (i % 5) - 2, 15 + i % 3)], ('f0cc60', 'c89838', 'fff0a0')[i % 3])
    return s


def big_nimbus(c, cx, cy, rad):
    """Vòng thánh trong toàn cảnh, vẽ trước nhân vật."""
    d = np.hypot(X - cx, Y - cy)
    c.a[(d > rad - 1) & (d <= rad + 1)] = hx('ffd84a')[0]
    c.a[(d > rad + 1) & (d <= rad + 2)] = hx('9a6420')[0]


def holy_night(t):
    """Trang 6: hang đá trong đêm, ánh sáng ấm từ bên trong toả ra."""
    c = C(); ph = phase(t)
    night_sky(c, t); far_hills(c); far_town(c, 6, 112); night_grass(c, t, 122 + 3 * np.sin(X * .05))
    tex = fbm(12, 12, 10)
    top = np.interp(np.arange(W), [0, 14, 30, 54, 86, 122, 154, 180], [176, 138, 104, 78, 58, 60, 78, 104]) + ridge(9, 3, 8, 14)
    c.paint(Y >= top, '141a3a 242c54 384270 54608c 7884ac', .62 + np.clip(-slope(top) * .2, -.3, .35)[None, :] - (Y - top) / 190 + (tex - .5) * .9)
    cx, cy = 92, 164
    arch = (np.abs(X - cx) / 70) ** 2.8 + (np.abs(Y - cy) / 66 * np.where(Y < cy, 1, .5)) ** 2.8 + (noise(33, 9, 9) - .5) * .2
    hole = (arch <= 1) & (Y < 223)
    d = np.hypot(X - 92, (Y - 184)) + 1.5 * math.sin(ph)
    # Đất ngoài cửa hang: màu đêm, chỉ có vệt sáng hắt ra từ cửa.
    spill = 1.05 - np.hypot((X - cx) / 74, (Y - 218) / 24)
    c.paint(Y >= 222 + 2 * np.sin(X * .13), '1c2444 2e3860 4a5078', .6 - (Y - 222) / 60 + (noise(8, 5, 2) - .5) * .5)
    c.paint((Y >= 222) & (BAY < spill * 1.6), '5a4a60 8c6858 c49858 ecc878', spill + (noise(8, 5, 2) - .5) * .3)
    # Bề dày của cửa hang, vách trong tối dần về phía sâu, rồi nền hang trải rơm.
    c.paint((arch <= 1.2) & (Y < 223), '4c4468 7c6070 b08468', .95 - (arch - 1) * 4 - np.abs(X - cx) / 260 + (noise(7, 4, 4) - .5) * .4)
    c.paint(hole, '24182c 3c2634 5c3a3c 845440 b47c48 dcac60 f8d88c', 1.06 - d / 76 + (tex - .5) * .45)
    c.paint(hole & (Y >= 198 + 2 * np.sin(X * .2)), '4a3038 7c5440 b08448 dcb060 f8dc90', 1.1 - np.hypot(X - cx, (Y - 208) * 1.6) / 78 + (noise(8, 5, 2) - .5) * .4)
    r = np.random.RandomState(4)
    for i in range(90):
        x, y = r.uniform(34, 150), r.uniform(202, 221)
        c.line([(x, y), (x + r.uniform(-5, 5), y + r.uniform(-1, 1))], ('fff0a0', 'f0cc60', 'a87c48')[i % 3])
    n = int(t > 3)
    glow(c, 92, 190, 34 + 1.5 * math.sin(ph), 'f8d484 fff0b0 fffbe0', 1.1)
    big_ox(n).on(c, 70, 194); big_donkey(1 - n).on(c, 115, 208)
    big_nimbus(c, 132.5, 155.5 + n, 15); big_nimbus(c, 52.5, 176.5 - n, 15)
    big_joseph(n).on(c, 133, 219); big_mary(1 - n).on(c, 56, 220)
    big_nimbus(c, 78.5, 188.5, 10); big_manger().on(c, 92, 221)
    # Khung gỗ dựng ở cửa hang, vẽ sau cùng nên đứng trước mọi người.
    for x in (29, 155):
        c.line([(x, 118), (x, 225)], INK, 8); c.line([(x, 118), (x, 224)], '4c3440', 5); c.line([(x + (1 if x < cx else -1), 118), (x + (1 if x < cx else -1), 224)], '94603c', 2)
    c.line([(22, 118), (162, 118)], INK, 9); c.line([(23, 118), (161, 118)], '5c3c40', 6); c.line([(23, 120), (161, 120)], '94603c', 2)
    for x, y, q in ((12, 226, 9), (172, 228, 10), (22, 233, 5)):  # đá trước cửa
        c.paint(((X - x) / q) ** 2 + ((Y - y) / (q * .7)) ** 2 <= 1, '141a3a 2c3660 50588c 7480ac', .8 - (Y - y + q) / (q * 2.2))
    return c.a


def big_ox(n):
    s = Stamp(48, 44); g = '5a3020 84502f a8703f c89058'
    s.oval(16, 28, 15, 13, g)
    s.line([(24, 10 + n), (19, 4 + n)], 'fff0c8', 3); s.line([(40, 10 + n), (45, 4 + n)], 'fff0c8', 3)
    s.oval(21, 15 + n, 4, 2.4, g); s.oval(43, 15 + n, 4, 2.4, g)
    s.oval(32, 18 + n, 9, 11, g); s.oval(33, 26 + n, 7, 5, 'd8a088 f4ccb4')
    s.outline()
    for x in (28, 37):
        s.dot(x, 16 + n, INK); s.dot(x, 17 + n, INK)
    s.dot(30, 26 + n, INK); s.dot(36, 26 + n, INK)
    return s


def big_donkey(n):
    s = Stamp(44, 68); g = '4c444c 746a72 9a9096 bcb2b4'
    for x in (23, 31):
        s.line([(x, 44), (x, 65)], '746a72', 5); s.line([(x, 63), (x, 65)], '4c444c', 5)
    s.oval(30, 36, 13, 13, g)
    s.poly([(12, 14 + n), (7, 1 + n), (11, 1 + n), (17, 12 + n)], g, .7); s.poly([(20, 12 + n), (23, 1 + n), (26, 3 + n), (25, 14 + n)], g, .5)
    s.oval(18, 20 + n, 8, 11, g); s.oval(16, 29 + n, 6, 5, 'c8bcb8 ece4dc')
    s.outline()
    for x in (13, 21):
        s.dot(x, 18 + n, INK); s.dot(x, 19 + n, INK)
    s.dot(14, 29 + n, INK); s.dot(18, 29 + n, INK)
    return s


WING = '8ca0d8 c0ccf0 e8ecfc ffffff'
ROBES = ('d0a860 f0d490 fff2c8 fffef4', 'a8b4e0 ccd6f4 eef2ff ffffff', 'd89cac f4c8cc ffeae4 fffaf4')


def flying_angel(t, i, robe=0, arms=True):
    """Thiên thần đang bay và hát, 54×58."""
    s = Stamp(54, 58); f = 2.4 * math.sin(phase(t) + i * 1.7)
    for side in (-1, 1):
        x = lambda q: 27 + side * q
        for n, (tx, ty) in enumerate(((20, 34), (24, 26), (25, 16), (19, 7))):
            s.poly([(x(3), 27), (x(6), 20), (x(tx), ty + f), (x(tx - 3), ty + 7 + f), (x(5), 32)], WING, .2 + n * .25)
            s.line([(x(6), 25), (x(tx - 2), ty + 6 + f)], '9cacdc')
    s.poly([(22, 23), (32, 23), (34, 38), (38, 54), (32, 57), (27, 53), (22, 57), (16, 54), (20, 38)], ROBES[robe], .85 - np.abs(s.x - 25) / 22 + np.sin(s.x * .9) * .14)
    s.line([(21, 35), (33, 35)], 'f0b840', 2)
    if arms:
        for side in (-1, 1):
            s.line([(27 + side * 5, 25), (27 + side * 10, 18), (27 + side * 9, 12)], 'fff8e8', 3); s.oval(27 + side * 9, 11, 1.8, 2, 'f4bc8c fcd8b0')
    else:
        s.poly([(22, 24), (32, 24), (31, 32), (23, 32)], ROBES[robe], .9); s.oval(27, 29, 2.4, 3, 'f4bc8c fcd8b0')
    hair = ('a86a28 e0a040 f8d070', '5a3020 8a5430 b07840', '3a2420 5a3a2c 7a5238')[i % 3]
    s.oval(27, 15, 6.6, 7, hair); s.oval(27, 17, 4.8, 5.2, 'e0a070 f4bc8c fcd8b0')
    s.outline('4a4674')
    for x in (25, 29):
        s.dot(x, 16, INK)
    s.oval(27, 19.5, 1, 1.2, '8a3038 b84c50')
    for x in range(21, 34):  # hào quang
        s.dot(x, 6 + (1 if x in (21, 33) else 0), 'fce070')
        if 22 < x < 32:
            s.dot(x, 4, 'fff6b0')
    s.dot(21, 5, 'fce070'); s.dot(33, 5, 'fce070'); s.dot(22, 4, 'fce070'); s.dot(32, 4, 'fce070')
    return s


def tiny_angel(up):
    """Thiên thần ở rất xa, chỉ còn cánh và áo sáng."""
    s = Stamp(18, 18)
    for side in (-1, 1):
        x = lambda q: 9 + side * q
        s.poly([(x(1), 8), (x(7), 3 + up), (x(6), 8 + up), (x(1), 11)], WING, .85)
    s.poly([(8, 7), (10, 7), (12, 15), (6, 15)], 'f0d490 fff2c8 fffef4', .8)
    s.oval(9, 5, 2, 2, 'e0a070 fcd8b0'); s.dot(8, 2, 'fce070'); s.dot(9, 2, 'fce070'); s.dot(10, 2, 'fce070')
    return s.outline('6a6ca4')


def big_shepherd(cloth, robe, mantle, arms=0, small=False, stick=False, n=0):
    """Người chăn chiên quay lưng lại. [arms]: số tay giơ lên."""
    s = Stamp(36, 54); top = 12 if small else 0
    if stick:
        s.line([(31, 8), (31, 52)], '8a5634', 2); s.line([(31, 8), (34, 5), (35, 8)], '8a5634', 2)
    for side in (-1, 1)[:arms]:
        s.line([(18 + side * 7, 22 + top * .7), (18 + side * 12, 13 + top * .8), (18 + side * 11, 6 + top)], robe.split()[1], 4); s.oval(18 + side * 11, 5 + top, 2, 2.4, 'c8845c eeb07c')
    s.poly([(11, 20 + top * .7), (25, 20 + top * .7), (29, 50), (7, 50)], robe, .9 - (s.x - 7) / 26 + np.sin(s.x * .9) * .14)
    s.poly([(10, 19 + top * .7), (23, 19 + top * .7), (22, 34), (18, 47), (6, 47)], mantle, .85 - (s.x - 6) / 24 + np.sin(s.x * .8) * .14)
    s.oval(18, 12 + top + n, 7.4, 8, cloth)
    s.poly([(11, 12 + top + n), (25, 12 + top + n), (26, 24 + top * .7), (10, 24 + top * .7)], cloth, .55 - (s.x - 18) / 26)
    if not small:
        s.line([(11, 10 + n), (18, 11 + n), (25, 10 + n)], '5a3a2c', 2)
    for x in (12, 22):
        s.line([(x, 51), (x + 3, 51)], 'a8704c', 2)
    return s.outline()


FLOCK = (('6a645c a8a294 d4cebe', '4a5a40 7f9468 a8bc8c', '4a3a30 6f5a48 947c64'),
         ('8a4a34 cf7f56 eca880', '9a7a48 dcb878 f8dca4', '4a3826 8a6a44 b08c5c'),
         ('2f1c1a 4a2c22 6b4230', '4a6a40 8cb070 b4d494', '4a6a40 6c9054 8cb070'))


def watchers(c, t, y, xs=(58, 92, 122), arms=(0, 2, 1), tint=None):
    for i, x in enumerate(xs):
        c.paint(((X - x) / 16) ** 2 + ((Y - y + 1) / 3.4) ** 2 <= 1, '0c2030 143040', .3)
        big_shepherd(*FLOCK[i], arms=arms[i], small=i == 2, stick=i == 0, n=nod(t, i * 2)).on(c, x, y, tint=tint, amount=.25)


def host(t, song):
    """Trang 13-14: các thiên thần đầy trời. [song]: ánh sáng bừng hơn, các thiên thần đến gần hơn."""
    c = C(); ph = phase(t); cx, cy = 90, 74
    night_sky(c, t, 23, bottom=170); far_hills(c, 5, 150); far_town(c, 124, 152)
    d = np.hypot(X - cx, (Y - cy) * .9); ang = np.arctan2(Y - cy, X - cx)
    beam = .09 * np.sin(ang * 14 + .6 * math.sin(ph)) + .06 * np.sin(ang * 9 + 2)
    v = 1.1 - d / ((128 if song else 104) + 2 * math.sin(ph)) + beam * np.clip(d / 40, 0, 1)
    ramp = '1c2a64 34447e 6a649c b08ca0 ecc088 fce4a0 fff8d8' if song else '1c2a64 2c3e7c 50609c 8c8cb4 d4b894 f8dc9c fff6cc'
    c.paint((v > .12) & (Y < 150) & (BAY < v * 4), ramp, v, .8)
    night_grass(c, t, 156 + 3 * np.sin(X * .05 + 1))
    shine = np.clip(1.1 - np.hypot(X - 90, (Y - 168) * 1.5) / 92, 0, 1)
    c.paint((Y >= 160) & (BAY < shine * (.95 if song else .7)), '3c7468 64986c a8bc78 e8dc94', shine * .9, .6)
    r = np.random.RandomState(12)
    for i in range(34 if song else 26):  # các hàng thiên thần ở xa
        a, q = i * 2.399, 24 + 84 * math.sqrt((i + 1) / 34)
        x, y = cx + math.cos(a) * q * .98, cy - 6 + math.sin(a) * q * .8
        if 8 < x < 172 and 18 < y < 138:
            tiny_angel(round(1.4 * math.sin(ph + i))).on(c, x, y + 8)
    near = ((90, 86, 0, 0), (38, 84, 1, 1), (142, 84, 2, 2), (62, 140, 3, 2), (120, 140, 4, 1)) if song else ((90, 104, 0, 0), (34, 92, 1, 1), (146, 92, 2, 2))
    for x, y, i, robe in near:
        flying_angel(t, i, robe, song or i == 0).on(c, x, y + round(1.4 * math.sin(ph + i * 1.3)), i % 2 == 1)
    ewe(nod(t, 1)).on(c, 24, 196); ewe(nod(t, 4)).on(c, 156, 200, True); ewe(nod(t, 6)).on(c, 18, 222)
    watchers(c, t, 226, arms=(1, 2, 2) if song else (0, 1, 1), tint='fff0b4')
    return c.a


def homeward(t):
    """Trang 20: những người chăn chiên ra về dưới trời sao, vừa đi vừa ca ngợi."""
    c = C(); ph = phase(t)
    night_sky(c, t, 29, 170); far_hills(c, 2, 118)
    night_grass(c, t, 128 + 4 * np.sin(X * .04 + 2))
    k = np.clip((Y - 128) / 112, 0, 1)
    mid = 104 + 26 * np.sin(k * 3.6 + .4) * (1 - k) - 16 * k
    c.paint((Y >= 130) & (np.abs(X - mid) < 3 + 30 * k), '38365c 5a5474 847890 a898a4', .75 - np.abs(X - mid) / (8 + 60 * k) + (noise(8, 5, 3) - .5) * .4)
    # hang đá phía xa, còn sáng
    rock = pm([(122, 136), (126, 118), (138, 106), (154, 104), (168, 112), (179, 128), (179, 138)])
    c.paint(rock, '141a3a 242c54 384270 54608c', .9 - (Y - 104) / 46 + (fbm(12, 8, 7) - .5) * .7)
    c.paint((((X - 148) / 12) ** 2 + ((Y - 136) / 17) ** 2 <= 1) & (Y < 137), 'bc8448 f0c068 fff0b0', 1.1 - np.hypot(X - 148, Y - 134) / 20)
    dd = np.hypot(X - 148, (Y - 136) * 1.6) + math.sin(ph)
    c.a[(dd < 34) & (Y > 136) & (BAY < (34 - dd) / 34)] = hx('e0ac5c')[0]
    far_town(c, 20, 124)
    for x, y, q, f in ((26, 166, 1, False), (48, 158, 3, True), (160, 176, 5, True), (22, 210, 2, False)):
        ewe(nod(t, q)).on(c, x, y, f, '4a64a2', .3)
    for i, (x, y) in enumerate(((66, 220), (100, 212), (128, 226))):
        y -= (t + i * 2) % 4 // 2
        c.paint(((X - x) / 15) ** 2 + ((Y - y) / 3.4) ** 2 <= 1, '1a1c3c 28284c', .3)
        big_shepherd(*FLOCK[i], arms=(1, 2, 2)[i], small=i == 2, stick=i == 0).on(c, x, y)
    return c.a


# ---------- Avatar và bìa ----------
def shepherd_avatar():
    c = C()
    c.paint(X < 48, '0d1238 1a2658 2e4284 4a64a2', .15 + Y / 70, .9)
    for x, y in ((4, 5), (42, 7), (8, 20), (44, 24), (38, 2)):
        c.px(x, y, 'fff6dc')
    c.poly([(0, 48), (5, 39), (14, 34), (34, 34), (43, 39), (47, 48)], '7a5c34 a8844c dcb878 f4d8a0', X / 52 + np.sin(X * .8) * .12)
    c.poly([(0, 48), (5, 39), (14, 33), (20, 48)], '4a3826 6c5234 8a6a44', X / 20 + np.sin(X + Y * .3) * .15)
    c.paint(el(24, 19, 15, 17) | pm([(9, 18), (39, 18), (42, 34), (34, 40), (14, 40), (6, 34)]),
            '6a3428 944c38 b86a48 d88c60 f0b488', .15 + X / 50 - (Y - 20) / 110 + np.sin((X - 24) * .55 + np.abs(Y - 20) * .1) * .13, .6)
    c.paint(el(24.5, 21, 10.8, 14.5), '2a1a30 4a3240', X / 60)
    c.paint(el(25, 21, 9, 12), '7a3f34 a85f45 cf8757 efb27a ffd49c', .12 + (X - 15) / 22 - (Y - 20) / 80, .45)
    c.paint((np.abs(Y - 10.5 - ((X - 25) / 9) ** 2 * 1.2) < 1.6) & (np.abs(X - 25) < 10.5), 'b08838 e0b850 fce088', (X - 14) / 22, .3)
    for x in (18, 28):  # mắt sáng, háo hức
        c.line([(x, 15), (x + 4, 15)], '4a2a1e'); c.line([(x, 18), (x + 4, 18)], '5a2c30')
        for y in (19, 20):
            c.line([(x, y), (x + 4, y)], 'fffaf0')
        c.line([(x + 2, 19), (x + 2, 20)], '3a1f1a'); c.line([(x + 3, 19), (x + 3, 20)], '3a1f1a'); c.px(x + 3, 19, 'fffaf0')
    c.line([(25, 17), (25, 23)], 'ffdcae'); c.line([(24, 19), (23, 23)], 'a85f45'); c.line([(23, 24), (27, 24)], '8a4a3a')
    c.paint(pm([(15, 23), (18, 26), (21, 26), (29, 26), (32, 26), (35, 23), (34, 30), (30, 35), (25, 37), (20, 35), (16, 30)]),
            '24140f 3a2018 5a3424 7a4c34', (X - 13) / 24 + np.sin(X * 1.25 + np.sin(Y * .5)) * .17, .4)
    c.paint(el(25.5, 29, 4.2, 2.2) & (Y >= 28), '8a2f34 b84c50', (Y - 27) / 5); c.line([(22, 28), (29, 28)], 'fffaf0')
    return c.a[:48, :48]


def angel_face(c, cx, cy, hair, k=1.0, singing=False):
    """Khuôn mặt thiên thần tròn và hiền như trẻ nhỏ, tâm (cx, cy), cỡ [k]. Tóc ngắn, không che cằm."""
    for x, y, r in ((-11, -3, 5), (11, -3, 5), (-11.5, 3, 4.5), (11.5, 3, 4.5), (-8, -9, 5.5), (8, -9, 5.5), (0, -11, 6.5)):
        d = ((X - cx - x * k) / (r * k)) ** 2 + ((Y - cy - y * k) / (r * k)) ** 2
        c.paint(d <= 1, hair, .72 - (X - cx - x * k) / (r * k) * .2 - (Y - cy - y * k) / (r * k) * .35, .3)
    c.paint(el(cx, cy + 2 * k, 11 * k, 10.5 * k), 'eeb088 fccca4 ffe0c0', .85 - ((X - cx) / (11 * k)) ** 2 * .35 - (Y - cy) / (40 * k), .25)
    for x, y, r in ((-6, -7, 4.2), (0, -8.5, 4.6), (6, -7, 4.2)):  # tóc mái
        d = ((X - cx - x * k) / (r * k)) ** 2 + ((Y - cy - y * k) / (r * .8 * k)) ** 2
        c.paint(d <= 1, hair, .8 - (Y - cy - y * k) / (r * k) * .4, .3)
    dx, eye = round(5 * k), round(cy + 2 * k)
    for side in (-1, 1):
        x = round(cx) + side * dx
        if singing:  # mắt khép cong như đang cười
            c.line([(x - 2, eye + 1), (x - 1, eye), (x + 1, eye), (x + 2, eye + 1)], '5a3424')
        else:
            for j in range(-2, 3):
                c.line([(x - (abs(j) < 2), eye + j), (x + 1, eye + j)], '4a2c28')
            c.px(x, eye - 1, 'ffffff'); c.px(x, eye - 2, 'ffffff'); c.px(x + 1, eye + 1, '9a6448')
            c.line([(x - 1, eye - 5), (x + 1, eye - 5)], hair.split()[0])
        b = x + side * round(2.4 * k)
        c.line([(b - 1, eye + 4), (b + 1, eye + 4)], 'f8a898')  # má hồng
    m = round(cy + 7 * k)
    if singing:
        c.paint(el(round(cx), m + .5, 1.6, 1.9), 'b04850 d87070', (Y - m + 1) / 3)
    else:
        c.line([(round(cx) - 2, m), (round(cx) - 1, m + 1), (round(cx) + 1, m + 1), (round(cx) + 2, m)], 'b85850')


def halo(c, cx, cy, rx, ry):
    d = ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2
    c.paint((d <= 1) & (d > .5), 'f0b030 fcdc60 fffac8', .8 - (Y - cy) / ry * .4)


def angel_backdrop(c):
    d = np.hypot(X - 24, Y - 20)
    c.paint(X < 48, '4a62b0 6c88cc 94b0e0 bcd4f0 e0eefa', 1.15 - d / 34, .8)


def angel_avatar():
    c = C(); angel_backdrop(c)
    for side in (-1, 1):
        for i, (x, y) in enumerate(((27, 40), (28, 27), (24, 14))):
            c.poly([(24 + side * 8, 46), (24 + side * 11, 32), (24 + side * x, y), (24 + side * (x - 3), y + 12), (24 + side * 14, 48)], WING, .35 + i * .28)
            c.line([(24 + side * 12, 38), (24 + side * (x - 2), y + 11)], 'a0b0dc')
    c.poly([(6, 48), (10, 40), (18, 36), (30, 36), (38, 40), (42, 48)], 'c8cce8 eceefa ffffff', .8 - np.abs(X - 22) / 36 + np.sin(X * .9) * .12)
    c.poly([(20, 32), (28, 32), (29, 37), (24, 40), (19, 37)], 'e0a078 f4bc90', .6)
    c.line([(17, 37), (24, 42), (31, 37)], 'f0b840', 2)
    angel_face(c, 24, 21, 'b87828 e0a440 f8cc60 ffe894')
    halo(c, 24, 4.5, 11, 3)
    return c.a[:48, :48]


def angels_avatar():
    """Ba thiên thần cùng hát."""
    c = C(); angel_backdrop(c)
    for cx, cy, hair, k in ((10, 16, '5a3020 8a5430 b07840 cc9858', .64), (38, 16, '3a2420 5a3a2c 7a5238 987048', .64),
                            (24, 30, 'b87828 e0a440 f8cc60 ffe894', .78)):
        w = 16 * k
        c.poly([(cx - w, 48), (cx - w * .8, cy + 14 * k), (cx - w * .4, cy + 11 * k), (cx + w * .4, cy + 11 * k), (cx + w * .8, cy + 14 * k), (cx + w, 48)],
               'c8cce8 eceefa ffffff', .8 - np.abs(X - cx) / 30)
        angel_face(c, cx, cy, hair, k, singing=True)
        halo(c, cx, cy - 16 * k, 8 * k + 1, 2.4)
    return c.a[:48, :48]


def cover():
    """Bìa 48×48: Hài Nhi trong máng cỏ dưới trời sao."""
    a = np.zeros((48, 48, 3), np.uint8)
    y, x = np.mgrid[0:48, 0:48].astype(float); bay = np.tile(B, (12, 12))
    night = np.array(hx('0f1640 182458 24346e 34488a'))
    a[:] = night[np.clip(np.floor(y / 34 * 3.4 + bay - .5), 0, 3).astype(int)]
    stars(a, 5, 26, 22)
    k = np.hypot(x - 23.5, (y - 30)); v = 1.1 - k / 27
    warm = np.array(hx('6a5a8c b88c80 f0c070 fce498 fffbe0'))
    m = bay < v * 1.5; a[m] = warm[np.clip(np.floor(v * 4.4 + (bay - .5) * .6), 0, 4).astype(int)][m]
    a[40:] = hx('9c7048')[0]; a[40] = hx('d8a868')[0]
    r = np.random.RandomState(4)
    for i in range(40):
        px, py = r.randint(0, 46), r.randint(41, 48); stroke(a, (px, py), (px + r.randint(-3, 4), py), ('f4d468', 'd0a050')[i % 2])
    for side in (-1, 1):  # mái che
        for w, col in ((3, INK), (1, 'a87448')):
            for o in range(-w, w + 1):
                stroke(a, (23 + (side > 0), 5 + o), (23 + (side > 0) + side * 24, 19 + o), col)
        px = 23 + side * 19
        a[17:42, px - 2:px + 3] = hx(INK)[0]; a[17:41, px - 1:px + 2] = hx('8a5a38')[0]; a[17:41, px - 1] = hx('b88454')[0]
    b = manger(0); b[..., 3] = np.where(b[..., 3] < 255, 0, 255); over(a, b, 4, 14)
    return a


if __name__ == '__main__':
    for name, draw in {'nativity_cave': holy_night, 'angel_host': lambda t: host(t, False), 'angel_song': lambda t: host(t, True),
                       'shepherds_return': homeward}.items():
        save(f'panoramas/{name}', [draw(t) for t in range(N)])
    for name, draw in {'city_square_day': city, 'hill_road_day': road, 'nazareth_day': nazareth, 'bethlehem_dusk': bethlehem,
                       'cave_night': cave, 'field_night': field}.items():
        save(f'backgrounds/{name}', [draw()])
    save('characters/joseph', [nimbus(np.pad(a, ((8, 0), (0, 0), (0, 0))), 10.5, 13.5 + i % 2, 7.5) for i, a in enumerate(people(JOSEPH))])  # khung cao 32 để đủ chỗ cho vòng thánh
    save('characters/mary_kneeling', mary_kneeling())
    save('characters/mary_donkey', [mary_donkey(t) for t in range(4)])
    save('characters/donkey_saddled', [mary_donkey(0, False)])
    save('characters/donkey', [donkey(t) for t in range(4)])
    save('characters/ox', [ox(t) for t in range(8)])
    save('characters/roman_herald', herald())
    save('characters/shepherd_elder', crook(people(ELDER)))
    save('characters/shepherd', people(SHEPHERD))
    red_sea.CHILD_COLOURS = BOY
    save('characters/shepherd_boy', child())
    save('characters/kneeling_shepherd_elder', kneeling(ELDER))
    save('characters/kneeling_shepherd', kneeling(SHEPHERD))
    save('characters/kneeling_shepherd_boy', kneeling(BOY, small=True))
    save('characters/angel', [angel(t, p) for p in (None, 'raise', 'point') for t in range(8)])
    save('props/manger', [manger(t) for t in range(8)])
    save('props/campfire', [campfire(t) for t in range(8)])
    save('props/glory', [glory(t) for t in range(8)])
    save('avatars/shepherd', [shepherd_avatar()]); save('avatars/angel', [angel_avatar()]); save('avatars/angels', [angels_avatar()])
    save('covers/nativity', [cover()])
