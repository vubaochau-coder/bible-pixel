"""Tranh trang chủ và icon app: quyển sách mở, ánh sáng và thập giá.

Chạy từ thư mục gốc của dự án: python3 tool/art/home.py
Cần numpy và pillow.
"""
import math
import os

import numpy as np
from PIL import Image

from burning_bush import moses, sheep
from pixelart import B, disc, hx

INK = '2a1a30'
RES = 'android/app/src/main/res'


def put(a, x, y, colour):
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]:
        a[y, x] = hx(colour)[0] if a.shape[2] == 3 else (*hx(colour)[0], 255)


def paste(a, s, x, y):
    """Đặt sprite trong suốt lên tranh, (x, y) là góc trên trái."""
    h, w = s.shape[:2]
    part = a[y:y + h, x:x + w]
    part[s[..., 3] > 0] = s[..., :part.shape[2]][s[..., 3] > 0]


def book(a, cx, top, half, height, lines=True):
    """Sách mở nhìn từ phía trước. Gáy nằm giữa hai cột cx - 1 và cx."""
    def lift(d):  # mép trang trũng ở gáy, phồng lên rồi thoải ra ngoài
        u = d / half
        return round(half * .17 * math.sin(math.pi * min(1, u * 1.15) ** .6))

    # Bìa và viền đen, rộng hơn trang một chút.
    for grow, colour in ((3, INK), (2, '9c3a34')):
        for d in range(half + grow):
            for x in (cx + d, cx - 1 - d):
                y0 = top - lift(min(d, half - 1)) + (-1 if colour == INK else 2)
                for y in range(y0, top + height + grow - lift(min(d, half - 1)) + 1):
                    put(a, x, y, colour)
    for d in range(half):
        y0 = top - lift(d)
        for side, x in ((1, cx + d), (-1, cx - 1 - d)):
            for y in range(y0, y0 + height):
                shade = 'fff6dc'
                if d < 2:
                    shade = 'd9c39a' if d == 0 else 'eedcb6'
                elif side < 0 and d < half * .3:
                    shade = 'fbecc8'
                if y >= y0 + height - 2:  # mép các tờ giấy
                    shade = 'c9ac7c' if y == y0 + height - 1 else 'ecd9b0'
                put(a, x, y, shade)
            if lines and 4 <= d <= half - 4:
                for i, y in enumerate(range(y0 + 4, y0 + height - 4, 3)):
                    if d <= half - 4 - (i * 5 + (side > 0) * 3) % 7:
                        put(a, x, y, 'c8a878')


def cross(a, cx, top, tall, thick, arm):
    """Thập giá vàng có viền đen, đối xứng quanh hai cột cx - 1 và cx."""
    t = thick // 2
    bar = top + round(tall * .27)
    for grow, colour in ((1, INK), (0, 'f6b93b')):
        a_ = lambda x0, y0, x1, y1: [put(a, x, y, colour) for x in range(x0, x1) for y in range(y0, y1)]
        a_(cx - t - grow, top - grow, cx + t + grow, top + tall + grow)
        a_(cx - arm - grow, bar - grow, cx + arm + grow, bar + thick + grow)
    for y in range(top, top + tall):
        put(a, cx - t, y, 'ffe48a')
    for x in range(cx - arm, cx + arm):
        put(a, x, bar, 'ffe48a')


def mix(a, colour, v):
    a[:] = np.round(a + (np.array(hx(colour)[0]) - a) * v[..., None]).astype(np.uint8)


def steps(v, n, h, w):
    """Chia độ sáng thành vài nấc, pha bằng lưới chấm để ra nét pixel."""
    bayer = np.tile(B, (h // 4 + 1, w // 4 + 1))[:h, :w]
    return np.floor(np.clip(v, 0, 1) * n + bayer * .9) / n


def rays(h, w, x0, y0, turn=0.0, count=12):
    y, x = np.mgrid[0:h, 0:w].astype(float)
    angle = np.arctan2(y - y0, x - x0)
    return (np.cos(angle * count + turn) > .15).astype(float), np.hypot(x - x0, y - y0)


# ---------- Trang chủ ----------
HW, HH = 90, 200
HORIZON = 110


def home(t):
    """Một khung hình 90×200. Vùng luôn nhìn thấy: 78×140 ở giữa."""
    ph = 2 * math.pi * t / 8
    a = np.zeros((HH, HW, 3), np.uint8)
    y, x = np.mgrid[0:HH, 0:HW].astype(float)
    # Trời: trên cùng trùng màu nền app.
    ramp = np.array(hx('5189b0 5f9cc4 78b3d8 98c9e2 bcdfe8 e4eed8'))
    bayer = np.tile(B, (HH // 4 + 1, HW // 4 + 1))[:HH, :HW]
    a[:] = ramp[np.clip(np.floor((y - 22) / 86 * 5 + bayer), 0, 5).astype(int)]
    # Cầu vồng.
    r = np.hypot(x - 44.5, y - 116)
    for i, c in enumerate(('e8776a', 'f2a65e', 'f7d978', '93c987', '7fb2de', 'a99bd4')):
        m = (r <= 58 - i * 2) & (r > 56 - i * 2)
        part = a[m].astype(float)
        a[m] = np.round(part + (np.array(hx(c)[0]) - part) * .72)
    # Hào quang quanh thập giá.
    on, far = rays(HH, HW, 44.5, 92, count=14)
    glow = np.clip(1.1 - far / 44, 0, 1) * (.35 + .5 * on) * (.9 + .1 * math.sin(ph))
    glow[y > HORIZON] = 0
    mix(a, 'fff3bf', steps(glow, 4, HH, HW))
    # Mây.
    for cx, cy, s in ((12, 66, 1), (79, 67, 1), (84, 82, .7), (6, 22, .9), (70, 16, .8)):
        for dx, dy, rx, ry, c in ((0, 1, 9, 2.6, 'cfe3ee'), (0, 0, 9, 2.4, 'ffffff'), (-3, -2, 4, 2.8, 'ffffff'),
                                  (3, -3, 4.5, 3.4, 'ffffff')):
            disc(a, cx + dx * s, cy + dy * s, rx * s, ry * s, c)
    # Đồi xa, rồi đồi gần.
    for base, amp, k, p, colours in (
        (98, 5, .085, 1.0, ('8fbf9f', 'a9d3ae')),
        (105, 4, .07, 3.6, ('6fab72', '86c07f')),
    ):
        for i in range(HW):
            top = round(base - amp * math.sin(i * k + p))
            a[top:, i] = hx(colours[0])[0]
            a[top:top + 2, i] = hx(colours[1])[0]
    for i in range(HW):
        top = round(HORIZON + ((i - 44.5) / 45) ** 2 * 7)
        a[top:, i] = hx('7dbb58')[0]
        a[top:top + 2, i] = hx('a5d56f')[0]
    # Cỏ và hoa.
    rnd = np.random.RandomState(5)
    for i in range(150):
        gx, gy = rnd.randint(0, HW - 2), rnd.randint(122, HH)
        a[gy, gx:gx + 2] = hx(('6aa84c', '94cc66')[i % 2])[0]
    for i in range(17):
        gx, gy = rnd.randint(2, HW - 3), rnd.randint(122, HH - 4)
        if 14 < gx < 76 and gy < 150:
            continue
        for q in (-1, 1):
            put(a, gx + q, gy, 'fff6e4'); put(a, gx, gy + q, 'fff6e4')
        put(a, gx, gy, 'f6b93b')
        put(a, gx, gy + 2, '4f8a3c')
    # Sách, có bóng dưới cỏ.
    disc(a, 44.5, 138, 32, 5, '5f9c45')
    book(a, 45, 114, 26, 22)
    # Đốm sáng bay lên từ trang sách.
    for i in range(9):
        u = (t / 8 + i * .37) % 1
        sx = int(45 + (i - 4) * 5 + math.sin(u * 6 + i) * 1.5)
        put(a, sx, int(110 - u * 30), 'ffffff' if u < .5 else 'fff0a0')
    cross(a, 45, 76 + round(.5 + .5 * math.sin(ph)), 26, 4, 8)
    man = moses(bob=1 if 3 <= t <= 5 else 0)
    man[(man[..., :3] == hx('b08a50')[0]).all(axis=2)] = (*hx('5f9c45')[0], 255)  # bóng trên cỏ
    paste(a, man, 2, 125)
    paste(a, sheep(t >= 4), 68, 133)
    paste(a, sheep(t < 4)[:, ::-1], 31, 137)
    return np.concatenate([a, np.full((HH, HW, 1), 255, np.uint8)], axis=2)


# ---------- Huy hiệu trên hai nút ----------
def badge(inside):
    """Huy hiệu tròn viền vàng 24×24."""
    a = np.zeros((24, 24, 4), np.uint8)
    for r, colour in ((11.9, INK), (10.9, 'c98a3c'), (8.7, INK), (7.7, inside)):
        disc(a, 11.5, 11.5, r, r, colour)
    y, x = np.mgrid[0:24, 0:24]
    r = np.hypot(x - 11.5, y - 11.5)
    rim = (r <= 10.9) & (r > 8.7)
    a[rim & (x + y < 20)] = (*hx('ffe48a')[0], 255)
    a[rim & (x + y > 27)] = (*hx('9a6428')[0], 255)
    return a


def old_testament():
    """Hai bia đá Mười Điều Răn."""
    a = badge('9c3a34')
    for x0 in (6, 13):
        for y in range(7, 17):
            for x in range(x0, x0 + 5):
                if y == 7 and x in (x0, x0 + 4):
                    continue
                put(a, x, y, 'fff6dc' if x == x0 or y == 7 else 'c9bba0' if x == x0 + 4 or y == 16 else 'e8dcc2')
        for y in (9, 11, 13):
            for x in range(x0 + 1, x0 + 4 - (y == 13)):
                put(a, x, y, '7a6652')
    return a


def new_testament():
    """Thập giá trong ánh sáng."""
    a = badge('5f9cc4')
    disc(a, 11.5, 10.5, 5.3, 5.3, '98c9e2')
    disc(a, 11.5, 10.5, 3.6, 3.6, 'fff0b8')
    cross(a, 12, 6, 11, 2, 4)
    return a


# ---------- Icon ----------
# Lưới 54×54 ứng với 108 dp của icon thích ứng, nên mọi mật độ đều phóng số
# nguyên. Máy chỉ chắc chắn hiện hình tròn đường kính 33 ô ở giữa.
GRID = 54


def icon_background():
    a = np.zeros((GRID, GRID, 3), np.uint8)
    a[:] = hx('3f78a6')[0]
    on, far = rays(GRID, GRID, 26.5, 23.5, turn=math.pi, count=12)
    a[on > 0] = hx('5f9cc4')[0]
    disc(a, 26.5, 23.5, 13.5, 13.5, '98c9e2')
    disc(a, 26.5, 23.5, 10.5, 10.5, 'fff0b8')
    return a


def icon_foreground():
    a = np.zeros((GRID, GRID, 4), np.uint8)
    book(a, 27, 28, 11, 8, lines=False)
    cross(a, 27, 13, 14, 4, 6)
    return a


def icon_monochrome():
    """Bản một màu cho giao diện icon theo chủ đề của Android 13."""
    s = icon_foreground()
    keep = (s[..., 3] > 0) & ~(s[..., :3] == hx(INK)[0]).all(axis=2)
    keep &= ~(s[..., :3] == hx('d9c39a')[0]).all(axis=2)
    a = np.zeros_like(s)
    a[keep] = 255
    return a


def write(path, a, size, how=Image.NEAREST):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(a).resize((size, size), how).save(path, optimize=True)


def icons():
    back, front = icon_background(), icon_foreground()
    whole = back.copy()
    paste(whole, front, 0, 0)
    for name, density in (('mdpi', 1), ('hdpi', 1.5), ('xhdpi', 2), ('xxhdpi', 3), ('xxxhdpi', 4)):
        folder = f'{RES}/mipmap-{name}'
        for layer, art in (('background', back), ('foreground', front), ('monochrome', icon_monochrome())):
            write(f'{folder}/ic_launcher_{layer}.png', art, int(108 * density))
        # Android 7 chưa có icon thích ứng: 36 ô giữa, bo góc.
        old = np.dstack([whole, np.full((GRID, GRID), 255, np.uint8)])[9:45, 9:45]
        for i, cut in enumerate((4, 2, 1, 1)):
            for row in (i, -1 - i):
                old[row, :cut] = 0
                old[row, -cut:] = 0
        big = Image.fromarray(old).resize((36 * 16,) * 2, Image.NEAREST)
        write(f'{folder}/ic_launcher.png', np.array(big), int(48 * density), Image.BOX)
    # Ảnh 512×512 để nộp lên Google Play: 32 ô giữa, mỗi ô 16 pixel.
    write('store/icon-512.png', whole[11:43, 11:43], 512)


if __name__ == '__main__':
    os.makedirs('assets/art/home', exist_ok=True)
    Image.fromarray(np.concatenate([home(t) for t in range(8)], axis=1)[..., :3]).save(
        'assets/art/home/home.png', optimize=True)
    for name, art in (('old_testament', old_testament()), ('new_testament', new_testament())):
        Image.fromarray(art).save(f'assets/art/home/{name}.png', optimize=True)
    icons()
