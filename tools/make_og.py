"""Render the Open Graph preview card (1200x630) for reynold-agus.

Draws the same scene as the canvas page so link previews match the site.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1200, 630
S = 3  # supersample factor
w, h = W * S, H * S
random.seed(7)

img = Image.new("RGB", (w, h))
d = ImageDraw.Draw(img)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---- sky gradient ----
stops = [
    (0.00, (3, 5, 14)),
    (0.38, (6, 12, 28)),
    (0.68, (12, 23, 48)),
    (0.88, (21, 35, 64)),
    (1.00, (29, 44, 77)),
]
horizon = h * 0.665
for y in range(int(horizon) + 1):
    t = y / horizon
    for i in range(len(stops) - 1):
        y0, c0 = stops[i]
        y1, c1 = stops[i + 1]
        if y0 <= t <= y1:
            d.line([(0, y), (w, y)], fill=lerp(c0, c1, (t - y0) / (y1 - y0)))
            break

# milky band
band = Image.new("RGBA", (w, h), (0, 0, 0, 0))
bd = ImageDraw.Draw(band)
bd.polygon([(0, h * 0.30), (w, h * 0.02), (w, h * 0.30), (0, h * 0.58)],
           fill=(96, 140, 210, 20))
band = band.filter(ImageFilter.GaussianBlur(40 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), band).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img)

# ---- stars ----
glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for _ in range(340):
    x = random.uniform(0, w)
    y = (random.random() ** 1.25) * h * 0.64
    depth = random.random()
    r = (0.35 + depth * 1.35) * S * 0.9
    a = int((0.28 + depth * 0.55) * 255)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(238, 246, 255, 255) if False else (236, 244, 255))
    if r > 1.05 * S:
        gr = r * 5.5
        gd.ellipse([x - gr, y - gr, x + gr, y + gr], fill=(200, 222, 255, int(a * 0.22)))
glow = glow.filter(ImageFilter.GaussianBlur(3 * S))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

# ---- crescent moon ----
mx, my = w * 0.755, h * 0.185
R = min(w, h) * 0.058
halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse([mx - R * 5.2, my - R * 5.2, mx + R * 5.2, my + R * 5.2],
           fill=(150, 185, 235, 46))
halo = halo.filter(ImageFilter.GaussianBlur(R * 1.6))
img = Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB")
d = ImageDraw.Draw(img)

# crescent built from an alpha mask so the sky shows through the bite
mask = Image.new("L", (int(R * 4), int(R * 4)), 0)
mk = ImageDraw.Draw(mask)
c = R * 2
mk.ellipse([c - R, c - R, c + R, c + R], fill=255)
mk.ellipse([c + R * 0.26, c - R * 1.18, c + R * 2.20, c + R * 1.04], fill=0)
mask = mask.filter(ImageFilter.GaussianBlur(R * 0.012))

face = Image.new("RGBA", mask.size, (0, 0, 0, 0))
fd2 = ImageDraw.Draw(face)
for yy in range(face.size[1]):
    t = yy / face.size[1]
    col = lerp((255, 255, 255), (205, 220, 240), t)
    fd2.line([(0, yy), (face.size[0], yy)], fill=col + (255,))
face.putalpha(mask)
img.paste(face, (int(mx - c), int(my - c)), face)
d = ImageDraw.Draw(img)

# ---- hills ----
def hill(base_t, amp, freq, phase, color):
    pts = [(0, h)]
    steps = 120
    for i in range(steps + 1):
        t = i / steps
        x = t * w
        y = h * base_t - math.sin(t * freq * math.pi + phase) * h * amp \
            - math.sin(t * freq * 2.7 + phase * 1.7) * h * amp * 0.38
        pts.append((x, y))
    pts.append((w, h))
    d.polygon(pts, fill=color)


hill(0.615, 0.055, 1.6, 0.4, (10, 17, 34))
hill(0.655, 0.045, 2.4, 2.1, (8, 14, 28))

# ---- utility pole + sagging wires ----
px, ptop = w * 0.84, h * 0.315
trackY = h * 0.700
d.line([(px, ptop), (px, trackY)], fill=(150, 172, 202), width=int(1.7 * S))
d.line([(px - 20 * S, ptop + 16 * S), (px + 20 * S, ptop + 16 * S)],
       fill=(150, 172, 202), width=int(1.7 * S))
d.line([(px - 15 * S, ptop + 34 * S), (px + 15 * S, ptop + 34 * S)],
       fill=(150, 172, 202), width=int(1.7 * S))

wire = Image.new("RGBA", (w, h), (0, 0, 0, 0))
wd = ImageDraw.Draw(wire)
for off, yy in ((-20 * S, 16 * S), (0, 34 * S), (20 * S, 16 * S)):
    pts = []
    for i in range(41):
        t = i / 40
        x = px + off + (0 - (px + off)) * t
        y = (ptop + yy) + (ptop + yy + h * 0.135 - (ptop + yy)) * t \
            - math.sin(math.pi * t) * h * 0.085
        pts.append((x, y))
    wd.line(pts, fill=(150, 172, 202, 52), width=int(1.1 * S), joint="curve")
img = Image.alpha_composite(img.convert("RGBA"), wire).convert("RGB")
d = ImageDraw.Draw(img)

# ---- track ----
d.rectangle([0, trackY, w, trackY + 5 * S], fill=(7, 11, 20))
d.rectangle([0, trackY, w, trackY + 1.2 * S], fill=(52, 64, 84))

# ---- train ----
cw, ch = L_carW = 92 * S, 26 * S
gap = 8 * S
cars = 5
tx = w * 0.115
ty = trackY - ch

beam = Image.new("RGBA", (w, h), (0, 0, 0, 0))
bd = ImageDraw.Draw(beam)
headX = tx + cars * (cw + gap)
bd.polygon([(headX, ty + ch * 0.35), (headX + cw * 2.6, ty - ch * 0.4),
            (headX + cw * 2.6, ty + ch * 1.5)], fill=(255, 240, 190, 60))
beam = beam.filter(ImageFilter.GaussianBlur(6 * S))
img = Image.alpha_composite(img.convert("RGBA"), beam).convert("RGB")
d = ImageDraw.Draw(img)

for c in range(cars):
    cx = tx + c * (cw + gap)
    d.rounded_rectangle([cx, ty, cx + cw, ty + ch], radius=2 * S, fill=(13, 21, 38))
    d.rectangle([cx + 2 * S, ty, cx + cw - 2 * S, ty + 1.4 * S], fill=(58, 74, 100))
    winw = cw / 6
    for k in range(4):
        wx = cx + winw * (k + 1)
        d.rectangle([wx, ty + ch * 0.26, wx + winw * 0.72, ty + ch * 0.62],
                    fill=(255, 214, 140))
    d.rectangle([cx + cw * 0.12, ty + ch, cx + cw * 0.30, ty + ch + 2 * S],
                fill=(5, 10, 18))
    d.rectangle([cx + cw * 0.68, ty + ch, cx + cw * 0.86, ty + ch + 2 * S],
                fill=(5, 10, 18))

# headlight + bloom
hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
hd = ImageDraw.Draw(hl)
hx, hy = headX - 2 * S, ty + ch * 0.5
hd.ellipse([hx - 14 * S, hy - 14 * S, hx + 14 * S, hy + 14 * S],
           fill=(255, 238, 190, 150))
hl = hl.filter(ImageFilter.GaussianBlur(7 * S))
img = Image.alpha_composite(img.convert("RGBA"), hl).convert("RGB")
d = ImageDraw.Draw(img)
d.ellipse([hx - 2.2 * S, hy - 2.2 * S, hx + 2.2 * S, hy + 2.2 * S],
          fill=(255, 250, 224))

# ---- ground ----
gstops = [(0.0, (10, 19, 34)), (0.35, (6, 12, 22)), (1.0, (2, 4, 10))]
for y in range(int(trackY + 4 * S), h):
    t = (y - trackY) / (h - trackY)
    for i in range(len(gstops) - 1):
        y0, c0 = gstops[i]
        y1, c1 = gstops[i + 1]
        if y0 <= t <= y1:
            d.line([(0, y), (w, y)], fill=lerp(c0, c1, (t - y0) / (y1 - y0)))
            break

wash = Image.new("RGBA", (w, h), (0, 0, 0, 0))
wd = ImageDraw.Draw(wash)
wd.ellipse([w * 0.75 - h * 0.6, trackY - h * 0.4, w * 0.75 + h * 0.6, trackY + h * 0.8],
           fill=(120, 158, 215, 26))
wash = wash.filter(ImageFilter.GaussianBlur(50 * S))
img = Image.alpha_composite(img.convert("RGBA"), wash).convert("RGB")
d = ImageDraw.Draw(img)

# ---- grass ----
for i in range(200):
    bx = (i / 200) * w + random.uniform(-10, 10) * S
    gh = random.uniform(0.05, 0.15) * h
    sway = random.uniform(-0.20, 0.20) * gh
    d.line([(bx, h), (bx + sway * 0.5, h - gh * 0.55), (bx + sway, h - gh)],
           fill=(46, 72, 110), width=int(random.uniform(1.0, 2.1) * S), joint="curve")

# ---- fireflies ----
ff = Image.new("RGBA", (w, h), (0, 0, 0, 0))
fd = ImageDraw.Draw(ff)
for _ in range(18):
    fx = random.uniform(0, w)
    fy = random.uniform(trackY + h * 0.02, h * 0.97)
    rr = random.uniform(5, 11) * S
    fd.ellipse([fx - rr, fy - rr, fx + rr, fy + rr], fill=(206, 255, 150, 70))
    fd.ellipse([fx - 1.3 * S, fy - 1.3 * S, fx + 1.3 * S, fy + 1.3 * S],
               fill=(240, 255, 200, 235))
ff = ff.filter(ImageFilter.GaussianBlur(2 * S))
img = Image.alpha_composite(img.convert("RGBA"), ff).convert("RGB")

# ---- subtle vignette ----
vig = Image.new("L", (w, h), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-w * 0.25, -h * 0.35, w * 1.25, h * 1.35], fill=255)
vig = vid = vig.filter(ImageFilter.GaussianBlur(120 * S))
black = Image.new("RGB", (w, h), (0, 0, 0))
img = Image.composite(img, black, vig)

img = img.resize((W, H), Image.LANCZOS)
img.save("/root/reynold-agus/og-cover.jpg", quality=92, optimize=True,
         progressive=True)
print("saved", img.size)
