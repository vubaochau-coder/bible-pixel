"""Công cụ vẽ pixel dùng chung cho các script trong thư mục này."""
import numpy as np, math
from PIL import Image, ImageDraw
W,H=180,200; N=8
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
def set_canvas(w,h):
    """Đổi cỡ khung vẽ. Gọi trước khi `from pixelart import *`, vì các script lấy X, Y, W, H lúc import."""
    global W,H,X,Y,BAY
    W,H=w,h
    Y,X=np.mgrid[0:H,0:W].astype(float)
    BAY=np.tile(B,(H//4+1,W//4+1))[:H,:W]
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


def sprite(rows, palette, w, h, dx=0, dy=0):
    """Vẽ sprite từ các dòng ký tự lên khung trong suốt w×h; "." là trong suốt."""
    a = np.zeros((h, w, 4), np.uint8)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in palette and 0 <= j + dy < h and 0 <= i + dx < w:
                a[j + dy, i + dx] = (*hx(palette[ch])[0], 255)
    return a


def disc(a, cx, cy, rx, ry, colour):
    """Tô hình bầu dục lên ảnh RGB hoặc RGBA."""
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    c = hx(colour)[0]
    a[((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1] = c if a.shape[2] == 3 else (*c, 255)


def save(path, frames):
    """Lưu các khung hình thành một hàng ngang."""
    a = np.concatenate(frames, axis=1)
    Image.fromarray(a).save(f'assets/art/{path}.png', optimize=True)
