#!/usr/bin/env python3
"""Sleepy owl barista pouring a crooked latte heart. PIL only, 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

W = 2048  # supersample 2x, downscale at end
random.seed(1217)
img = Image.new("RGB", (W, W), (250, 225, 190))
d = ImageDraw.Draw(img, "RGBA")

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def grad(y0, y1, top, bot, x0=0, x1=W):
    for y in range(y0, y1):
        d.line([(x0, y), (x1, y)], fill=lerp(top, bot, (y - y0) / max(1, y1 - y0)))
def ell(box, **kw): d.ellipse(box, **kw)
def bez(p0, p1, p2, p3, n=60):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return pts
def curve(pts, fill, width): d.line(pts, fill=fill, width=width, joint="curve")
def heart_pts(cx, cy, s, rot_deg, squash=1.0, lopsided=0.0):
    pts = []
    for i in range(140):
        t = 2 * math.pi * i / 140
        x = 16 * math.sin(t) ** 3
        y = 13*math.cos(t) - 5*math.cos(2*t) - 2*math.cos(3*t) - math.cos(4*t)
        x *= (1.0 - lopsided) if x < 0 else (1.0 + lopsided)   # one lobe bigger
        x += 1.6 * math.sin(t * 3) * lopsided * 4              # wobbly edge
        pts.append((x * s, -y * s * squash))
    r = math.radians(rot_deg); c, sn = math.cos(r), math.sin(r)
    return [(cx + x*c - y*sn, cy + x*sn + y*c) for x, y in pts]

# ---------- cafe wall ----------
grad(0, 1600, (252, 214, 168), (246, 190, 140))
for i in range(90):  # warm speckles
    x, y = random.uniform(0, W), random.uniform(0, 1500)
    r = random.uniform(3, 9); ell([x-r, y-r, x+r, y+r], fill=(255, 235, 200, 70))

# arched morning window (left)
d.rounded_rectangle([90, 120, 640, 1020], 260, fill=(146, 92, 58))
win = Image.new("RGB", (500, 850)); wd = ImageDraw.Draw(win)
for y in range(850):
    wd.line([(0, y), (500, y)], fill=lerp((255, 226, 160), (255, 178, 120), y / 850))
wd.ellipse([290, 90, 470, 270], fill=(255, 244, 190))            # sun
wd.ellipse([250, 50, 510, 310], outline=(255, 238, 170), width=14)
for cx, cy, s in [(120, 180, 1), (330, 330, .7), (90, 420, .6)]:  # clouds
    for dx, dy, r in [(0, 0, 55), (60, 10, 42), (-58, 14, 40)]:
        wd.ellipse([cx+dx*s-r*s, cy+dy*s-r*s*.6, cx+dx*s+r*s, cy+dy*s+r*s*.6], fill=(255, 248, 230))
wd.polygon([(0, 850), (0, 640), (170, 540), (340, 660), (500, 580), (500, 850)], fill=(214, 138, 92))
wd.polygon([(0, 850), (0, 740), (200, 660), (500, 760), (500, 850)], fill=(178, 104, 70))
mask = Image.new("L", (500, 850), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 500, 850], 235, fill=255)
img.paste(win, (115, 145), mask); d = ImageDraw.Draw(img, "RGBA")
d.line([(365, 150), (365, 990)], fill=(146, 92, 58), width=22)
d.line([(120, 570), (610, 570)], fill=(146, 92, 58), width=22)
# sun rays into room
for pts in [[(640, 260), (1500, 700), (1500, 980), (640, 620)],
            [(640, 700), (1350, 1180), (1350, 1400), (640, 980)]]:
    d.polygon(pts, fill=(255, 236, 180, 46))
# little plant on sill
d.polygon([(210, 1010), (330, 1010), (305, 1090), (235, 1090)], fill=(196, 96, 70))
for a in (-50, -25, 0, 25, 50):
    ex, ey = 270 + 95*math.sin(math.radians(a)), 1010 - 120*math.cos(math.radians(a))
    curve(bez((270, 1015), (270, 950), (ex, ey+40), (ex, ey)), (90, 150, 90), 13)
    ell([ex-26, ey-16, ex+26, ey+16], fill=(110, 175, 105))

# shelf with jars + cups (right wall)
d.rounded_rectangle([1400, 430, 1980, 468], 12, fill=(150, 96, 60))
for x, c, h in [(1460, (240, 200, 150), 150), (1600, (196, 120, 84), 190), (1750, (150, 190, 175), 140)]:
    d.rounded_rectangle([x, 430-h, x+105, 430], 18, fill=c, outline=(120, 74, 48), width=6)
    d.rounded_rectangle([x-6, 430-h-26, x+111, 430-h+8], 10, fill=(120, 74, 48))
    for i in range(6):
        bx, by = x+18+random.uniform(0, 66), 430-24-random.uniform(0, h-60)
        ell([bx-11, by-8, bx+11, by+8], fill=(110, 66, 40))
for x, c in [(1885, (235, 110, 95)), (1885, None)]:
    pass
d.rounded_rectangle([1890, 350, 1965, 430], 14, fill=(235, 110, 95), outline=(150, 70, 58), width=6)
d.arc([1940, 362, 2005, 418], -80, 80, fill=(150, 70, 58), width=11)
# chalkboard doodle (cup icon, no text)
d.rounded_rectangle([1450, 560, 1960, 880], 24, fill=(84, 96, 88), outline=(146, 92, 58), width=18)
d.rounded_rectangle([1600, 660, 1780, 790], 26, outline=(245, 240, 220), width=13)
d.arc([1755, 685, 1860, 765], -80, 80, fill=(245, 240, 220), width=13)
curve(bez((1655, 630), (1625, 590), (1685, 560), (1655, 520)), (245, 240, 220), 11)
curve(bez((1730, 630), (1700, 590), (1760, 560), (1730, 520)), (245, 240, 220), 11)
d.polygon(heart_pts(1690, 725, 2.6, 14, squash=.9, lopsided=.25), fill=(245, 240, 220))

# hanging lamps
for x in (830, 1180, 1620):
    d.line([(x, 0), (x, 190)], fill=(110, 70, 45), width=9)
    ell([x-105, 150, x+105, 330], fill=(255, 214, 130, 60))
    d.polygon([(x-95, 300), (x+95, 300), (x+42, 185), (x-42, 185)], fill=(84, 130, 125), outline=(58, 96, 92))
    ell([x-30, 285, x+30, 345], fill=(255, 226, 150))

# bunting
curve(bez((660, 90), (1050, 230), (1500, 230), (1990, 80)), (150, 96, 60), 7)
cols = [(235, 110, 95), (250, 196, 110), (120, 185, 165), (240, 150, 170)]
for i in range(9):
    t = (i + .5) / 9
    pts = bez((660, 90), (1050, 230), (1500, 230), (1990, 80))
    x, y = pts[int(t * 60)]
    d.polygon([(x-42, y), (x+42, y), (x, y+92)], fill=cols[i % 4])

# ---------- counter ----------
d.rectangle([0, 1560, W, W], fill=(160, 104, 64))
d.rectangle([0, 1500, W, 1590], fill=(196, 138, 88))
d.rectangle([0, 1500, W, 1524], fill=(222, 168, 112))
for y in range(1660, W, 128):
    d.line([(0, y), (W, y)], fill=(138, 88, 52), width=8)
for x in range(120, W, 300):
    d.line([(x, 1590), (x-40, W)], fill=(146, 94, 56), width=6)
ell([250, 1560, 1150, 1660], fill=(90, 50, 28, 70))   # owl shadow
ell([1080, 1780, 1960, 1900], fill=(90, 50, 28, 80))  # mug shadow

# ---------- OWL ----------
OX, OY = 690, 1010  # body centre
# ear tufts (ruffled)
for sgn in (-1, 1):
    base = (OX + sgn*300, OY-430)
    for k, (dx, dy) in enumerate([(0, -190), (sgn*95, -150), (sgn*150, -70)]):
        d.polygon([(base[0]-sgn*70, base[1]+60), (base[0]+sgn*80, base[1]+40),
                   (base[0]+dx, base[1]+dy)], fill=(122, 78, 48) if k % 2 else (140, 92, 56))
# stray ruffled feathers sticking out
for ang in range(0, 360, 24):
    a = math.radians(ang)
    x1, y1 = OX + 395*math.cos(a), OY + 500*math.sin(a)
    if y1 > 1500: continue
    x2, y2 = OX + 445*math.cos(a+.12), OY + 555*math.sin(a+.12)
    curve([(x1, y1), ((x1+x2)/2+14*math.sin(a), (y1+y2)/2), (x2, y2)], (122, 78, 48), 17)
# body
ell([OX-410, OY-520, OX+410, OY+560], fill=(154, 102, 62), outline=(110, 68, 40), width=10)
# scalloped feather rows on body sides
for row in range(6):
    for sgn in (-1, 1):
        for i in range(3):
            x = OX + sgn*(300 - i*36) ; y = OY - 60 + row*105
            d.arc([x-52, y-40, x+52, y+52], 15, 165, fill=(126, 82, 48), width=11)
# belly
ell([OX-265, OY-60, OX+265, OY+545], fill=(250, 230, 196))
for row in range(4):
    for i in range(-2, 3):
        x, y = OX + i*92 + (row % 2)*40, OY + 90 + row*105
        d.arc([x-40, y-30, x+40, y+40], 15, 165, fill=(228, 196, 152), width=9)
# heart-shaped facial disc
face = heart_pts(OX, OY-300, 21.5, 0, squash=0.92)
d.polygon(face, fill=(253, 238, 210), outline=(196, 150, 104))
# sleepy brows (one raised higher = comedy)
curve(bez((OX-300, OY-520), (OX-210, OY-575), (OX-110, OY-565), (OX-45, OY-515)), (110, 68, 40), 20)
curve(bez((OX+55, OY-470), (OX+140, OY-505), (OX+240, OY-495), (OX+300, OY-450)), (110, 68, 40), 20)
# eyes: left droopy-open, right HALF-SHUT
def eye(cx, cy, lid_frac):
    ell([cx-118, cy-118, cx+118, cy+118], fill=(255, 252, 244), outline=(150, 104, 66), width=7)
    ell([cx-72, cy-52, cx+72, cy+92], fill=(84, 50, 30))          # iris low = sleepy gaze down at mug
    ell([cx-40, cy-20, cx+40, cy+60], fill=(38, 24, 16))
    ell([cx+8, cy-38, cx+44, cy-2], fill=(255, 255, 255))
    ell([cx-38, cy+34, cx-14, cy+58], fill=(255, 240, 210))
    lid_y = cy - 118 + int(236 * lid_frac)
    dy = (lid_y - cy) / 122.0
    a0 = math.degrees(math.asin(max(-1, min(1, dy))))  # chord angle
    arc = [(cx + 122*math.cos(math.radians(a)), cy + 122*math.sin(math.radians(a)))
           for a in range(180 - int(a0), 360 + int(a0) + 1, 4)]
    d.polygon(arc + [(cx + 100, lid_y + 26), (cx, lid_y + 38), (cx - 100, lid_y + 26)],
              fill=(176, 120, 74))
    for dx in (-62, 0, 62):  # feather scallops on lid
        d.arc([cx+dx-34, lid_y-72, cx+dx+34, lid_y-6], 15, 165, fill=(150, 98, 58), width=8)
    # feather edge of lid + lash line
    curve(bez((cx-118, lid_y), (cx-40, lid_y+34), (cx+50, lid_y+34), (cx+118, lid_y)), (96, 58, 34), 15)
    for dx in (-70, 0, 70):
        curve([(cx+dx, lid_y+22), (cx+dx-8, lid_y+52)], (96, 58, 34), 10)
eye(OX-185, OY-300, 0.30)   # droopy
eye(OX+185, OY-285, 0.62)   # half-shut (lower = nodding)
# under-eye sleepy bags
for cx in (OX-185, OX+185):
    d.arc([cx-85, OY-215, cx+85, OY-120], 20, 160, fill=(214, 168, 122), width=10)
# beak: tiny, slightly open yawn-ish
d.polygon([(OX-52, OY-150), (OX+52, OY-150), (OX, OY-78)], fill=(244, 158, 62), outline=(196, 116, 40))
d.polygon([(OX-34, OY-112), (OX+34, OY-112), (OX, OY-70)], fill=(160, 80, 52))
# blush
for cx in (OX-300, OX+300):
    ell([cx-62, OY-185, cx+62, OY-115], fill=(248, 150, 130, 150))
# head ruffle sprig on top
for dx, dy in [(-30, -150), (25, -175), (75, -130)]:
    curve(bez((OX, OY-500), (OX+dx*.4, OY-580), (OX+dx, OY-560+dy*.4), (OX+dx, OY-500+dy)), (122, 78, 48), 16)

# apron (teal, over belly)
d.polygon([(OX-235, OY+150), (OX+235, OY+150), (OX+300, OY+545), (OX-300, OY+545)],
          fill=(72, 148, 140), outline=(50, 112, 106))
curve(bez((OX-235, OY+160), (OX-200, OY-40), (OX+200, OY-40), (OX+235, OY+160)), (50, 112, 106), 26)
d.rectangle([OX-300, OY+330, OX+300, OY+372], fill=(250, 214, 150))  # waist strap
d.rounded_rectangle([OX-105, OY+405, OX+105, OY+535], 22, fill=(62, 132, 125), outline=(250, 214, 150), width=8)
d.polygon(heart_pts(OX, OY+468, 3.4, -10, squash=.95, lopsided=.2), fill=(250, 214, 150))
for i in range(-3, 4):  # stitching
    d.line([(OX+i*78-22, OY+178), (OX+i*78+22, OY+178)], fill=(220, 245, 238), width=7)

# left wing resting + towel
d.polygon(bez((OX-360, OY+80), (OX-520, OY+260), (OX-480, OY+520), (OX-300, OY+540)) +
          bez((OX-300, OY+540), (OX-300, OY+300), (OX-300, OY+150), (OX-360, OY+80)),
          fill=(138, 90, 54), outline=(110, 68, 40))
for i in range(4):
    curve(bez((OX-400+i*22, OY+220+i*60), (OX-460, OY+330+i*55), (OX-420, OY+450+i*30), (OX-345, OY+500)),
          (112, 70, 42), 10)
d.polygon([(OX-430, OY+430), (OX-300, OY+400), (OX-285, OY+575), (OX-405, OY+590)], fill=(250, 244, 228), outline=(214, 196, 168))
d.line([(OX-420, OY+480), (OX-298, OY+452)], fill=(235, 110, 95), width=13)

# feet peeking on counter edge
for cx in (OX-170, OX+170):
    for dx in (-46, 0, 46):
        ell([cx+dx-30, 1535, cx+dx+30, 1595], fill=(244, 158, 62), outline=(196, 116, 40), width=5)

# ---------- right wing reaching to pitcher ----------
wing = bez((OX+330, OY+90), (OX+580, OY-30), (1330, 800), (1510, 835)) + \
       bez((1510, 935), (1280, 1030), (OX+480, OY+300), (OX+320, OY+330))
d.polygon(wing, fill=(138, 90, 54), outline=(110, 68, 40))
for i in range(3):
    curve(bez((OX+380, OY+170+i*55), (OX+620, OY+90+i*60), (1280, 880+i*42), (1470, 880+i*26)),
          (112, 70, 42), 10)

# ---------- MUG (big, foreground right) ----------
MX, MY = 1455, 1330  # top centre
# saucer
ell([MX-470, 1805, MX+470, 1915], fill=(250, 240, 222), outline=(206, 180, 150), width=8)
ell([MX-350, 1832, MX+350, 1892], outline=(226, 204, 172), width=7)
# handle
d.arc([MX+300, 1400, MX+560, 1720], -75, 75, fill=(206, 84, 70), width=64)
d.arc([MX+300, 1400, MX+560, 1720], -75, 75, fill=(235, 110, 95), width=40)
# body
body = [(MX-385, MY), (MX+385, MY), (MX+335, 1810), (MX-335, 1810)]
d.polygon(body, fill=(235, 110, 95))
d.polygon([(MX-385, MY), (MX-180, MY), (MX-205, 1810), (MX-335, 1810)], fill=(246, 140, 120))
d.polygon([(MX+230, MY), (MX+385, MY), (MX+335, 1810), (MX+205, 1810)], fill=(214, 92, 76))
for i, yy in enumerate((1520, 1640, 1760)):  # cream dots row
    for xx in range(MX-270, MX+300, 108):
        ell([xx-17, yy-17, xx+17, yy+17], fill=(255, 236, 205, 200))
d.line([(MX-385, MY+6), (MX-335, 1804)], fill=(170, 66, 54), width=9)
d.line([(MX+385, MY+6), (MX+335, 1804)], fill=(170, 66, 54), width=9)
curve(bez((MX-335, 1808), (MX-120, 1852), (MX+120, 1852), (MX+335, 1808)), (170, 66, 54), 9)
# coffee surface
ell([MX-385, MY-165, MX+385, MY+165], fill=(122, 72, 42), outline=(255, 240, 218), width=16)
ell([MX-345, MY-140, MX+345, MY+140], fill=(140, 84, 48))
for i in range(26):  # crema speckle
    a, rr = random.uniform(0, 6.28), random.uniform(.55, .95)
    x, y = MX + 330*rr*math.cos(a), MY + 128*rr*math.sin(a)
    ell([x-9, y-5, x+9, y+5], fill=(196, 140, 92, 160))
# THE crooked heart: big, tilted, one lobe fat, tail off-centre
d.polygon(heart_pts(MX+6, MY+2, 12.0, 16, squash=0.70, lopsided=0.20), fill=(255, 244, 220))
# little milk splodge + drip escaping the heart (comedy)
ell([MX+255, MY+72, MX+325, MY+108], fill=(255, 244, 220))
ell([MX+300, MY+100, MX+332, MY+128], fill=(255, 244, 220))
curve(bez((MX-215, MY+55), (MX-265, MY+85), (MX-300, MY+70), (MX-330, MY+95)), (255, 244, 220), 15)
# steam curls (left of stream)
for x0, ph in [(MX-345, 0), (MX-272, 2.1)]:
    pts = [(x0 + 30*math.sin((MY-200-y)/80 + ph), y) for y in range(MY-200, MY-425, -10)]
    curve(pts, (253, 242, 228), 11)

# ---------- pitcher (tilted, pouring) ----------
# drawn on own layer then rotated
pl = Image.new("RGBA", (560, 560), (0, 0, 0, 0)); pd = ImageDraw.Draw(pl)
pd.polygon([(150, 120), (410, 120), (380, 470), (185, 470)], fill=(196, 206, 214), outline=(130, 144, 156))
pd.polygon([(150, 120), (235, 120), (225, 470), (185, 470)], fill=(226, 234, 240))
pd.polygon([(330, 120), (410, 120), (380, 470), (320, 470)], fill=(168, 180, 192))
pd.ellipse([140, 82, 420, 158], fill=(255, 250, 238), outline=(130, 144, 156), width=8)  # milk surface
pd.polygon([(150, 130), (58, 190), (150, 235)], fill=(196, 206, 214), outline=(130, 144, 156))  # spout left-down after rotate
pd.arc([380, 170, 520, 400], -80, 80, fill=(130, 144, 156), width=30)  # handle
pd.line([(185, 468), (380, 468)], fill=(130, 144, 156), width=10)
pl = pl.resize((470, 470), Image.LANCZOS).rotate(36, resample=Image.BICUBIC, expand=True)
img.paste(pl, (1130, 600), pl); d = ImageDraw.Draw(img, "RGBA")
# milk stream: pitcher spout tip -> crooked heart notch, thin + wobbly (careful pour)
stream = bez((1288, 998), (1330, 1085), (1388, 1175), (1432, 1252))
curve(stream, (255, 250, 238), 16)
curve(stream, (255, 255, 252), 8)
for x, y, r in [(1312, 1052, 12), (1362, 1140, 10), (1408, 1215, 11)]:
    ell([x-r, y-r, x+r, y+r], fill=(255, 250, 238))
ell([1412, 1258, 1468, 1286], fill=(255, 250, 238))  # landing ripple
d.arc([1390, 1244, 1492, 1298], 10, 170, fill=(255, 244, 220), width=9)

# croissant plate (left foreground) + beans + spoon
ell([90, 1720, 560, 1845], fill=(250, 240, 222), outline=(206, 180, 150), width=8)
for cx, cy, r in [(210, 1765, 78), (325, 1745, 92), (440, 1765, 78)]:
    ell([cx-r, cy-r*.62, cx+r, cy+r*.62], fill=(222, 156, 84), outline=(180, 112, 54), width=7)
    d.arc([cx-r*.6, cy-r*.5, cx+r*.6, cy+r*.5], 200, 340, fill=(180, 112, 54), width=8)
for i in range(9):
    x, y = random.uniform(620, 1020), random.uniform(1840, 1970)
    ell([x-26, y-17, x+26, y+17], fill=(110, 66, 40))
    curve([(x-18, y), (x, y-6), (x+18, y)], (70, 40, 24), 6)
curve(bez((1690, 1935), (1820, 1905), (1930, 1945), (2010, 1920)), (170, 182, 194), 17)
ell([1600, 1905, 1715, 1965], fill=(196, 206, 214), outline=(130, 144, 156), width=6)

# sparkles
for x, y, s in [(1080, 620, 34), (1900, 1010, 28), (760, 330, 26), (1180, 1420, 24)]:
    d.polygon([(x, y-s), (x+s*.28, y-s*.28), (x+s, y), (x+s*.28, y+s*.28),
               (x, y+s), (x-s*.28, y+s*.28), (x-s, y), (x-s*.28, y-s*.28)], fill=(255, 240, 190))

img = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", img.size, os.path.getsize("/output/entry.png"))
