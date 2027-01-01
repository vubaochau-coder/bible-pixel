"""Tranh cho truyện "Ngôi Sao Dẫn Đường" (Mát-thêu 2,1-12).

Chạy từ thư mục gốc của dự án: python3 tool/art/magi.py
Cần numpy và pillow. Bà Ma-ri-a, vòng thánh, nhà cửa và trời đêm lấy từ nativity.py.

Mát-thêu không nói có mấy nhà chiêm tinh và không gọi họ là vua: tranh vẽ ba người, đội mũ phương Đông chứ không đội vương miện.
"""
from nativity import *  # noqa: F403
from nativity import MARY, SEATED, TOWNS, VEIL
from red_sea import POINT, SHAVEN, STEP, tent

# ---------- Nhân vật chibi ----------
CAP = {0: '.....kkkkk......', 1: '....kwwwwwk.....', 2: '...kwwwwwwwk....', 3: '..krrrrrrrrrk...'}
TURBAN = {0: '...kkkkrkkkk....', 1: '..kwwwkrkwwwk...', 2: '.kwwwwwrwwwwwk..', 3: '.kwwwwwwwwwwwk..', 4: '..kkkkkkkkkkk...',
          5: '..kbssskssksk...', 6: '..kbssskssksk...', 7: '..kbsbbbbbbsk...', 8: '..kbbbbbbbbbk...'}
TALL = {0: '...kkkkkkkkk....', 1: '...krwrwrwrk....', 2: '...kwwwwwwwk....', 3: '...krrrrrrrk....', 4: '...kbsssssssk...',
        5: '...kbsskssksk...', 6: '...kbsskssksk...', 7: '...kbsssssssk...', 8: '...kkssssssk....'}
CROWN = {0: '...krkkrkkrk....', 1: '...krrrrrrrk....', 2: '..kbbbbbbbbbk...', 3: '..kbbbbbbbbbk...', 4: '..kbbsssssssk...',
         5: '..kbbskkskksk...', 6: '..kbbsskssksk...', 7: '..kbsbbbbbbsk...', 8: '..kbbbbbbbbbk...'}
GASPAR = palette('8a5ac0', 'fcd060', 'fffaf4', '5c3a94', 'd8a8e0')
MELCHIOR = palette('f4ecd8', 'e0483c', '4a2c22', '1f7a68', '5cc0a0')
BALTHASAR = palette('f0a038', 'fce088', '2a1a24', 'c05028', 'fcd08c', 'a86a48')
HEROD = palette('fcd060', 'fcc840', '2a1a24', 'a02c3c', '6c3c84')
PRIEST = palette('fffaf0', 'fcd060', 'e4e0e0', '3c6cb0', 'f8f0dc')
SCRIBE = palette('c8b494', '5a6a8c', '6a5044', '54627c', 'd8ccb0')
WISE = {'gaspar': (GASPAR, CAP), 'melchior': (MELCHIOR, TURBAN), 'balthasar': (BALTHASAR, {**SHAVEN, **TALL})}


def crowd(colours, hat):
    """Như people(), nhưng giữ được mũ riêng của từng người; bàn tay cùng màu da."""
    point = {**hat, **POINT}
    for i in range(7, 9):
        if i in hat:
            point[i] = hat[i]
    if hat.get(9) == SHAVEN[9]:
        point.update({9: SHAVEN[9][:10] + 'kkkkk.', 10: SHAVEN[10][:10] + 'kmssk.', 11: SHAVEN[11][:9] + 'kmmssk.', 12: SHAVEN[12][:8] + 'kmmmkk..'})
    frames = [figure(colours, hat), figure(colours, hat, 1), figure(colours, {**hat, **STEP[0]}), figure(colours, {**hat, **STEP[1]}, 1),
              figure(colours, hat, 0, True), figure(colours, hat, 1, True), figure(colours, point), figure(colours, point, 1)]
    plain, skin = hx('eeb07c')[0], hx(colours['s'])[0]
    for a in frames:
        a[(a[..., :3] == plain).all(axis=2)] = (*skin, 255)
    return frames


def reading():
    """Kinh sư mở cuộn sách ngôn sứ."""
    frames = []
    for a in crowd(SCRIBE, {})[:2]:
        for y in range(10, 18):
            for x in range(11, 23):
                edge = y in (10, 17) or x in (11, 22)
                put(a, x, y, INK if edge else 'd8b070' if x in (12, 21) else 'fff4d8')
        for y in (12, 14):
            stroke(a, (14, y), (19, y), '8a6a50')
        for x in (11, 22):
            put(a, x, 14, 'eeb07c'); put(a, x, 15, 'eeb07c')
        frames.append(a)
    return frames


CHILD_JESUS = '''..kkkk..
.khhhhk.
khhssssk
khskssks
khssssss
.kksssk.
.kyyyyk.
kyyyyyyk
kyyyyysk
.kyyyyk.
..kkkk..'''.split()


def mary_child(t):
    """Bà Ma-ri-a ngồi ghế, bế Hài Nhi trong lòng; khung 32×40."""
    a = np.zeros((40, 32, 4), np.uint8); shadow(a, 14, 10, 2, 37.5)
    for x in (8, 17):
        for y in range(28, 38):
            for q in range(3):
                put(a, x + q, y, INK if q != 1 else '9c6540')
    for y in range(26, 30):
        for x in range(6, 21):
            put(a, x, y, INK if y in (26, 29) or x in (6, 20) else 'b47c4c')
    rows = red_sea.MOSES[:14]
    for i, row in VEIL.items():
        rows[i] = row
    if t:
        rows = ['.' * 16] + rows[:7] + rows[8:]
    over(a, sprite(rows + SEATED, MARY, 32, 40, 3, 12), 0, 0)
    nimbus(a, 9.5, 15.5 + t, 7.5)
    b = sprite(CHILD_JESUS, dict(k=INK, h='7a4a30', s='fcd0a4', y='fff8e8'), 32, 40, 15, 22)
    ring = np.zeros_like(a); nimbus(ring, 18.5, 23.5, 5); over(a, ring, 0, 0)
    over(a, b, 0, 0)
    for y in (29, 30):  # tay mẹ đỡ con
        put(a, 14, y, 'f4bc8a'); put(a, 15, y, 'f4bc8a'); put(a, 16, y, 'f4bc8a')
    return a


def camel(s, lift, swing, cloth, g='a87848 c89860 e4bc80'):
    """Lạc đà một bướu nhìn ngang, đầu bên phải, trong khung 48×56."""
    far = g.split()[0]; near = g.split()[1]
    for x, k, d in ((15, far, -swing), (30, far, swing), (11, near, swing), (26, near, -swing)):
        s.line([(x, 38 - lift), (x, 45 - lift), (x + d, 52)], k, 3); s.line([(x + d - 1, 53), (x + d + 2, 53)], '6a4630')
    s.line([(7, 34 - lift), (5, 38 - lift), (5, 42 - lift)], far, 2)
    s.poly([(26, 40 - lift), (28, 32 - lift), (34, 31 - lift), (36, 24 - lift), (37, 19 - lift), (42, 20 - lift), (41, 28 - lift), (38, 35 - lift), (33, 40 - lift)], g, .6)
    s.oval(20, 36 - lift, 13.5, 6.4, g); s.oval(19, 30 - lift, 8, 6, g)
    s.line([(37, 18 - lift), (36, 15 - lift)], near, 2)
    s.oval(40, 19 - lift, 4.4, 3, g); s.oval(44, 20 - lift, 2.6, 2, 'e4bc80 f4d8a8')
    dark, light = cloth
    s.poly([(10, 29 - lift), (28, 29 - lift), (29, 39 - lift), (9, 39 - lift)], f'{dark} {light}', .8)
    s.line([(9, 39 - lift), (29, 39 - lift)], 'fcd060'); s.line([(10, 36 - lift), (28, 36 - lift)], 'fcd060')
    s.outline()
    s.dot(41, 18 - lift, INK); s.dot(45, 19 - lift, INK)
    s.line([(42, 17 - lift), (42, 21 - lift)], 'c2413f'); s.line([(41, 22 - lift), (27, 29 - lift)], 'c2413f')


CLOTHS = {'gaspar': ('7c2c5c', 'b04478'), 'melchior': ('a03428', 'd85840'), 'balthasar': ('1f5a80', '3c88b0')}


def camel_rider(who, t):
    a = np.zeros((56, 48, 4), np.uint8); shadow(a, 21, 17, 2.4, 53); lift = t % 2
    s = Stamp(48, 56); camel(s, lift, (0, 2, 0, -2)[t], CLOTHS.get(who, ('a03428', 'd85840')))
    over(a, s.a, 0, 0)
    if who in WISE:
        colours, hat = WISE[who]
        rows = figure(colours, hat)[2:15, 4:20]
        seat = sprite(['.kuummmmmmmkk...', '.kuummmmmmmmmk..', '.kuuummmmmmmmmk.', '..kkkkmmmmmmmmk.', '.....kmmmmmmmmk.', '......kkkkkkkkk.'], colours, 16, 8)
        over(a, rows, 10, 11 - lift); over(a, seat, 10, 24 - lift)
    return a


def sleeper(who, t):
    """Nằm ngủ, đắp chăn, đầu bên trái; khung 32×16."""
    colours, _ = WISE[who]; a = np.zeros((16, 32, 4), np.uint8); shadow(a, 16, 14, 2, 13.5)
    s = Stamp(32, 16); up = int(t > 3); skin = colours['s']
    s.oval(6, 10, 5, 3.4, 'd8c8b0 f8ecd8')
    s.oval(19, 9 - up * .5, 10.5, 4.6 + up * .5, f"{colours['u']} {colours['m']}")
    s.oval(7.5, 7, 4.2, 4, skin)
    s.oval(5, 6, 2.6, 4, colours['w'])
    s.outline()
    s.line([(8, 6), (9, 6)], INK)
    if who != 'balthasar':
        s.line([(8, 9), (11, 9)], colours['b'], 2)
    for x in (15, 21, 27):
        s.line([(x, 6), (x, 12)], colours['r'])
    over(a, s.a, 0, 0)
    return a


# ---------- Đồ vật ----------
def twinkle(a, x, y, t, turn):
    k = (t + turn) % 8
    if k < 4:
        put(a, x, y, 'fffdf0')
        if k in (1, 2):
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                put(a, x + ox, y + oy, 'fff0a0')


def gold(t):
    a = np.zeros((16, 16, 4), np.uint8); shadow(a, 7.5, 7, 1.6, 14); s = Stamp(16, 16)
    s.poly([(2, 4), (13, 4), (13, 7), (2, 7)], '7a3c2c a85838', .8)
    for x, y in ((4, 7), (7, 6), (10, 7), (12, 7), (5, 6), (9, 6)):
        s.oval(x, y, 1.6, 1.4, 'f0a830 fce070')
    s.poly([(2, 8), (13, 8), (13, 13), (2, 13)], '8a4630 b8683c', .7); s.line([(2, 10), (13, 10)], 'fcd060'); s.outline()
    s.dot(7, 10, INK); s.dot(8, 10, INK); over(a, s.a, 0, 0); twinkle(a, 5, 4, t, 0); twinkle(a, 11, 5, t, 4)
    return a


def jar(t, body, lid, smoke):
    a = np.zeros((16, 16, 4), np.uint8); shadow(a, 7.5, 6, 1.6, 14); s = Stamp(16, 16)
    s.oval(7.5, 10, 4.6, 3.8, body); s.poly([(6, 5), (9, 5), (9, 7), (6, 7)], lid, .5); s.oval(7.5, 4.6, 2.8, 1.4, lid)
    s.line([(4, 10), (11, 10)], lid.split()[-1]); s.outline(); over(a, s.a, 0, 0); twinkle(a, 6, 8, t, smoke)
    return a


def star(t, tail=True):
    """Ngôi sao dẫn đường, khung 40×48, tia dài rủ xuống."""
    a = np.zeros((48, 40, 4), np.uint8); y, x = np.mgrid[0:48, 0:40].astype(float); bay = np.tile(B, (12, 10))
    k = 1 + .1 * math.sin(phase(t)); d = np.hypot(x - 19.5, y - 17.5)
    for rad, alpha, col in ((16, 60, 'fff0a0'), (11, 100, 'ffe070'), (7, 150, 'fff6c8')):
        a[(d < rad * k) & (bay < (rad * k - d) / rad * 1.5)] = (*hx(col)[0], alpha)
    dx, dy = np.abs(x - 19.5), y - 17.5
    low = 27 if tail else 13
    arm = np.where(dy < 0, 14, low) * k
    a[(dx <= 2.6 * (1 - np.abs(dy) / arm)) & (np.abs(dy) < arm)] = (*hx('fce070')[0], 255)
    a[(np.abs(dy) <= 2.6 * (1 - dx / (13 * k))) & (dx < 13 * k)] = (*hx('fce070')[0], 255)
    a[(np.abs(dx - np.abs(dy)) < .9) & (d < 7.5 * k)] = (*hx('fce070')[0], 255)
    a[d < 3.4] = (*hx('fff6c8')[0], 255); a[(dx <= 1) & (np.abs(dy) < 8)] = (*hx('fffdf0')[0], 255); a[(np.abs(dy) <= 1) & (dx < 7)] = (*hx('fffdf0')[0], 255)
    return a


# ---------- Nền chibi ----------
HALL = {
    'day': dict(wall='c8a890 dcc0a0 ecd8b8', line='a88468', pillar=('fff6e4', 'd8c4b0'), floor='b08c84', tile='94706c', rug='a83238', hem='fcd060', sky='98c9e2', drape='8a3c6c'),
    'night': dict(wall='4a3a5c 64506c 84687c', line='3c2c4c', pillar=('a890a8', '7c6888'), floor='5c4860', tile='483850', rug='6c2438', hem='c89848', sky='1a2658', drape='4c2850'),
}


def palace(kind):
    """Phòng ngai của vua Hê-rô-đê; 'night' là lúc vua lén mời các nhà chiêm tinh, chỉ có đèn."""
    a = np.zeros((120, 90, 3), np.uint8); p = HALL[kind]; k = hx(INK)[0]
    y, x = np.mgrid[0:120, 0:90].astype(float); bay = np.tile(B, (30, 23))[:, :90]
    wall = np.array(hx(p['wall'])); a[:] = wall[np.clip(np.floor(y / 52 * 2.4 + bay - .3), 0, 2).astype(int)]
    for q in range(6, 52, 8):
        a[q, :] = hx(p['line'])[0]
        for z in range(q // 8 % 2 * 7, 90, 14):
            a[q:q + 8, z] = hx(p['line'])[0]
    for wx in (21, 61):  # cửa sổ vòm
        m = (np.abs(x - wx - 3.5) <= 5) & (y >= 14) & (y < 34) & ((y > 19) | (np.hypot(x - wx - 3.5, y - 19) <= 5.5))
        a[m] = k; n = (np.abs(x - wx - 3.5) <= 4) & (y >= 15) & (y < 33) & ((y > 19) | (np.hypot(x - wx - 3.5, y - 19) <= 4.4))
        a[n] = hx(p['sky'])[0]
        if kind == 'night':
            a[19, wx + 2] = a[24, wx + 6] = a[28, wx + 3] = hx('fff6dc')[0]
    a[52:] = hx(p['floor'])[0]
    for q in range(52, 120, 10):
        a[q, :] = hx(p['tile'])[0]
    for q in range(-60, 150, 14):
        stroke(a, (45 + (q - 45) * .55, 52), (q, 119), p['tile'])
    for px in (2, 78):  # cột
        a[0:60, px:px + 10] = k; a[0:59, px + 1:px + 9] = hx(p['pillar'][0])[0]; a[0:59, px + 6:px + 9] = hx(p['pillar'][1])[0]; a[0:59, px + 3] = hx(p['pillar'][1])[0]
        a[55:63, px - 2:px + 12] = k; a[56:62, px - 1:px + 11] = hx(p['pillar'][0])[0]; a[60:62, px - 1:px + 11] = hx(p['pillar'][1])[0]
    top = (y < 9 + 4 * np.abs(np.sin(x * math.pi / 18)))  # rèm
    a[top] = k; a[y < 8 + 4 * np.abs(np.sin(x * math.pi / 18))] = hx(p['drape'])[0]; a[(y < 2)] = hx(p['hem'])[0]; a[2] = k
    for q in range(3):  # bậc ngai
        y0, half = 54 + q * 4, 19 + q * 4
        a[y0:y0 + 5, 45 - half:45 + half] = k; a[y0 + 1:y0 + 4, 46 - half:44 + half] = hx(p['pillar'][q > 0])[0]
    rug = (y >= 54) & (np.abs(x - 44.5) < 8 + np.maximum(y - 66, 0) * .2)
    a[rug] = hx(p['rug'])[0]; a[rug & (np.abs(x - 44.5) > 6.5 + np.maximum(y - 66, 0) * .2)] = hx(p['hem'])[0]
    for q in (58, 62):
        a[q, 37:53] = k
    a[22:56, 33:57] = k; a[23:55, 34:56] = hx(p['hem'])[0]; a[27:52, 37:53] = k; a[28:51, 38:52] = hx(p['rug'])[0]  # lưng ngai
    for px in (33, 54):
        disc(a, px + 1, 21, 3, 3, INK); disc(a, px + 1, 21, 2, 2, p['hem'])
    disc(a, 44.5, 21, 4, 4, INK); disc(a, 44.5, 21, 3, 3, p['hem']); disc(a, 44.5, 21, 1.2, 1.2, 'd84848')
    if kind == 'night':
        for px in (17, 72):  # chân đèn
            d = np.hypot(x - px, y - 48); m = (d < 15) & (bay < (15 - d) / 15 * .9); a[m] = hx('c88858')[0]
            m = (d < 9) & (bay < (9 - d) / 9 * 1.2); a[m] = hx('f4c070')[0]
            a[51:70, px] = k; a[69:71, px - 3:px + 4] = k; disc(a, px, 50, 3.4, 1.8, INK); disc(a, px, 47, 1.6, 2.6, 'fcd468'); disc(a, px, 48, .8, 1.3, 'fffbe0')
    return a


def rooftop():
    """Sân thượng phương Đông trong đêm, nhìn ra thành có mái vòm."""
    a = np.zeros((120, 90, 3), np.uint8); night = hx('0d1238 141c4c 1e2c66 2e4284 4a5c9c'); k = hx(INK)[0]
    for y in range(74):
        for x in range(90):
            a[y, x] = night[int(np.clip(y / 72 * 4.2 + B[y % 4, x % 4] - .5, 0, 4))]
    stars(a, 17, 90, 52)
    for x, w, h, dome in ((0, 14, 12, 0), (13, 12, 18, 1), (26, 10, 9, 0), (37, 16, 13, 1), (54, 9, 20, 0), (62, 14, 11, 1), (77, 13, 16, 0)):
        if dome:
            disc(a, x + w / 2 - .5, 72 - h, w / 2 - 1, 6, '1a2450'); a[72 - h - 9:72 - h - 5, x + w // 2] = hx('1a2450')[0]
        a[72 - h:74, x:x + w] = hx('1a2450')[0]; a[72 - h, x:x + w] = hx('4458a0')[0]
        for q in range(x + 3, x + w - 2, 4):
            if (q * 7 + h) % 3:
                a[72 - h + 4:72 - h + 7, q] = hx('fcd468')[0]
    a[72:80] = k; a[73:79] = hx('7c6c98')[0]; a[73] = hx('a898bc')[0]  # lan can
    for x in range(2, 90, 12):
        a[66:74, x:x + 7] = k; a[67:74, x + 1:x + 6] = hx('7c6c98')[0]; a[67, x + 1:x + 6] = hx('a898bc')[0]
    a[80:] = hx('584c74')[0]
    for q in range(80, 120, 8):
        a[q] = hx('483c64')[0]
        for x in range(q // 8 % 2 * 9, 90, 18):
            a[q:q + 8, x] = hx('483c64')[0]
    for x, y in ((8, 92), (80, 90)):  # chậu cây
        disc(a, x, y, 5, 4.5, INK); disc(a, x, y, 4, 3.5, '9c5848')
        for q in (-5, -2, 2, 5):
            stroke(a, (x, y - 4), (x + q, y - 12 + abs(q) // 2), '4c8070')
    return a


def at_night(a, seed, horizon):
    """Đổi một nền ban ngày sang ban đêm: nhuộm xanh, thay bầu trời."""
    sky = (a[..., 2].astype(int) > a[..., 0] + 20) & (np.arange(120)[:, None] < horizon)
    out = np.clip(a * np.array([.36, .46, .72]) + np.array([10, 14, 34]), 0, 255).astype(np.uint8)
    night = np.array(hx('0d1238 141c4c 1e2c66 2e4284')); y, _ = np.mgrid[0:120, 0:90]
    v = np.clip(np.floor(y / horizon * 3.4 + np.tile(B, (30, 23))[:, :90] - .5), 0, 3).astype(int)
    full = night[v].astype(np.uint8); stars(full, seed, 60, horizon); out[sky] = full[sky]
    return out


def home():
    """Trong ngôi nhà ở Bê-lem ban đêm, có cửa sổ và đèn dầu."""
    a = np.zeros((120, 90, 3), np.uint8); k = hx(INK)[0]; y, x = np.mgrid[0:120, 0:90].astype(float); bay = np.tile(B, (30, 23))[:, :90]
    lit = 1.1 - np.hypot(x - 45, (y - 60) * .9) / 78
    a[:] = np.array(hx('5c4048 7c584c a47c58 c8a070 e0c08c'))[np.clip(np.floor(lit * 4 + (bay - .5) * .7 + .2), 0, 4).astype(int)]
    r = np.random.RandomState(6)
    for _ in range(46):
        px, py = r.randint(0, 84), r.randint(14, 54); a[py, px:px + 4] = hx('8c6450')[0]
    for q in range(3):  # xà nhà
        a[3 + q * 0:9, :] = k
    a[4:8] = hx('7e5034')[0]; a[4] = hx('b88454')[0]
    for px in range(6, 90, 16):
        a[8:13, px:px + 5] = k; a[8:12, px + 1:px + 4] = hx('7e5034')[0]
    a[18:42, 52:76] = k; a[20:40, 54:74] = hx('7e5034')[0]  # cửa sổ thấy ngôi sao
    view = np.zeros((18, 18, 3), np.uint8); view[:] = hx('16225a')[0]; stars(view, 3, 12, 17); a[21:39, 55:73] = view
    for q in range(-6, 7):
        put(a, 64, 28 + q, 'fce070'); put(a, 64 + q, 28, 'fce070')
    for q in range(6):
        put(a, 64, 34 + q - 1, 'fce070')
    disc(a, 64, 28, 2.5, 2.5, 'fffbe0')
    a[26:29, 10:36] = k; a[27, 10:36] = hx('a87448')[0]  # kệ
    for px, col in ((14, 'b8683c'), (22, '5c8ca0'), (30, 'c89850')):
        disc(a, px, 22, 3.4, 4, INK); disc(a, px, 22, 2.4, 3, col); a[17:19, px - 1:px + 2] = k
    floor = y > 56
    a[floor] = np.array(hx('6c4c4c 8c6454 ac8060 c89c70'))[np.clip(np.floor((lit + .05) * 3.4 + (bay - .5) * .6), 0, 3).astype(int)][floor]; a[56] = k
    for q in range(66, 120, 11):
        a[q] = np.where(bay[q][:, None] < .7, hx('7c584c')[0], a[q])
    rug = ((x - 45) / 36) ** 2 + ((y - 90) / 22) ** 2
    a[rug <= 1] = hx('7c2c3c')[0]; a[rug <= .88] = hx('b84848')[0]; a[(rug <= .7) & (rug > .6)] = hx('fcd060')[0]; a[rug <= .3] = hx('c86050')[0]; a[(rug <= .3) & (rug > .24)] = hx('fcd060')[0]
    for px, py in ((8, 40),):  # đèn
        d = np.hypot(x - px, y - py); m = (d < 12) & (bay < (12 - d) / 12 * 1.2); a[m] = hx('fce098')[0]
        disc(a, px, py + 3, 4, 2, INK); disc(a, px, py + 3, 3, 1.2, 'b8683c'); disc(a, px, py - 1, 1.6, 2.6, 'fff6c8')
    return a


def camp():
    """Lều trại giữa đồng cát ban đêm."""
    a = np.zeros((120, 90, 3), np.uint8); night = hx('0d1238 141c4c 1e2c66 2e4284')
    for y in range(60):
        for x in range(90):
            a[y, x] = night[int(np.clip(y / 46 * 3.4 + B[y % 4, x % 4] - .5, 0, 3))]
    stars(a, 23, 70, 38); sy, sx = np.mgrid[0:120, 0:90]
    a[(np.hypot(sx - 74, sy - 14) <= 6) & (np.hypot(sx - 71, sy - 12) > 5.6)] = hx('fff0c0')[0]
    ground(a, 52, '5c5878', ('4c4868', '706c8c'), 14, 260)
    for x in range(90):
        for base, amp, f, col, edge in ((42, 5, .06, '3c4070', '5c6498'), (50, 4, .08, '4c4c74', '747aa4')):
            top = int(base - amp * math.sin(x * f + base)); a[top:58, x] = hx(col)[0]; a[top, x] = hx(edge)[0]
    for x, y in ((6, 32), (48, 34)):
        b = tent().astype(float); b[..., :3] = b[..., :3] * np.array([.55, .55, .8]) + np.array([14, 12, 26]); over(a, np.clip(b, 0, 255).astype(np.uint8), x, y)
    small_rock(a, 82, 108, '24284c', '545a84', '8088b0', '4c4868'); small_rock(a, 8, 112, '24284c', '545a84', '8088b0', '4c4868')
    return a


# ---------- Tranh toàn cảnh ----------
RAMPS = {  # mũ, áo, áo choàng, da, râu, dải mũ, tấm phủ lạc đà
    'gaspar': ('5c3a94 8a5ac0 b48ce0', 'a878c0 d8a8e0 f4d4f8', '3c2468 5c3a94 7c58b8', 'd89060 f4bc8a fcd8b0', 'c8c0c8 f0ece8 ffffff', 'fcd060', '7c2c5c b04478 d06c98'),
    'melchior': ('c8b894 f4ecd8 ffffff', '3c9880 5cc0a0 90e0c4', '145448 1f7a68 349c84', 'd08858 eeb07c fcd0a0', '2f1c1a 4a2c22 6b4230', 'e0483c', 'a03428 d85840 f08058'),
    'balthasar': ('c87020 f0a038 fcc868', 'e0a860 fcd08c ffe8b8', '943818 c05028 dc7844', '7c4830 a86a48 c88860', '1c1018 2a1a24 3c2834', 'fce088', '1f5a80 3c88b0 68b0d0'),
}


def big_rider(who, t, i):
    """Nhà chiêm tinh cưỡi lạc đà đi sang phải, khung 76×98."""
    hat, robe, mantle, skin, beard, band, cloth = RAMPS[who]; g = '8c5c38 b07c48 cc9c60 e8c488'
    s = Stamp(76, 98); ph = phase(t) + i * 2.1; b = round(.8 + .8 * math.sin(ph * 2)); w = 4 * math.sin(ph)
    for x, sg, k in ((25, -1, '8c5c38'), (47, 1, '8c5c38'), (20, 1, 'b07c48'), (42, -1, 'b07c48')):
        s.line([(x, 66 + b), (x + sg * w * .4, 80), (x + sg * w, 94)], k, 4); s.line([(x + sg * w - 2, 95), (x + sg * w + 3, 95)], '5e3a28', 2)
    s.line([(12, 60 + b), (8, 68 + b), (8, 76 + b)], 'b07c48', 2)
    s.poly([(42, 72 + b), (46, 58 + b), (54, 54 + b), (57, 42 + b), (59, 33 + b), (66, 35 + b), (65, 50 + b), (60, 62 + b), (52, 71 + b)], g, .75 - np.abs(s.x - 58) / 30)
    s.oval(32, 62 + b, 21, 11, g); s.oval(30, 50 + b, 12, 9, g)
    s.line([(58, 32 + b), (56, 27 + b)], 'b07c48', 3); s.oval(63, 33 + b, 7, 4.6, g); s.oval(69, 35 + b, 4, 3, 'cc9c60 e8c488 f8e0b4')
    s.poly([(17, 48 + b), (43, 48 + b), (46, 68 + b), (14, 68 + b)], cloth, .8 - (s.y - 48 - b) / 34)
    for q in (62, 67):
        s.line([(15, q + b), (45, q + b)], 'fcd060')
    for q in range(16, 46, 4):
        s.line([(q, 69 + b), (q, 71 + b)], 'fcd060')
    # người cưỡi
    s.poly([(22, 26 + b), (36, 26 + b), (42, 44 + b), (44, 54 + b), (34, 56 + b), (18, 52 + b)], robe, .9 - (s.x - 20) / 40 + np.sin(s.x * .9) * .12)
    s.poly([(20, 25 + b), (28, 25 + b), (24, 40 + b), (24, 58 + b), (12, 56 + b), (16, 38 + b)], mantle, .3 + (s.x - 12) / 26 + np.sin(s.x * .8) * .14)
    s.poly([(30, 30 + b), (36, 30 + b), (47, 40 + b), (45, 44 + b), (32, 40 + b)], robe, .75); s.oval(47, 42 + b, 2.6, 2.4, skin)
    s.oval(30, 18 + b, 7.4, 8, skin)
    if who != 'balthasar':
        s.poly([(25, 20 + b), (30, 22 + b), (38, 19 + b), (38, 28 + b), (33, 34 + b), (26, 28 + b)], beard, .5 + np.sin(s.x * 1.2) * .3)
    if who == 'gaspar':
        s.poly([(20, 14 + b), (23, 5 + b), (29, 1 + b), (35, 5 + b), (38, 13 + b), (27, 13 + b), (24, 27 + b), (18, 27 + b)], hat, .9 - (s.x - 18) / 30); s.line([(22, 13 + b), (38, 13 + b)], band, 2)
    elif who == 'melchior':
        s.oval(23, 20 + b, 3, 7, beard); s.oval(29, 8 + b, 11, 6, hat); s.line([(20, 10 + b), (30, 3 + b)], band); s.line([(28, 13 + b), (38, 7 + b)], band); s.oval(31, 7 + b, 1.8, 2, 'c83038 f07060')
    else:
        s.oval(23, 18 + b, 2.6, 6, beard); s.poly([(21, 2 + b), (38, 2 + b), (37, 12 + b), (22, 12 + b)], hat, .9 - (s.x - 20) / 36); s.line([(22, 12 + b), (37, 12 + b)], band, 2); s.line([(21, 3 + b), (38, 3 + b)], band)
    s.outline()
    s.line([(34, 16 + b), (34, 18 + b)], INK); s.dot(63, 31 + b, INK); s.dot(64, 31 + b, INK); s.dot(71, 34 + b, INK)
    s.line([(66, 30 + b), (66, 37 + b)], 'c2413f'); s.line([(65, 37 + b), (48, 42 + b)], 'c2413f')
    return s


SANDS = {
    'day': dict(sky='5a9cc8 84bcd8 b4d8e0 e0e4d0 f8e4b4', far='c09878 d8b48c e8cca0', dune='b47c50 d09c64 e4b878 f4d498 fce8b8', shade='a06c50', sun='fffbe0'),
    'dawn': dict(sky='3c4488 7460a0 b87ca4 e89c94 fcc48c fce4b0', far='6c5484 8c6c94 b08ca0', dune='6c4868 94607c c0808c e4a894 fcd0a4', shade='5c4068', sun='fff4c0'),
}


def caravan(t, homeward=False):
    """Trang 3: đoàn lạc đà băng qua sa mạc. Trang 15: đi về hướng ngược lại lúc bình minh."""
    c = C(); ph = phase(t); k = SANDS['dawn' if homeward else 'day']; x = np.arange(W)
    c.paint(Y < 150, k['sky'], Y / 128 + (fbm(41, 60, 26) - .5) * .2)
    sx, sy = (136, 104) if homeward else (142, 34)
    glow(c, sx, sy, (52 if homeward else 34) + 1.5 * math.sin(ph), 'fcd08c fce4a8 fff0c8' if homeward else 'e8ecd0 f8f0c8 fff8d8', 1.)
    c.paint(np.hypot(X - sx, Y - sy) < 12, k['sun'], 0. * X)
    for base, amp, f, sh in ((122, 9, .045, 1), (134, 7, .06, 4)):
        top = base - amp * np.sin(x * f + sh); c.paint(Y >= top, k['far'], .95 - (Y - top) / 34 + (fbm(sh, 18, 5) - .5) * .3 - (sh > 1) * .2)
    for base, amp, f, sh, sd in ((152, 10, .032, .5, 7), (172, 8, .03, 2.4, 9), (214, 9, .028, 4.4, 12)):
        top = base - amp * np.sin(x * f + sh); lit = np.cos(x * f + sh)
        c.paint(Y >= top, k['dune'], .92 - (Y - top) / 74 + lit * .12 + np.sin(Y * .9 + np.sin(X * .09) * 2.4) * .05 + (fbm(sd, 20, 4) - .5) * .25)
        c.paint((Y >= top) & (Y < top + 1.5), k['dune'].split()[-1], 0. * X)
    order = (('balthasar', 34, 184), ('melchior', 86, 194), ('gaspar', 142, 204))
    for i, (who, px, py) in enumerate(order):
        px = W - px if homeward else px
        c.paint((((X - px + (8 if homeward else -2)) / 32) ** 2 + ((Y - py + 2) / 4) ** 2 <= 1) & (BAY < .8), k['shade'], 0. * X)
        big_rider(who, t, i).on(c, px, py, homeward)
    for q in range(3):  # cỏ khô phía trước
        for o in (-4, -2, 0, 2, 4):
            gx, gy = (20, 92, 160)[q], (230, 234, 228)[q]; c.line([(gx, gy), (gx + o * 1.5, gy - 8 + abs(o))], '8c7444' if not homeward else '5c4464')
    return c.a


def big_star(c, t, cx, cy, reach, beam_to=None, half=20):
    """Ngôi sao trong toàn cảnh; [beam_to] là nơi luồng sáng chiếu xuống."""
    k = 1 + .05 * math.sin(phase(t))
    if beam_to:
        v = np.clip((Y - cy) / (beam_to - cy), 0, 1); w = 3 + half * v
        m = (Y > cy) & (Y < beam_to) & (np.abs(X - cx) < w); c.a[m & (BAY < .62 - .22 * v)] = hx('f4d890')[0]; c.a[m & (np.abs(X - cx) < w * .5) & (BAY < .5)] = hx('fff0b8')[0]
    glow(c, cx, cy, 40 * k, '3c5090 7c84b0 d8c898 fce8a8 fff8d8')
    dx, dy = np.abs(X - cx), Y - cy; arm = np.where(dy < 0, reach, reach * 1.9) * k
    for wide, col in ((5, 'fce070'), (2.6, 'fffbe0')):
        c.a[(dx <= wide * (1 - np.abs(dy) / arm)) & (np.abs(dy) < arm)] = hx(col)[0]
        c.a[(np.abs(dy) <= wide * (1 - dx / (reach * k))) & (dx < reach * k)] = hx(col)[0]
    c.a[(np.abs(dx - np.abs(dy)) < 1.2) & (np.hypot(dx, dy) < reach * .55)] = hx('fff0a0')[0]


def big_house(c, x, y, w, h, door=None, windows=(), near=False):
    wall = '3c3c68 5c5884 8480a4 a8a0b8' if not near else '7c5c64 a87c68 d0a47c ecc898'
    c.paint((X >= x - 1) & (X <= x + w) & (Y >= y - h - 5) & (Y <= y), INK, 0. * X)
    c.paint((X >= x) & (X < x + w) & (Y >= y - h) & (Y < y), wall, .85 - (X - x) / w * .5 + (noise(int(x + 99), 7, 3) - .5) * .35)
    c.paint((X >= x) & (X < x + w) & (Y >= y - h - 4) & (Y < y - h - 1), wall.split()[-1], 0. * X)
    for wx in windows:
        c.paint((X >= x + wx - 1) & (X < x + wx + 8) & (Y >= y - h + 9) & (Y < y - h + 19), INK, 0. * X)
        c.paint((X >= x + wx) & (X < x + wx + 7) & (Y >= y - h + 10) & (Y < y - h + 18), 'f0a850 fcd468 fff0a8', .9 - (Y - y + h - 10) / 12)
    if door is not None:
        m = (np.abs(X - x - door) < 9) & (Y >= y - 26) & (Y < y); c.paint(m, INK, 0. * X)
        c.paint((np.abs(X - x - door) < 7.5) & (Y >= y - 24) & (Y < y), 'e89c48 fcd468 fff4c0', .4 + (Y - y + 24) / 30)


def star_over_house(t):
    """Trang 11: ngôi sao dừng trên nơi Hài Nhi ở, ba nhà chiêm tinh vui mừng."""
    c = C(); ph = phase(t)
    night_sky(c, t, 37, 130, 170); far_hills(c, 4, 128)
    c.paint(Y >= 150, '2c3058 444670 645e80 8c7c8c', .6 - (Y - 150) / 150 + (fbm(18, 16, 5) - .5) * .5)
    big_star(c, t, 92, 42, 24, 112, 24)
    for x, y, w, h, wins in ((-8, 158, 34, 30, (16,)), (22, 152, 30, 22, (10,)), (138, 154, 28, 24, (9,)), (158, 162, 34, 36, (8,))):
        big_house(c, x, y, w, h, None, wins)
    big_house(c, 58, 166, 68, 50, 34, (7, 53), True)
    d = np.hypot((X - 92) * .8, (Y - 168) * 1.5) + math.sin(ph); c.a[(Y >= 166) & (d < 52) & (BAY < (52 - d) / 46)] = hx('e8b878')[0]
    for i, (who, x, y, arms) in enumerate((('melchior', 48, 224, 2), ('gaspar', 92, 232, 2), ('balthasar', 136, 224, 1))):
        hat, robe, mantle, skin, *_ = RAMPS[who]; y -= (t + i * 3) % 8 // 4
        c.paint(((X - x) / 17) ** 2 + ((Y - y) / 3.6) ** 2 <= 1, '1c1c3c 2c2c50', .3)
        big_shepherd(hat, robe, mantle, arms=arms).on(c, x, y, tint='fff0b4', amount=.12)
    return c.a


# ---------- Avatar và bìa ----------
def bust(c, robe, mantle, cloth, back):
    c.paint(X < 48, back, .15 + Y / 70, .9)
    c.poly([(0, 48), (5, 39), (14, 34), (34, 34), (43, 39), (47, 48)], robe, X / 52 + np.sin(X * .8) * .12)
    c.poly([(0, 48), (5, 39), (14, 33), (20, 48)], mantle, X / 20 + np.sin(X + Y * .3) * .15)
    c.paint(pm([(10, 14), (38, 14), (41, 34), (34, 40), (14, 40), (7, 34)]), cloth, .15 + X / 50 - (Y - 20) / 110 + np.sin((X - 24) * .55) * .13, .6)
    c.paint(el(24.5, 21, 10.8, 14.5), '2a1a30 4a3240', X / 60)
    c.paint(el(25, 21, 9, 12), '7a3f34 a85f45 cf8757 efb27a ffd49c', .12 + (X - 15) / 22 - (Y - 20) / 80, .45)


def look(c, brows, beard, smile):
    for x in (18, 28):
        c.line([(x, 18), (x + 4, 18)], '5a2c30')
        for y in (19, 20):
            c.line([(x, y), (x + 4, y)], 'fffaf0')
        c.line([(x + 2, 19), (x + 2, 20)], '3a1f1a'); c.line([(x + 3, 19), (x + 3, 20)], '3a1f1a'); c.px(x + 3, 19, 'fffaf0')
    for p in brows:
        c.line(p, beard.split()[1], 2 if not smile else 1)
    c.line([(25, 17), (25, 23)], 'ffdcae'); c.line([(24, 19), (23, 23)], 'a85f45'); c.line([(23, 24), (27, 24)], '8a4a3a')
    c.paint(pm([(15, 23), (18, 26), (21, 26), (29, 26), (32, 26), (35, 23), (35, 32), (31, 38), (25, 42), (19, 38), (15, 32)]), beard, (X - 13) / 24 + np.sin(X * 1.25 + np.sin(Y * .5)) * .17, .4)
    if smile:
        c.paint(el(25.5, 29, 4.2, 2.2) & (Y >= 28), '8a2f34 b84c50', (Y - 27) / 5); c.line([(22, 28), (29, 28)], 'fffaf0')
    else:
        c.line([(22, 29), (29, 29)], '8a2f34'); c.px(21, 30, '8a2f34'); c.px(30, 30, '8a2f34')


def magus_avatar():
    c = C(); bust(c, 'a878c0 d8a8e0 f4d4f8', '3c2468 5c3a94 7c58b8', '5c3a94 8a5ac0 b48ce0', '0d1238 1a2658 2e4284 4a64a2')
    for x, y in ((4, 6), (8, 22), (44, 26), (40, 3)):
        c.px(x, y, 'fff6dc')
    c.paint(pm([(12, 12), (15, 5), (24, 0), (33, 5), (37, 12)]), '5c3a94 8a5ac0 b48ce0', (X - 8) / 34)
    c.paint((Y >= 10) & (Y < 13) & (np.abs(X - 24.5) < 13), 'd89830 fcd060 fff0a8', (X - 12) / 26); c.paint(el(25, 11, 2, 2), '2c8c9c 8ce0e8', (X - 23) / 4)
    look(c, ([(18, 15), (22, 15)], [(28, 15), (32, 15)]), 'c8c0cc e8e4e8 ffffff', True)
    return c.a[:48, :48]


def scribe_avatar():
    c = C(); bust(c, 'a89c84 d8ccb0 f0e8d0', '3c4860 54627c 7484a0', '988468 c8b494 e8d8bc', '5c4458 84606c ac8480 d0a894')
    c.paint(el(24.5, 10, 13, 8) & (Y < 13), '988468 c8b494 e8d8bc', (X - 10) / 32); c.paint((Y >= 10) & (Y < 13) & (np.abs(X - 24.5) < 13), '4a5878 5a6a8c 8494b0', (X - 12) / 26)
    look(c, ([(18, 15), (22, 15)], [(28, 15), (32, 15)]), '4a3830 6a5044 8c7060 b09888', True)
    return c.a[:48, :48]


def herod_avatar():
    c = C(); bust(c, '4c2860 6c3c84 9058a8', '701c2c a02c3c c84c54', '1c1018 2a1a24 44303c', '5c1c30 7c2c3c a04448 c06858')
    c.paint(pm([(11, 13), (11, 1), (17, 7), (20, 0), (24, 6), (29, 0), (32, 7), (38, 1), (38, 13)]), 'c88820 f0b830 fce070 fff4b0', (X - 8) / 34)
    c.line([(11, 13), (38, 13)], '8c5418'); c.paint(el(24.5, 10, 2, 2), 'a02030 f06060', (X - 22) / 5)
    for x in (16, 33):
        c.paint(el(x, 10, 1.4, 1.4), '2c6ca0 7cc0e0', 0. * X + .7)
    look(c, ([(17, 14), (22, 17)], [(28, 17), (33, 14)]), '1c1018 2a1a24 44303c 644c58', False)
    return c.a[:48, :48]


def magi_cover():
    """Bìa 48×48: ba người cưỡi lạc đà trên đồi cát, ngôi sao lớn phía trên."""
    a = np.zeros((48, 48, 3), np.uint8); y, x = np.mgrid[0:48, 0:48].astype(float); bay = np.tile(B, (12, 12))
    night = np.array(hx('0f1640 182458 24346e 3c4c90 6a6cac')); a[:] = night[np.clip(np.floor(y / 36 * 4.4 + bay - .5), 0, 4).astype(int)]
    stars(a, 9, 24, 26); cx, cy = 24, 12; d = np.hypot(x - cx, y - cy)
    for rad, col in ((15, '7c84b0'), (10, 'd8c898'), (6, 'fce8a8')):
        a[(d < rad) & (bay < (rad - d) / rad * 1.5)] = hx(col)[0]
    dx, dy = np.abs(x - cx), y - cy
    arm = np.where(dy < 0, 10, 20); a[(dx <= 2.2 * (1 - np.abs(dy) / arm)) & (np.abs(dy) < arm)] = hx('fff0a0')[0]
    a[(np.abs(dy) <= 2.2 * (1 - dx / 10)) & (dx < 10)] = hx('fff0a0')[0]; a[d < 2.3] = hx('fffdf0')[0]
    for base, amp, col, edge in ((36, 3, '5c5490', '8880b8'), (41, 2, 'b08060', 'e8c088')):
        top = base - amp * np.sin(x * .13 + base); a[y >= top] = hx(col)[0]; a[(y >= top) & (y < top + 1)] = hx(edge)[0]
    for who, px, py in (('balthasar', -1, 21), ('melchior', 15, 23), ('gaspar', 31, 21)):  # thu nhỏ ba lần thành bóng đen, chừa màu mũ và tấm phủ
        b = camel_rider(who, 0)[1:55]; solid = (b[..., 3] == 255).reshape(18, 3, 16, 3).mean(axis=(1, 3)) > .42
        for q, z in zip(*np.nonzero(solid)):
            put(a, px + z, py + q, '1c1638')
        hat = 'b48ce0' if who == 'gaspar' else 'fff4dc' if who == 'melchior' else 'f0a038'
        for z in range(4, 8):
            put(a, px + z, py + 4, hat)
        for z in range(4, 9):
            put(a, px + z, py + 10, CLOTHS[who][1]); put(a, px + z, py + 11, CLOTHS[who][1])
    return a


if __name__ == '__main__':
    for name, draw in {'magi_caravan': caravan, 'magi_star': star_over_house, 'magi_homeward': lambda t: caravan(t, True)}.items():
        save(f'panoramas/{name}', [draw(t) for t in range(N)])
    save('avatars/magus', [magus_avatar()]); save('avatars/scribe', [scribe_avatar()]); save('avatars/herod', [herod_avatar()])
    save('covers/magi', [magi_cover()])
    for name, draw in {'palace_day': lambda: palace('day'), 'palace_night': lambda: palace('night'), 'rooftop_night': rooftop,
                       'hill_road_night': lambda: at_night(road(), 31, 32), 'house_night': home, 'camp_night': camp}.items():
        save(f'backgrounds/{name}', [draw()])
    for who, (colours, hat) in WISE.items():
        save(f'characters/{who}', crowd(colours, hat))
        save(f'characters/kneeling_{who}', kneeling(colours))
        save(f'characters/{who}_camel', [camel_rider(who, t) for t in range(4)])
        save(f'characters/{who}_asleep', [sleeper(who, t) for t in range(8)])
    save('characters/camel', [camel_rider(None, t) for t in range(4)])
    save('characters/herod', crowd(HEROD, CROWN))
    save('characters/priest', crowd(PRIEST, CAP))
    save('characters/scribe', crowd(SCRIBE, {}))
    save('characters/scribe_reading', reading())
    save('characters/mary_child', [mary_child(t) for t in (0, 1)])
    save('props/gift_gold', [gold(t) for t in range(8)])
    save('props/gift_incense', [jar(t, '2c6c8c 4c9cb8 8cd0dc', 'd89830 fce070', 2) for t in range(8)])
    save('props/gift_myrrh', [jar(t, '8c3c6c b85c8c e49cb8', 'b0b8c8 f0f4fc', 5) for t in range(8)])
    save('props/guiding_star', [star(t) for t in range(8)])
