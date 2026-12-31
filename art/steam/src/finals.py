"""Makes the Steam store set in art/steam/ from Chris's finished pictures in art/steam/src/final/ (2026-12-31).
Adds the title where the picture leaves room for it, blanks the radio glass on the library hero (Steam allows no words there), and saves
every file at Steam's exact size with no hidden details. Run from the repo root: python3 -I art/steam/src/finals.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = "art/steam/src/final/", "art/steam/"
rgb = lambda n: Image.open(SRC + n + ".png").convert("RGB")
def save(im, name, size, **kw): assert im.size == size, (name, im.size); im.save(OUT + name, **kw); print(name, size)

# the title: magenta keyed out by how much green shows (the lettering is one pale gold, magenta has no green)
a = np.asarray(rgb("logo_magenta")).astype(float)
solid = a[a[..., 1] > 225]; gold = np.median(solid, 0); alpha = np.clip(a[..., 1] / gold[1], 0, 1); alpha[alpha < .04] = 0; alpha[alpha > .97] = 1
T = Image.fromarray(np.dstack([np.broadcast_to(gold, a.shape), alpha * 255]).round().astype("uint8")); T = T.crop(T.getchannel("A").point(lambda v: 255 if v > 128 else 0).getbbox())
def title(w):
    m = T.getchannel("A").resize((w, round(T.height * w / T.width)), Image.LANCZOS); t = Image.new("RGBA", m.size, tuple(int(v) for v in gold) + (255,)); t.putalpha(m); return t
def put(im, frac, cx, cy):
    t = title(round(im.width * frac)); c = im.convert("RGBA"); c.alpha_composite(t, (round(im.width * cx - t.width / 2), round(im.height * cy - t.height / 2))); return c.convert("RGB")
save(title(1280), "library_logo_1280.png", (1280, title(1280).height))

# header and main capsule (Chris 2026-12-31): the radio slid left past its first letter column, the window a little right, a bigger title between
def slide(name,k,y0,shift,wshift,tw,cy):
    """k: scale against the header; the wall stays put, the radio slides left over it, the window slides right"""
    im=rgb(name);a=np.asarray(im).astype(float);H,W,_=a.shape
    r,g,b=a[...,0],a[...,1],a[...,2]
    lim=int(470*k);edge=np.zeros(H,int)
    for y in range(H):
        v=np.nonzero((r[y,:lim]>85)|(r[y,:lim]-b[y,:lim]>45))[0];edge[y]=v.max()+1 if len(v) else 0
    # steady the edge row to row
    e2=np.array([int(np.median(edge[max(0,y-2):y+3])) for y in range(H)]);edge=np.maximum(e2,np.minimum(edge,e2+2))
    mid=int(np.median(edge));edge=np.where(np.arange(H)>H//2,np.maximum(edge,mid),edge)
    reg=a[int(30*k):int(300*k),int(470*k):int(800*k)]
    c=[(np.abs(reg[:,p:]-reg[:,:-p]).mean(),p) for p in range(int(110*k),int(140*k))];P=min(c)[1]
    wl=int(812*k);x=np.arange(W);src=x.copy()
    lo=int(475*k);hi=int(795*k)
    while (src<lo).any():src[src<lo]+=P
    while (src>=hi).any():src[src>=hi]-=P
    wall=a[:,src].copy()
    s=round(shift*k);ws=round(wshift*k);yy,xx=np.mgrid[0:H,0:W]
    ne=(edge-s)[:,None]
    d=np.clip((xx-ne)/(38*k),0,1);wall*=(.6+.4*d)[...,None]
    # window: frame from its left edge, sill sticks out further at the bottom
    left=np.full(H,W)
    for y in range(H):
        v=np.nonzero((r[y,int(795*k):]>62))[0];left[y]=int(795*k)+v.min()-1 if len(v) else W
    med=int(np.median(left));
    left=np.where(np.arange(H)<int((385)*k+y0),np.minimum(left,med),left)
    left=np.array([int(np.median(left[max(0,y-2):y+3])) for y in range(H)])
    Y=np.arange(H);u=(Y>int(385*k+y0))&(Y<int(414*k+y0));left=np.where(u,np.minimum(left,int(811*k)),left)
    nl=(left+ws)[:,None];d=np.clip((nl-xx)/(26*k),0,1);wall*=(.65+.35*d)[...,None]
    out=wall
    sl=np.zeros_like(a);sl[:,:W-s]=a[:,s:];m=xx<ne;out[m]=sl[m]
    sr=np.zeros_like(a);sr[:,ws:]=a[:,:W-ws];m=xx>=nl;out[m]=sr[m]
    o=Image.fromarray(out.clip(0,255).astype('uint8'))
    e=int(np.median(edge))-s;w0=med+ws;w=round(tw*k);t=title(w)
    o.paste(t,(round((e+w0)/2-w/2),round(H*cy-t.height/2)),t);return o
head = slide("header_no_title", 1, 0, 58, 22, 448, .47)
save(head, "header_capsule_920x430.png", (920, 430)); save(head, "library_header_920x430.png", (920, 430))
save(slide("main_no_title", 1232 / 920, 64, 58, 22, 448, .46), "main_capsule_1232x706.png", (1232, 706))
save(rgb("small"), "small_capsule_462x174.png", (462, 174))
save(put(rgb("vertical_no_title"), .76, .5, .83), "vertical_capsule_748x896.png", (748, 896))
save(put(rgb("library_no_title"), .76, .5, .372), "library_capsule_600x900.png", (600, 900))

# the hero: dark empty glass over the letters, inside the brass frame
h = rgb("hero_lettered"); s = 4
quad = [(2813, 551), (3197, 530), (3197, 917), (2813, 917)]; r = 9
m = Image.new("L", (460 * s, 460 * s), 0); d = ImageDraw.Draw(m); pts = [((x - 2780) * s, (y - 500) * s) for x, y in quad]
inner = [(pts[0][0] + r * s, pts[0][1] + r * s), (pts[1][0] - r * s, pts[1][1] + r * s), (pts[2][0] - r * s, pts[2][1] - r * s), (pts[3][0] + r * s, pts[3][1] - r * s)]
d.polygon(inner, fill=255); d.line(inner + inner[:2], fill=255, width=2 * r * s, joint="curve")
for x, y in inner: d.ellipse((x - r * s, y - r * s, x + r * s, y + r * s), fill=255)
m = m.resize((460, 460), Image.BOX)
yy, xx = np.mgrid[0:460, 0:460]; g = np.clip(1 - np.hypot((xx - 230) / 230, (yy - 60) / 330), 0, 1)[..., None]
glass = Image.fromarray((np.array([10, 5, 4]) + g * np.array([20, 13, 9])).round().astype("uint8"))
q = glass.resize((115, 115), Image.BOX).resize((460, 460), Image.NEAREST)   # the picture's own chunky pixels
h.paste(q, (2780, 500), m); save(h, "library_hero_3840x1240.png", (3840, 1240))

save(rgb("page"), "page_background_1438x810.png", (1438, 810))
save(rgb("icon_512"), "shortcut_icon_512x512.png", (512, 512)); save(rgb("icon_184"), "app_icon_184x184.jpg", (184, 184), quality=95, subsampling=0)
