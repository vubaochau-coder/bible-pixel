"""Tranh cho truyện "A-đam và E-và".

Chạy từ thư mục gốc của dự án: python3 tool/art/adam_eve.py
Cần numpy và pillow. Cảnh vườn nhìn xa dùng lại cây cối, muông thú và hai người của creation.py.

Trước khi có áo, hai người luôn đứng trong hoa cỏ cao ngang hông: hoa cỏ là một phần của
sprite, nên không cảnh nào có thể đặt họ mà thiếu nó.
"""
from creation import *  # noqa: F403  đặt khung vẽ 180×240
from red_sea import over, put, shadow, stroke

GRASS = '2f6b3a 468a40 68a848 93c456 c2dc74'
FLOWERS = ('fff6f0', 'f79ab0', 'fbd65a', 'd0a0ec')

# ---------- A-đam và E-và ----------
ADAM = '''....kkkkkkk.....
...khhhhhhhk....
..khjhhhhhhhk...
..khhhhhhhhhk...
..khhhsssssk....
..khhsskssksk...
..khhsskssksk...
..kkhsssssssk...
...kkssssskk....
...ktssssskkk...
..kstsssssksk...
..kstssssskssk..
..kstsssssksk...
..kkksssssskk...
...ktsssssk.....
...ktsssssk.....
...ktsssssk.....
...kkkkkkkk.....
...ksk.ksk......
...kkk.kkk......'''.split()
EVE = '''....kkkkkkk.....
...khhhhhhhk....
..khjjhhhhhhk...
..khjhhhhhhhk...
.khhhhsssssk....
.khhhsskssksk...
.khhhsskssksk...
.khjhhssssssk...
.khjhhsssskk....
.khhhhhsshkkk...
.khjhhhhhhksk...
.khjhhjhhhkssk..
.khhhhjhhhksk...
.khjhhhhhkkk....
.kkhhkhhssk.....
..kkktssssk.....
...ktsssssk.....
...kkkkkkkk.....
...ksk.ksk......
...kkk.kkk......'''.split()
# Khố và áo lá vả (St 3,7), rồi áo da (St 3,21): chỉ thay các dòng của thân.
LEAF = {
    'adam': {13: '..kkklglglgkk...', 14: '..kglglglglk....', 15: '..klglglglgk....', 16: '..kglklglkgk....', 17: '...kkkkkkkk.....'},
    'eve': {9: '.khhhhglgkkkk...', 10: '.khjhglglkksk...', 11: '.khjhlglgkkssk..', 12: '.khhhglglkksk...', 13: '.khjhlglgkkk....',
            14: '.kkhglglglk.....', 15: '..kglglglgk.....', 16: '..klgklglkgk....', 17: '...kkkkkkkk.....'}}
FUR = {
    'adam': {9: '...kfmmmsskkk...', 10: '..kffmmmmkksk...', 11: '..kfmmfmmkkssk..', 12: '..kfmmmmmmksk...', 13: '..kkrrrrrrkk....',
             14: '...kfmmfmmk.....', 15: '...kfmmmmmk.....', 16: '..kffmfmmfmk....', 17: '..kfkfkfkfkk....'},
    'eve': {9: '.khhhhmmmkkk....', 10: '.khjhhmmmmksk...', 11: '.khjhfmmfmkssk..', 12: '.khhhfmmmmksk...', 13: '.khjhrrrrrkk....',
            14: '.kkhfmmfmmk.....', 15: '..kffmmmmmk.....', 16: '..kfmmfmmfmk....', 17: '..kfkfkfkfkk....'}}
COLOURS = {
    'adam': dict(k=INK, h='5a3a2c', j='7a5238', s='eeb07c', t='c98a58', l='3f7d43', g='7cb850', m='94684a', f='5e3e30', r='c89a5c'),
    'eve': dict(k=INK, h='9a5230', j='c27a48', s='f4bc8a', t='d09464', l='3f7d43', g='7cb850', m='c4ac90', f='84644e', r='6e4030')}
BODIES = {'adam': ADAM, 'eve': EVE}
STEPS = ({18: '....ksk.........', 19: '....kkkksk......'}, {18: '........ksk.....', 19: '...ksk..kkk.....'})
UP = '''.kkk.
.kssk
.kssk
.kssk
.kssk
kssk.
kssk.
ssk..'''.split()


def tuft(a, seed, cx=11, base=22, half=9, tall=10, count=34):
    """Khóm hoa cỏ che trước người, thấp dần về hai bên."""
    r = np.random.RandomState(seed)
    g = GRASS.split()
    for x in range(cx - half + 2, cx + half - 1):  # lớp lá nền kín, để không hở chỗ nào
        top = base - int(tall * .72 * (1 - ((x - cx) / half) ** 4))
        for y in range(top, base):
            put(a, x, y, g[1 if (x + y * 2) % 5 else 0])
    for i in range(count):
        u = r.uniform(-1, 1)
        x, hgt, lean = cx + u * half, tall * (1 - .45 * u * u) * r.uniform(.6, .92), r.uniform(-1.6, 1.6)
        b = base - r.uniform(0, 2) * (1 - abs(u))
        stroke(a, (x, b), (x + lean, b - hgt), g[1 + i % 4])
        if i % 6 == 0:
            f = FLOWERS[i // 6 % 4]
            px, py = round(x + lean), round(b - hgt)
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                put(a, px + ox, py + oy, f)
            put(a, px, py, 'f0a030')


def person(who, dress=None, bob=0, pose=None, step=None, shut=False):
    rows = BODIES[who][:]
    for i, row in ({} if dress is None else dress[who]).items():
        rows[i] = row
    if shut:
        rows[5] = rows[5][:5] + rows[5][5:].replace('sskssk', 'ssssss')
        rows[6] = rows[6][:4] + 'sskkskk' + rows[6][11:]
    if pose in ('point', 'fruit'):
        for i, arm in ((9, 'kkkkk.'), (10, 'ssssk.'), (11, 'ssssk.'), (12, 'kkkkk.')):
            rows[i] = rows[i][:10] + arm
    if pose == 'up':
        for i in range(9, 13):
            rows[i] = rows[i][:10].replace('kk', 'sk') + '......'
            rows[i] = rows[i][:9] + 'k' + rows[i][10:]
    if step is not None:
        for i, row in STEPS[step].items():
            rows[i] = row
    if bob:
        rows = ['.' * 16] + rows[:7] + rows[8:]
    a = np.zeros((24, 24, 4), np.uint8)
    shadow(a, 11, 7, 2)
    over(a, sprite(rows, COLOURS[who], 24, 24, 4, 2), 0, 0)
    if pose == 'up':
        over(a, sprite(UP, COLOURS[who], 24, 24, 14, 5), 0, 0)
    if pose == 'fruit':
        apple(a, 20, 11)
    if dress is None:
        tuft(a, 3 if who == 'adam' else 8)
    return a


def apple(a, x, y):
    for ox, oy, k in ((-1, -1, INK), (0, -2, INK), (1, -2, INK), (2, -1, INK), (-1, 0, INK), (2, 0, INK), (0, 1, INK), (1, 1, INK),
                      (0, -1, 'ff9a70'), (1, -1, 'e0483c'), (0, 0, 'e0483c'), (1, 0, 'b02a30'), (1, -3, '68a848')):
        put(a, x + ox, y + oy, k)


def people_sheet(who, dress):
    """0-1 đứng, 2-3 chỉ tay, 4-5 giơ tay, 6-7 cầm trái cây, 8-9 bước đi, 10 nhắm mắt."""
    k = [person(who, dress, b, p) for p in (None, 'point', 'up', 'fruit') for b in (0, 1)]
    return k + [person(who, dress, s, None, s) for s in (0, 1)] + [person(who, dress, shut=True)]


def sleeper(t):
    """A-đam ngủ say giữa hoa cỏ, đầu bên trái."""
    a = np.zeros((24, 40, 4), np.uint8)
    shadow(a, 19, 17, 3, 20)
    body = person('adam', LEAF, shut=True)  # hoa cỏ che hết phần có lá
    body[20:] = 0
    for x in (10, 11, 13, 14):  # mi mắt khép, nhạt hơn mắt mở
        put(body, x, 8, '9a5a38')
    lying = np.rot90(body)[:, :24]
    over(a, lying, 1, 1)
    tuft(a, 5, 25, 22, 14, 13, 60)
    for i, (x, y, n) in enumerate(((8, 3, 2), (13, 0, 3))):  # chữ Z bay lên
        if t > 1 + i * 2:
            stroke(a, (x, y), (x + n, y), 'fffaf0'); stroke(a, (x + n, y), (x, y + n), 'fffaf0'); stroke(a, (x, y + n), (x + n, y + n), 'fffaf0')
    return a


def forming(t):
    """A-đam được nặn từ đất: nửa thân dưới còn là đất, hơi thở sáng bay vào mũi."""
    a = np.zeros((40, 48, 4), np.uint8)
    disc(a, 24, 36, 19, 3.4, '6e4634')
    body = person('adam', LEAF, bob=t // 4)
    clay = hx('5e3a2a 8a5a3c a87048 c99668')
    for j in range(24):
        for i in range(24):
            if not body[j, i, 3] or j > 17:
                continue
            k = body[j, i].copy()
            if j > 12 + (i * 7 % 3):  # phần còn là đất
                k[:3] = clay[int(np.clip(k[:3].mean() / 64, 0, 3))]
            a[j + 10, i + 13] = k
    m = [(5, 37), (8, 33), (14, 31), (18, 28), (22, 27), (28, 27), (32, 29), (37, 31), (43, 37)]
    s = Stamp(48, 40)
    s.poly(m, '6e4634 9a7050 ba8e62 d6b07c', .95 - (s.y - 25) / 15 - (s.x - 18) / 60)
    s.outline()
    r = np.random.RandomState(4)
    for _ in range(26):
        x, y = r.randint(10, 39), r.randint(29, 37)
        if s.a[y, x, 3]:
            s.dot(x, y, ('6e4634', 'ecd09c')[_ % 2])
    over(a, s.a, 0, 0)
    for i in range(12):  # luồng hơi thở
        u = ((i + t * 1.5) / 12) % 1
        x, y = 46 - u * 18, 3 + u * 14 + 3 * math.sin(u * 7)
        for ox in range(3):
            put(a, x + ox, y, 'fffef4' if i % 2 else 'fcdc94')
    return a


# ---------- Con rắn ----------
SNAKE = '2f6b2a 58a030 98cc48 dcec84'


def snake_in_tree(t):
    """Rắn quấn quanh thân cây, vươn đầu sang trái."""
    s = Stamp(40, 32)  # vẽ xong mới nới khung, để đầu rắn nằm giữa và mũi tên người nói chỉ đúng
    n = 1 if t % 8 > 3 else 0
    for y, x0, x1 in ((27, 15, 25), (21, 15, 25), (15, 15, 25)):  # các vòng quấn
        s.poly([(x0, y + 1), (x1, y - 3), (x1 + 1, y), (x0 + 1, y + 4)], SNAKE, .55)
    s.line([(24, 28), (29, 30), (33, 28)], '58a030', 2)
    s.line([(16, 14), (13, 10), (10, 8 + n)], '58a030', 4)
    s.line([(16, 13), (13, 9), (10, 7 + n)], '98cc48', 1)
    s.oval(8, 8 + n, 4.5, 3.4, SNAKE)
    s.outline()
    for x, y in ((18, 28), (22, 26), (18, 22), (22, 20), (18, 16), (22, 14), (13, 11)):
        s.dot(x, y, 'f0c040')
    s.dot(7, 7 + n, 'fff06a'); s.dot(6, 7 + n, INK)
    if t % 8 in (5, 6):
        s.line([(1, 9 + n), (2, 9 + n)], 'e0483c'); s.dot(0, 8 + n, 'e0483c'); s.dot(0, 10 + n, 'e0483c')
    a = np.zeros((32, 56, 4), np.uint8)
    over(a, s.a, 18, 0)
    return a


def snake_on_ground(t):
    """Rắn trườn trên đất, đầu bên trái."""
    s = Stamp(32, 16); ph = phase(t)
    xs = np.linspace(8, 29, 22)
    pts = [(x, 11 + (1.2 + (x - 8) * .07) * math.sin(x * .62 + ph)) for x in xs]
    s.line(pts, '58a030', 4); s.line([(x, y - 1) for x, y in pts], '98cc48', 1)
    s.oval(6, 10, 4.2, 3, SNAKE)
    s.outline()
    for i in range(2, 21, 4):
        s.dot(pts[i][0], pts[i][1], 'f0c040')
    s.dot(5, 9, 'fff06a'); s.dot(4, 9, INK)
    if t in (2, 3):
        s.dot(1, 11, 'e0483c'); s.dot(0, 10, 'e0483c'); s.dot(0, 12, 'e0483c')
    return s.a


# ---------- Cây và đồ vật ----------
LEAVES = '1f5236 2f7040 4c9246 78b450 aed468'
GOLDEN = '3c6a34 64943c 9cbc4c d4d868 fff0a0'


def round_tree(leaves, fruit, seed, t=0, glow_on=False):
    """Cây đứng một mình trong vườn, 56×64."""
    s = Stamp(56, 64); r = np.random.RandomState(seed)
    s.poly([(20, 61), (24, 54), (25, 36), (32, 36), (33, 54), (37, 61), (31, 59), (28, 62), (25, 59)], '4a2c28 6e4634 966648 b88458', 1 - (s.x - 20) / 16)
    s.line([(27, 40), (18, 32)], '6e4634', 3); s.line([(30, 40), (39, 32)], '6e4634', 3)
    tufts = [(28, 17, 17, 14)] + [(28 + math.cos(k) * 15, 24 + math.sin(k) * 9, r.uniform(8, 11), r.uniform(7, 9)) for k in np.linspace(0, 6.28, 9)[:-1]]
    tufts.sort(key=lambda q: q[1] + q[3])
    for cx, cy, rx, ry in tufts[::-1] + [(28, 19, 15, 12)]:
        s.oval(cx, cy, rx, ry, leaves)
    canopy = s.a[..., 3].astype(bool) & (s.y < 40)
    for _ in range(90):  # lá lấm tấm
        x, y = r.randint(3, 53), r.randint(3, 38)
        if canopy[y, x] and canopy[y, x + 1]:
            k = leaves.split()[r.randint(0, 5) if y < 24 else r.randint(0, 3)]
            s.dot(x, y, k); s.dot(x + 1, y, k)
    s.outline()
    for i, (x, y) in enumerate(((17, 14), (28, 9), (39, 15), (22, 23), (34, 24), (13, 26), (43, 27), (28, 31))):
        for ox, oy, k in ((0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 2), (0, -1, 3)):
            s.dot(x + ox, y + oy, fruit.split()[k])
        if glow_on and (t + i * 3) % 8 < 3:
            for ox, oy in ((-2, 0), (3, 0), (0, -3), (1, 3)):
                s.dot(x + ox, y + oy, 'fffbe0')
    a = np.zeros((64, 56, 4), np.uint8)
    disc(a, 28, 60, 17, 3, '3c7a3a')
    over(a, s.a, 0, 0)
    return a


def hiding_bush():
    """Bụi cây rậm để hai người trốn sau, 56×24."""
    s = Stamp(56, 24); r = np.random.RandomState(7)
    for cx, cy, rx, ry in ((10, 15, 9, 8), (22, 12, 10, 9), (35, 12, 10, 9), (46, 15, 9, 8), (28, 16, 14, 7)):
        s.oval(cx, cy, rx, ry, LEAVES)
    solid = s.a[..., 3] > 0
    for i in range(110):
        x, y = r.randint(2, 53), r.randint(3, 22)
        if solid[y, x] and solid[y, x + 1]:
            k = LEAVES.split()[r.randint(0, 5)]
            s.dot(x, y, k); s.dot(x + 1, y, k)
    return s.outline().a


def flower_bed():
    """Dải hoa cỏ cao, nối các khóm quanh chân người thành một đồng hoa, 80×16."""
    a = np.zeros((16, 80, 4), np.uint8)
    for i, x in enumerate(range(7, 78, 9)):
        tuft(a, 20 + i, x, 15, 8, 7 + i % 2 * 2, 20)
    return a


def thorns():
    """Gai góc và cỏ dại, 32×24."""
    a = np.zeros((24, 32, 4), np.uint8)
    disc(a, 16, 21, 14, 2.4, '8a6440')
    for pts in (((16, 21), (14, 12), (6, 7)), ((17, 21), (20, 10), (27, 6)), ((15, 21), (8, 16), (3, 17)), ((18, 21), (24, 17), (29, 16)), ((16, 21), (17, 10), (16, 3))):
        for p, q in zip(pts, pts[1:]):
            stroke(a, (p[0] + 1, p[1]), (q[0] + 1, q[1]), '3f1f22'); stroke(a, p, q, '7a5a3c')
        (x0, y0), (x1, y1), (x2, y2) = pts
        for x, y in ((x1, y1), ((x1 + x2) // 2, (y1 + y2) // 2), ((x0 + x1) // 2, (y0 + y1) // 2), (x2, y2)):
            put(a, x - 1, y - 1, 'e8d0a0'); put(a, x + 2, y - 1, 'e8d0a0')
    return a


def wind(t):
    """Lá bay theo gió, đặt chồng lên cảnh, 88×64."""
    a = np.zeros((64, 88, 4), np.uint8); r = np.random.RandomState(11)
    for i in range(5):  # vệt gió
        y, x0 = 8 + i * 12, (r.randint(0, 88) + t * 11) % 88
        for q in range(16):
            put(a, (x0 + q) % 88, y + round(1.6 * math.sin(q * .4)), 'e8f6d8')
    for i in range(16):
        x, y = (r.randint(0, 88) + t * 11) % 88, r.randint(3, 60) + 3 * math.sin(phase(t) + i)
        k = ('c2dc74', '78b450', 'f79ab0')[i % 3]
        put(a, x, y, k); put(a, x + 1, y, k); put(a, x + 1, y - 1, '2f7040')
    return a


# ---------- Nền chibi ----------
def lawn(seed, base='68a848', specks=('5a9a42', '7cb852')):
    a = np.zeros((120, 90, 3), np.uint8); a[:] = hx(base)[0]
    r = np.random.RandomState(seed)
    for i in range(330):
        x, y = r.randint(0, 87), r.randint(0, 120)
        a[y, x:x + 2 + i % 2] = hx(specks[i % 2])[0]
    return a


def sprouts(a, seed, count, top, mask=None):
    r = np.random.RandomState(seed)
    for i in range(count):
        x, y = r.randint(3, 87), r.randint(top, 118)
        if mask is not None and not mask(x, y):
            continue
        if i % 3:
            for q in (-1, 0, 1):
                a[y - 1 - (q == 0):y + 1, x + q] = hx('3f8a3e' if q else 'a4d060')[0]
        else:
            k = FLOWERS[i // 3 % 4]
            for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                put(a, x + ox, y + oy, k)
            put(a, x, y, 'f0a030')


def canopy_row(a, y, seed, rx=10, xs=range(-4, 96, 13)):
    """Hàng cây rậm nhìn từ trên; [y] là chân tán lá."""
    r = np.random.RandomState(seed)
    for x in xs:
        s = Stamp(32, 34); cx = 16
        s.poly([(13, 33), (14, 22), (18, 22), (19, 33)], '4a2c28 6e4634 966648', .6)
        for dx, dy, q in ((-6, 17, 7), (6, 17, 7), (0, 18, 7), (0, 11, 9)):
            s.oval(cx + dx, dy, q, q * .85, LEAVES)
        solid = s.a[..., 3] > 0
        for _ in range(30):
            px, py = r.randint(3, 29), r.randint(3, 24)
            if solid[py, px] and solid[py, px + 1]:
                k = LEAVES.split()[r.randint(1, 5)]; s.dot(px, py, k); s.dot(px + 1, py, k)
        s.outline()
        over(a, s.a, x + r.randint(-2, 3) - 16, y - 32 + r.randint(-2, 3))


def eden_clearing():
    """Khoảng trống giữa vườn, có dòng suối bên trái."""
    a = lawn(1)
    for y in range(20, 120):  # suối
        mid = 17 - (y - 30) * .22 + 3 * math.sin(y * .13)
        for x in range(0, 40):
            d = abs(x - mid)
            if d < 7:
                a[y, x] = hx('c8b078' if d > 5.6 else ('63b4d2' if (x + y * 2) % 9 else 'b8e4ee') if d > 3 else ('4a9cc4' if (x * 2 + y) % 11 else '8fd0e0'))[0]
    a[:14] = hx('2f6b3a')[0]
    canopy_row(a, 22, 3); canopy_row(a, 32, 4, xs=range(3, 96, 14))
    dry = lambda x, y: x > 27 - (y - 30) * .22
    r = np.random.RandomState(15); g = GRASS.split()
    for y in range(52, 121, 2):  # cỏ cao mọc kín, hàng gần cao hơn hàng xa
        for x in range(1 + y % 4, 90, 4):
            if dry(x, y) and r.rand() < min(.75, (y - 48) / 30):
                hgt, lean = r.randint(3, 5 + (y - 50) // 24), r.randint(-1, 2)
                stroke(a, (x, y), (x + lean, y - hgt), g[(1, 1, 3, 3, 4)[r.randint(0, 5)]])
    sprouts(a, 6, 80, 42, dry)
    return a


def eden_grove():
    """Góc vườn rậm rạp, nơi hai người trốn."""
    a = lawn(5, '5a9a42', ('4c8a3c', '6cac4a'))
    a[:20] = hx('235236')[0]
    canopy_row(a, 20, 8); canopy_row(a, 32, 9, xs=range(2, 96, 12)); canopy_row(a, 44, 10, xs=range(-3, 96, 14))
    sprouts(a, 12, 46, 52)
    canopy_row(a, 70, 13, xs=(-3, 93)); canopy_row(a, 98, 14, xs=(-5, 95))
    return a


def bare_ground():
    """Mặt đất khi chưa có cây cỏ."""
    a = lawn(7, 'ba8e62', ('a87c54', 'd0a878'))
    a[:16] = hx('8fc4e2')[0]; a[10:16] = hx('b8dcea')[0]
    for x in range(90):  # đồi trọc phía xa
        top = int(13 + 4 * math.sin(x * .07) + 2 * math.sin(x * .19 + 1))
        a[top:30, x] = hx('9a7050')[0]; a[top:top + 2, x] = hx('d0a878')[0]
        low = int(24 + 2 * math.sin(x * .11 + 2)); a[low:32, x] = hx('ba8e62')[0]
    r = np.random.RandomState(2)
    for _ in range(9):
        x, y = r.randint(5, 84), r.choice([r.randint(36, 48), r.randint(96, 116)])
        disc(a, x, y + 1, 4, 2.2, '8a6440'); disc(a, x, y, 3.4, 2.2, '7a5644'); disc(a, x - .6, y - .6, 2, 1.1, 'b09c98')
    for y, x0 in ((60, 4), (74, 66), (104, 30), (88, 6)):  # đất nứt
        for q in range(16):
            put(a, x0 + q, y + round(2 * math.sin(q * .7)), '8a6440')
    return a


def eden_edge():
    """Ranh giới phía đông: bên trái còn là vườn, bên phải là đất khô."""
    a = bare_ground(); g = lawn(1)
    for y in range(120):
        e = int(30 + 4 * math.sin(y * .12) + 2 * math.sin(y * .31))
        a[y, :e] = g[y, :e]; a[y, e:e + 2] = hx('8fae54')[0]
    canopy_row(a, 34, 3, xs=(-2, 11, 24)); canopy_row(a, 52, 4, xs=(2, 17))
    canopy_row(a, 116, 5, xs=(-2, 12, 25)); canopy_row(a, 122, 6, xs=(3, 18))
    for x, y in ((70, 44), (80, 104)):
        over(a, thorns(), x - 16, y - 12)
    return a


# ---------- Toàn cảnh ----------
def eden(c, t, special=True):
    """Vườn Ê-đen nhìn xa: đồi xanh, dòng sông chảy qua, hai cây ở giữa vườn."""
    th = THEMES['day']; ph = phase(t)
    sky(c, th); clouds(c, th, t)
    x = np.arange(W)
    for base, amp, seed, v in ((84, 14, 7, .75), (104, 8, 9, .35)):
        peak = base + 9 * np.sin(x * .03 + seed) + ridge(seed, 0, amp, 26)
        c.paint((Y >= peak) & (Y < HY + 6), th['hills'], v - (Y - peak) / 90 + (fbm(seed, 10, 8) - .5) * .5)
    k = (Y - HY) / (H - HY)
    ground = Y >= HY
    c.paint(ground, th['grass'], .76 - k * .34 + np.sin(X * .035 + Y * .05) * .12 + (fbm(50, 16, 5) - .5) * .55)
    kk = np.clip(k, 0, 1)
    mid = 96 - 118 * kk ** 1.1 + 16 * np.sin(kk * 8)
    wide = 2 + 24 * kk
    d = np.abs(X - mid)
    c.paint(ground & (d < wide + 1 + 3 * kk), th['bare'], .8)
    c.paint(ground & (d < wide), th['sea'], .62 - d / np.maximum(wide, 1) * .15 + np.sin(X * .3 + Y * .9 - ph) * .16)
    r = np.random.RandomState(3)
    for i in range(40):
        q = r.rand(); y = HY + 3 + q * 110; kq = (y - HY) / (H - HY)
        xx = 96 - 118 * kq ** 1.1 + 16 * math.sin(kq * 8) + r.uniform(-.7, .7) * (2 + 24 * kq)
        if (i + t) % 8 < 5:
            for z in range(int(1 + kq * 7)):
                c.px(xx + z, y, 'f4fbfa')
    m = ground & (d > wide + 6)
    for xx, y, s, q in ((14, 124, 6, 1), (30, 122, 5, 2), (46, 126, 6, 3), (62, 123, 5, 4), (112, 124, 5, 5), (126, 126, 6, 6), (142, 125, 6, 7),
                        (158, 128, 7, 8), (174, 127, 7, 9), (8, 136, 8, 10), (30, 138, 9, 11), (168, 142, 11, 12), (54, 134, 7, 13)):
        tree(c, th, xx, y, s, q, t)
    meadow(c, th, m, t)
    if special:
        glow(c, 104, 140, 38 + math.sin(ph), 'b4d870 e4e890 fff4b0', 1)
        tree(c, dict(th, leaf='3c6a34 64943c 9cbc4c d4d868 fff0a0'), 104, 178, 23, 30, t, 'ffd040 fff6b0')
        tree(c, th, 150, 194, 24, 21, t, 'e0483c ff9a70')
    bush(c, th, 172, 228, 18, 12, 41, 'fbd65a')
    return th


def eden_view(t):
    c = C(); eden(c, t)
    birds(c, t, [(46, 58, 0, 0, False, True), (76, 38, 1, 3, False, True), (126, 64, 0, 5, True, False), (150, 52, 0, 1, True, False)])
    deer(nod(t, 1)).on(c, 74, 214); rabbit(nod(t, 5)).on(c, 118, 230, True)
    return c.a


def naming(t):
    """Trang 6: muông thú kéo đến trước mặt A-đam."""
    c = C(); th = eden(c, t, False)
    elephant(nod(t, 0)).on(c, 134, 176, True)
    cow(nod(t, 3)).on(c, 60, 164); ewe(nod(t, 4)).on(c, 98, 160, True)
    deer(nod(t, 1)).on(c, 34, 192); lion(nod(t, 2)).on(c, 146, 212, True)
    birds(c, t, [(40, 60, 0, 0, False, True), (120, 48, 2, 3, True, True), (72, 82, 1, 5, False, True), (146, 78, 3, 2, True, True)])
    couple(c, th, t, 90, 216, alone=True)
    rabbit(nod(t, 5)).on(c, 28, 226); tortoise(nod(t, 6)).on(c, 144, 234, True)
    return c.a


def together(t):
    """Trang 9: hai người nắm tay nhau giữa vườn."""
    c = C(); th = eden(c, t)
    birds(c, t, [(54, 58, 0, 0, False, True), (86, 44, 0, 4, False, True)])
    couple(c, th, t, 78, 216); ewe(nod(t, 4)).on(c, 136, 226, True); rabbit(nod(t, 5)).on(c, 24, 232)
    return c.a


def cherub(t, i):
    """Kê-ru-bim: thiên thần có cánh lớn, áo sáng, nhìn thẳng."""
    s = Stamp(76, 92); f = 2 * math.sin(phase(t) + i)
    wing = 'b8c4e0 dce4f4 f6f8ff fffdf0'
    for side in (-1, 1):
        x = lambda q: 38 + side * q
        for n, (tx, ty) in enumerate(((35, 60), (36, 46), (34, 32), (28, 18), (20, 8))[::1]):
            s.poly([(x(4), 34), (x(10), 28), (x(tx), ty + f), (x(tx - 3), ty + 9 + f), (x(6), 46)], wing, .25 + n * .17)
            s.line([(x(8), 40), (x(tx - 2), ty + 8 + f)], '9cacd0')
    s.poly([(31, 32), (45, 32), (50, 60), (54, 88), (22, 88), (26, 60)], 'd89a4c f0c878 fce8b0 fffaea', .95 - np.abs(s.x - 34) / 26 + np.sin(s.x * .9) * .12)
    s.poly([(31, 50), (45, 50), (46, 54), (30, 54)], 'c87830 f0b840', .7)
    s.poly([(28, 34), (34, 33), (40, 46), (36, 50)], 'f0c878 fffaea', .5); s.poly([(48, 34), (42, 33), (36, 46), (40, 50)], 'f0c878 fffaea', .8)
    s.oval(38, 47, 3.4, 2.6, 'e0a070 fccc9c')
    s.oval(38, 22, 9, 10, 'a86a28 e0a040 f8d070')
    s.oval(38, 24, 6.4, 7.4, 'e0a070 f4bc8c fcd8b0')
    s.poly([(31, 21), (33, 15), (43, 15), (45, 21), (38, 18)], 'e0a040 f8d070', .8)
    s.outline('6a4a50')
    for x in (35, 41):
        s.dot(x, 23, INK); s.dot(x, 24, INK)
    s.line([(37, 28), (39, 28)], 'b06a50')
    return s


def guarded(t):
    """Trang 32: lối vào vườn được canh giữ."""
    c = C(); th = THEMES['day']; ph = phase(t)
    sky(c, th); clouds(c, th, t, low=48)
    c.paint(Y >= 110, th['grass'], .7 - (Y - 110) / 200 + (fbm(50, 16, 5) - .5) * .5)
    for x, y, s, q in ((-2, 128, 20, 1), (20, 122, 17, 2), (42, 126, 18, 3), (138, 126, 18, 4), (160, 122, 17, 5), (182, 128, 20, 6), (62, 130, 13, 7), (118, 130, 13, 8)):
        tree(c, th, x, y, s, q, t)
    # đất khô phía ngoài vườn, con đường dẫn ra
    edge = 164 + 4 * np.sin(X * .06) + 2 * np.sin(X * .17)
    c.paint(Y >= edge, th['bare'], .62 - (Y - edge) / 190 + (fbm(33, 14, 5) - .5) * .5)
    c.paint(np.abs(Y - edge) < 1.5, th['grass'], .7)
    road = np.abs(X - 90 - 5 * np.sin(Y * .04)) < 9 + np.clip(Y - 126, 0, 200) * .22
    c.paint((Y >= 128) & road, th['bare'], .92 - (Y - 128) / 400 + (noise(8, 4, 3) - .5) * .2)
    glow(c, 90, 106, 58 + 2 * math.sin(ph), 'd8e890 f4f0a8 fff8d0 fffef0', 1)
    tree(c, dict(th, leaf='3c6a34 64943c 9cbc4c d4d868 fff0a0'), 90, 126, 15, 30, t, 'ffd040 fff6b0')
    for x, y, s, q in ((4, 172, 25, 11), (176, 172, 25, 12)):
        tree(c, th, x, y, s, q, t)
    cherub(t, 0).on(c, 42, 196 + round(math.sin(ph))); cherub(t, 2).on(c, 138, 196 + round(math.sin(ph + 1)), True)
    # lưỡi gươm lửa ở giữa, lửa chập chờn
    cx = 90
    up = np.clip((186 - Y) / 62, 0, 1)
    w = (3.5 + 7 * np.sin(np.clip(up, 0, 1) * math.pi) ** .7) * (Y < 186) * (Y > 118)
    lick = 2.4 * np.sin(Y * .34 + ph * 2) + 1.4 * np.sin(Y * .7 - ph)
    v = 1 - np.abs(X - cx - lick) / np.maximum(w, .1)
    c.paint((w > 0) & (v > 0), 'c23a35 e8622f f89a37 fdcc55 fff0a0', v * 1.1, .5)
    c.poly([(cx - 2, 184), (cx - 3, 136), (cx, 124), (cx + 3, 136), (cx + 2, 184)], 'fdcc55 fff0a0 fffef4', .95 - (X - cx + 3) / 12)
    c.line([(cx, 130), (cx, 183)], 'fcd48c')
    c.line([(cx - 9, 185), (cx + 9, 185)], INK, 5); c.line([(cx - 8, 185), (cx + 8, 185)], 'f0b840', 3)
    c.line([(cx, 187), (cx, 197)], INK, 5); c.line([(cx, 187), (cx, 196)], '9a5a30', 3); c.px(cx, 198, 'f0b840')
    r = np.random.RandomState(6)
    for i in range(18):
        u = (r.rand() + t / N) % 1
        c.px(cx + r.uniform(-12, 12) + 3 * math.sin(u * 7), 176 - u * 74, 'fff0a0' if u < .5 else 'f89a37')
    for i in range(6):  # dấu chân của hai người đã đi xa
        y = 208 + i * 5.4
        for x in (80 + (i % 2) * 5, 96 + (i % 2) * 5):
            c.paint(((X - x) / 1.6) ** 2 + ((Y - y) / 2.2) ** 2 <= 1, '9a7050', .5)
    rocks(c, th, ((20, 222, 13, 9), (160, 226, 15, 10)))
    return c.a


# ---------- Avatar và bìa ----------
def face(c, x0=0):
    c.paint(el(24.5, 22, 9.4, 12), 'a85f45 cf8757 efb27a ffd49c', .2 + (X - 15) / 24 - (Y - 20) / 80, .45)


def eyes(c, brow, y=20, lash=False):
    for x in (17, 27):
        c.line([(x, y - 4), (x + 4, y - 4)], brow, 1)
        c.line([(x, y - 1), (x + 4, y - 1)], '4a2420', 1)
        for q in (0, 1, 2):
            c.line([(x, y + q), (x + 4, y + q)], 'fffaf0', 1)
            c.line([(x + 2, y + q), (x + 3, y + q)], '4a2a1e', 1)
        c.px(x + 3, y, 'fffaf0')
        if lash:
            c.px(x - 1, y - 2, '4a2420'); c.px(x + 5, y - 2, '4a2420')
    c.line([(24, y + 1), (23, y + 5)], 'a85f45', 1); c.line([(23, y + 6), (26, y + 6)], '8a4a3a', 1)


def garden_backdrop(c, seed):
    c.paint(X < 48, '1f5236 2f7040 4c9246 78b450', .55 - Y / 90 + (noise(seed, 5, 4) - .5) * 1.1, .9)


def garland(c):
    """Vòng lá quanh vai, để ảnh hợp với cả trước và sau khi kết lá vả."""
    for row, (y0, step) in enumerate(((40, 13), (45, 13))):
        for i, x in enumerate(range(-2 + row * 6, 56, step)):
            y = y0 + abs(x - 24) * .1
            leaf = [(x, y - 5), (x + 2, y - 1), (x + 6, y - 2), (x + 4, y + 3), (x + 5, y + 7), (x, y + 9), (x - 5, y + 7), (x - 4, y + 3), (x - 6, y - 2), (x - 2, y - 1)]
            c.poly([(x + (q - x) * 1.25, y + 2 + (z - y - 2) * 1.2) for q, z in leaf], '1f4a30', 0.)
            c.poly(leaf, '2f7040 4c9246 78b450', (.35, .8)[row] - (Y - y) / 26 - (X - x) / 24)
            c.line([(x, y - 3), (x, y + 8)], ('78b450', 'c2dc74')[row])


def adam_avatar():
    c = C(); garden_backdrop(c, 61)
    c.poly([(1, 48), (4, 40), (15, 35), (34, 35), (44, 40), (47, 48)], 'a85f45 cf8757 efb27a', X / 52)
    c.poly([(19, 30), (30, 30), (31, 38), (18, 38)], 'a85f45 cf8757', .4)
    c.paint(el(24, 17, 13, 14), '2f1c1a 4a2c22 6b4230 8c5c40', X / 50 + np.sin(X * .9 + Y * .5) * .18 - (Y - 14) / 60, .5)
    face(c)
    c.poly([(13, 21), (14, 9), (24, 5), (35, 9), (36, 21), (33, 14), (27, 11), (21, 14), (17, 13)], '2f1c1a 4a2c22 6b4230 8c5c40', .5 + np.sin(X * 1.1 + Y * .6) * .3 - (Y - 12) / 50)
    eyes(c, '3a2420')
    c.line([(21, 29), (28, 29)], '8a3a38', 1); c.line([(22, 30), (27, 30)], 'c8705c', 1); c.px(20, 28, '8a3a38'); c.px(29, 28, '8a3a38')
    garland(c)
    return c.a[:48, :48]


def eve_avatar():
    c = C(); garden_backdrop(c, 67)
    hair = '5a2c1c 86482a b06a3c d89458'
    c.poly([(24, 2), (12, 7), (7, 20), (6, 36), (2, 48), (47, 48), (43, 36), (42, 20), (37, 7)], hair, X / 60 + np.sin(X * .9 + np.sin(Y * .3)) * .25 + .1)
    c.poly([(14, 48), (17, 38), (32, 38), (35, 48)], 'cf8757 efb27a', .6)
    c.poly([(20, 30), (29, 30), (30, 40), (19, 40)], 'a85f45 cf8757', .5)
    face(c)
    c.poly([(13, 24), (13, 11), (24, 5), (36, 11), (36, 24), (33, 15), (25, 10), (18, 15)], hair, .6 + np.sin(X * .8 - Y * .4) * .3)
    eyes(c, '6b3420', lash=True)
    c.line([(22, 29), (27, 29)], 'b03c44', 1); c.line([(23, 30), (26, 30)], 'e07870', 1); c.px(21, 28, 'b03c44'); c.px(28, 28, 'b03c44')
    c.poly([(8, 24), (14, 30), (17, 48), (4, 48)], hair, X / 24 + np.sin(X) * .25); c.poly([(41, 24), (35, 30), (32, 48), (45, 48)], hair, (X - 28) / 24 + np.sin(X) * .25)
    garland(c)
    for x, y in ((14, 9), (35, 10)):  # hoa cài tóc
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-2, 0), (2, 0), (0, -2), (0, 2)):
            c.px(x + ox, y + oy, 'fff6f0')
        c.px(x, y, 'f0a030')
    return c.a[:48, :48]


def serpent_avatar():
    c = C(); garden_backdrop(c, 71)
    ramp = '1f4a22 2f6b2a 58a030 98cc48 dcec84'
    c.line([(47, 9), (28, 13), (0, 7)], '4a2c28', 8); c.line([(47, 8), (28, 12), (0, 6)], '8a5a3c', 4)
    body = [(44, 48), (40, 36), (30, 33), (28, 26)]
    c.line(body, INK, 16)
    c.paint(lm(body, 14), ramp, .75 - (Y - 26) / 40 + np.sin(X * 1.5 + Y * 1.5) * .15)
    c.paint(lm([(38, 48), (34, 38), (26, 34), (25, 28)], 5), 'e8dc90 fff6c0', .5 + np.sin(Y * 1.6) * .5)
    c.paint(el(22, 23, 15.5, 11.5), INK, 0. * X)
    c.paint(el(22, 23, 14.3, 10.3), ramp, .75 - (Y - 22) / 26 - (X - 20) / 60 + (noise(5, 3, 3) - .5) * .25)
    c.poly([(8, 25), (20, 29), (34, 27), (30, 32), (18, 33), (10, 30)], 'e8dc90 fff6c0', .6)
    c.line([(8, 26), (19, 29), (32, 26)], '1f4a22')
    for x in (13, 25):
        c.paint(el(x + 1, 19, 4, 3.6), INK, 0. * X); c.paint(el(x + 1, 19, 3, 2.7), 'f0c040 fff06a', .9 - (Y - 17) / 6); c.line([(x + 1, 17), (x + 1, 21)], INK, 1)
        c.line([(x - 3, 15 + (x < 20) * -1), (x + 5, 15 + (x > 20) * -1)] if x > 20 else [(x - 3, 14), (x + 5, 16)], '1f4a22', 2)
    c.px(9, 23, INK); c.px(12, 24, INK)
    c.line([(11, 29), (9, 36), (6, 39)], 'e0483c', 1); c.line([(9, 36), (11, 40)], 'e0483c', 1)
    return c.a[:48, :48]


def adam_eve_cover():
    """Bìa 48×48: cây trái đỏ và con rắn quấn quanh thân."""
    a = np.zeros((48, 48, 3), np.uint8)
    for y in range(48):
        a[y] = hx(['7ab6da', '98c9e2', 'b8dae6', 'd8e6dc'][min(3, y // 8)])[0]
    a[36:] = hx('68a848')[0]; a[36] = hx('a4d060')[0]
    over(a, round_tree(LEAVES, 'ff9a70 e0483c b02a30 2f7040', 21), -4, -15)
    over(a, snake_in_tree(0), -14, 14)
    sprouts_at = ((5, 41), (40, 40), (10, 46), (44, 46), (35, 45))
    for i, (x, y) in enumerate(sprouts_at):
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            put(a, x + ox, y + oy, FLOWERS[i % 4])
        put(a, x, y, 'f0a030')
    return a


if __name__ == '__main__':
    for name, draw in {'eden_view': eden_view, 'eden_naming': naming, 'eden_together': together, 'eden_guarded': guarded}.items():
        save(f'panoramas/{name}', [draw(t) for t in range(N)])
    for who in BODIES:
        for dress, outfit in (('garden', None), ('leaves', LEAF), ('fur', FUR)):
            save(f'characters/{who}_{dress}', people_sheet(who, outfit))
    save('characters/adam_sleeping', [sleeper(t) for t in range(8)])
    save('characters/adam_forming', [forming(t) for t in range(8)])
    save('characters/serpent_tree', [snake_in_tree(t) for t in range(8)])
    save('characters/serpent_ground', [snake_on_ground(t) for t in range(8)])
    save('props/tree_of_life', [round_tree(GOLDEN, 'fff6b0 ffd040 e0a020 64943c', 30, t, True) for t in range(8)])
    save('props/tree_of_knowledge', [round_tree(LEAVES, 'ff9a70 e0483c b02a30 2f7040', 21)])
    save('props/hiding_bush', [hiding_bush()])
    save('props/flower_bed', [flower_bed()])
    save('props/thorns', [thorns()])
    save('props/wind', [wind(t) for t in range(8)])
    for draw in (eden_clearing, eden_grove, bare_ground, eden_edge):
        save(f'backgrounds/{draw.__name__}', [draw()])
    save('avatars/adam', [adam_avatar()]); save('avatars/eve', [eve_avatar()]); save('avatars/serpent', [serpent_avatar()])
    save('covers/adam_eve', [adam_eve_cover()])
