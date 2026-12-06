#!/usr/bin/env python3
"""Assets for video 43: the Popsicle was invented by an eleven-year-old boy, completely by accident (1905, Frank Epperson mixed soda
powder and water in a cup in California, left it outside overnight with the stirring stick inside; by morning it had frozen solid; he
pulled it out by the stick and ate it; he named it the Epsicle; years later his own kids asked for Pop's sicle; that name won).
World (new palette): aqua-violet ice-crystal stage (hook + loop), buttercup-mint 1905 kitchen, peach-coral California grove, indigo moonlit
porch, pink-peach frosty sunrise porch, teal-coral 1920s parlor, mint-pink candy shop. Accent electric lime #9bff2a. Cast (new): kid Frank
(cowlick, red-white school cap, striped shirt + suspenders + yellow bow), grown-up Pop Frank (derby, mustache, tan vest, blue bow tie),
his kids Lulu (ginger pigtails, pink pyjamas) and Tad (spiky black hair, blue overalls). Hero = a glossy cherry ice pop with a face.
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
from assets_base import bez
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from b41_assets import *
from pd_assets import eyes as peyes

ROOT = B.ROOT
CHR, LIME, ICE, VIO, BUT, MINTP, PEACH, CORAL, INDI, PINKP, TEALP, WOOD, GLASS = (232, 36, 78, 255), (155, 255, 42, 255), (170, 230, 250, 255), (90, 60, 170, 255), (255, 220, 110, 255), (160, 225, 200, 255), (255, 190, 150, 255), (255, 120, 110, 255), (40, 40, 110, 255), (255, 180, 200, 255), (40, 150, 150, 255), (230, 196, 140, 255), (200, 236, 255, 170)
LA.NEW.update({
    'frank': dict(sk=0, style='flat', hair=(120, 80, 50, 255), suit=(90, 140, 220, 255), shade=(72, 116, 190, 255), body='knickers', acc=(200, 50, 60, 255), bow=(250, 200, 60, 255), add=('cowlick',), xhat='kidcap', hatc=(214, 50, 60, 255), hat2=WT),
    'pop': dict(sk=0, style='part', hair=(120, 80, 50, 255), suit=(210, 170, 110, 255), shade=(186, 148, 92, 255), body='popvest', acc=(60, 130, 210, 255), add=('stache',), stachec=(100, 66, 40, 255), xhat='derby', hatc=(90, 70, 60, 255)),
    'lulu': dict(sk=1, style='flat', hair=(220, 110, 50, 255), suit=(255, 180, 200, 255), shade=(230, 156, 178, 255), body='pjs', acc=WT, add=('pigtails',), ribbon=LIME),
    'tad': dict(sk=2, style='spiky', hair=(40, 30, 30, 255), suit=(90, 150, 220, 255), shade=(72, 126, 194, 255), body='overalls', acc=(250, 200, 60, 255)),
})


def icepop(d, cx, cy, s, col=CHR, face='happy', bite=False, tilt=0):   # glossy ice pop on a stick (cy = centre of the ice bar)
    w, h = 210 * s, 420 * s; d.rrect(cx - 28 * s, cy + h / 2 - 20 * s, cx + 28 * s, cy + h / 2 + 230 * s, 22 * s, fill=WOOD, outline=LINE, width=int(10 * s) + 2)
    d.rrect(cx - w, cy - h, cx + w, cy + h / 2 + 30 * s, 150 * s, fill=col, outline=LINE, width=int(14 * s) + 2); d.rrect(cx - w + 40 * s, cy - h + 60 * s, cx - w + 80 * s, cy + 40 * s, 20 * s, fill=(255, 255, 255, 130))
    [d.dot(cx + a * s, cy + h / 2 + 40 * s + b * s, 22 * s, col) for a, b in ((-120, 10), (60, 30))]
    if bite: d.dot(cx + w - 20 * s, cy - h + 70 * s, 70 * s, (0, 0, 0, 0)) if False else [d.dot(cx + w - 10 * s - k * 50 * s, cy - h + 40 * s, 44 * s, (255, 255, 255, 0)) for k in range(0)]
    peyes(d, cx, cy - 40 * s, 0.9 * s, face)
    if bite: [d.dot(cx + w * 0.6 + k * 40 * s, cy - h + 30 * s + k * 26 * s, 46 * s, (255, 255, 255, 255)) for k in range(3)]


def cup(d, cx, cy, s, frozen=False):                         # a tumbler cup (cy = rim)
    d.poly([(cx - 200 * s, cy), (cx + 200 * s, cy), (cx + 160 * s, cy + 420 * s), (cx - 160 * s, cy + 420 * s)], fill=(210, 240, 255, 200), outline=LINE, width=int(12 * s) + 2)
    d.poly([(cx - 186 * s, cy + 90 * s), (cx + 186 * s, cy + 90 * s), (cx + 162 * s, cy + 410 * s), (cx - 162 * s, cy + 410 * s)], fill=(250, 120, 160, 220) if not frozen else (240, 60, 110, 240))
    d.ellipse(cx, cy, 200 * s, 36 * s, outline=LINE, width=int(10 * s) + 2); d.rect(cx - 150 * s, cy + 40 * s, cx - 120 * s, cy + 380 * s, (255, 255, 255, 120))
    if frozen: [star(d, cx + a * s, cy + b * s, 26 * s, (255, 255, 255, 255)) for a, b in ((-180, -20), (190, 60), (-120, 300), (140, 360))]; d.ellipse(cx, cy + 6 * s, 210 * s, 40 * s, outline=(240, 250, 255, 255), width=int(16 * s))


def pop(face='default'):                                     # HOOK: a giant cherry ice pop frozen in its cup (oops: wobbling, drips flying, shocked)
    d = Draw(1300, 1700); [star(d, x, y, r, (255, 255, 255, 230)) for x, y, r in ((160, 260, 40), (1150, 420, 50), (1080, 120, 30), (220, 900, 30))]
    cup(d, 650, 1150, 1.35, frozen=True); icepop(d, 650, 690, 1.35, face='shocked' if face == 'oops' else 'happy')
    if face == 'oops': [d.arc(650, 500, 520 + k * 50, 160, 200, 340, (255, 255, 255, 200), 14) for k in range(2)]; [d.ellipse(x, y, 26, 40, fill=CHR, outline=LINE, width=6) for x, y in ((220, 560), (1080, 640), (300, 300))]
    return d.out()


def sampler(face='default'):                                 # 1905 embroidered sampler in a wooden hoop (cross-stitch numbers, flowers)
    d = Draw(1300, 1300); d.dot(650, 650, 560, (150, 100, 60, 255)); d.ellipse(650, 650, 560, 560, outline=LINE, width=18); d.dot(650, 650, 500, (250, 244, 226, 255)); d.ellipse(650, 650, 500, 500, outline=LINE, width=10)
    d.rrect(600, 60, 700, 140, 20, fill=(150, 100, 60, 255), outline=LINE, width=10); d.text(650, 640, '1905', 330, CHR, font=SFONT, stroke=8, stroke_fill=LINE)
    for k in range(10): a = math.radians(k * 36); x, y = 650 + 420 * math.cos(a), 650 + 420 * math.sin(a); d.dot(x, y, 26, (LIME, PINKP, BUT, MINTP)[k % 4]); d.ellipse(x, y, 26, 26, outline=LINE, width=5)
    [d.stroke([(x, 900), (x + 30, 930)], (120, 180, 120, 255), 8) for x in range(380, 940, 60)]
    return d.out()


def mix(face='default'):                                     # soda powder + water in a cup with a stirring stick (stir: swirl, fizz, powder puff)
    d = Draw(1300, 1300); cup(d, 650, 620, 1.2); d.rrect(620, 200, 680, 900, 26, fill=WOOD, outline=LINE, width=10); d.rotate if False else None
    d.rrect(980, 700, 1240, 1080, 40, fill=PINKP, outline=LINE, width=12); d.ellipse(1110, 700, 130, 36, fill=WT, outline=LINE, width=10); d.text(1110, 900, 'SODA', 64, CHR, font=SFONT)
    d.poly([(60, 760), (300, 760), (280, 1080), (80, 1080)], fill=(200, 236, 255, 200), outline=LINE, width=12); d.rect(80, 860, 280, 1070, (120, 200, 250, 200)); peyes(d, 650, 1000, 0.5, 'happy')
    if face == 'stir': [d.arc(650, 820, 120 + k * 40, 40 + k * 10, 0, 300, WT, 10) for k in range(3)]; [d.dot(x, y, 14, WT) for x, y in ((500, 560), (800, 520), (700, 460), (560, 430))]; [d.dot(900 + k * 30, 640 - k * 50, 20, PINKP) for k in range(4)]
    return d.out()


def calmap(face='default'):                                  # California cut-out map: sun, orange trees, a glowing pin
    d = Draw(1200, 1600); d.poly([(260, 100), (640, 100), (640, 620), (1080, 1120), (1040, 1420), (820, 1460), (560, 1180), (300, 760), (200, 400)], fill=(255, 200, 90, 255), outline=LINE, width=16)
    d.text(590, 380, 'CALIFORNIA', 104, (190, 60, 50, 255), font=SFONT, stroke=4, stroke_fill=WT)
    for x, y in ((380, 900), (640, 1000), (820, 1220)): d.dot(x, y, 50, (90, 170, 90, 255)); d.ellipse(x, y, 50, 50, outline=LINE, width=6); [d.dot(x + a, y + b, 12, (255, 140, 40, 255)) for a, b in ((-20, -10), (16, 10), (-6, 22))]
    d.dot(470, 700, 50, CHR); d.ellipse(470, 700, 50, 50, outline=LINE, width=10); d.dot(470, 700, 18, WT); fburst(d, 470, 700, 130, LIME, 10, 8)
    return d.out()


def tumbler(face='night'):                                   # the cup left outside (night: liquid + stick, moon reflection; frozen: frost, ice sparkles)
    d = Draw(1000, 1100); fr = face == 'frozen'; cup(d, 500, 440, 1.1, frozen=fr); d.rrect(470, 140, 530, 840, 26, fill=WOOD, outline=LINE, width=10)
    peyes(d, 500, 740, 0.45, 'shocked' if fr else 'happy')
    if fr: [d.poly([(x, 430), (x + 22, 520), (x + 44, 430)], fill=(230, 248, 255, 255), outline=LINE, width=5) for x in (300, 380, 560, 640)]
    else: d.text(820, 200, 'z', 90, (220, 220, 255, 255), font=SFONT); d.text(900, 100, 'z', 70, (220, 220, 255, 255), font=SFONT)
    return d.out()


def bed(face='default'):                                     # kid Frank asleep by the window, the cup outside on the sill
    d = Draw(1600, 1100); d.rrect(200, 600, 1400, 1000, 50, fill=(120, 80, 140, 255), outline=LINE, width=14); d.rrect(260, 520, 1360, 720, 60, fill=(120, 170, 240, 255), outline=LINE, width=12)
    [d.rect(x, 540, x + 40, 700, (100, 150, 220, 255)) for x in range(340, 1300, 120)]; d.ellipse(420, 520, 160, 70, fill=WT, outline=LINE, width=10)
    d.dot(420, 430, 110, (250, 236, 220, 255)); d.ellipse(420, 430, 110, 110, outline=LINE, width=10); d.chord(420, 400, 112, 80, 180, 360, fill=(120, 80, 50, 255), outline=LINE, width=8)
    for sg in (-1, 1): d.arc(420 + sg * 40, 440, 18, 10, 20, 160, LINE, 7)
    [d.text(x, y, 'z', sz, WT, font=SFONT, stroke=4, stroke_fill=LINE) for x, y, sz in ((600, 300, 90), (700, 200, 110), (820, 90, 130))]
    d.rrect(1000, 80, 1500, 480, 20, fill=(40, 40, 110, 255), outline=(150, 100, 60, 255), width=20); d.dot(1380, 180, 60, (250, 245, 220, 255)); cup(d, 1180, 330, 0.3)
    return d.out()


def pull(face='pop'):                                        # out by the stick: the frozen treat pops out of the cup (bite: a happy bite)
    d = Draw(1300, 1700); cup(d, 650, 1180, 1.0, frozen=True)
    if face == 'pop': fburst(d, 650, 1150, 380, LIME, 14, 14); icepop(d, 650, 560, 1.15, face='shocked'); [d.arc(650, 560, 300 + k * 40, 380, 200, 340, WT, 12) for k in range(2)]
    else: icepop(d, 650, 560, 1.15, face='happy', bite=True); [star(d, x, y, 40, LIME, LINE, 5) for x, y in ((200, 300), (1100, 260), (1100, 700))]
    return d.out()


def epsicle(face='default'):                                 # the Epsicle: the treat with a name ribbon, a little crown, sparkles
    d = Draw(1300, 1600); icepop(d, 650, 600, 1.1, col=(255, 150, 60, 255), face='happy')
    d.poly([(520, 140), (560, 40), (610, 120), (650, 20), (690, 120), (740, 40), (780, 140)], fill=BUT, outline=LINE, width=10)
    d.poly([(80, 1060), (1220, 1060), (1160, 1180), (1220, 1300), (80, 1300), (140, 1180)], fill=CHR, outline=LINE, width=14); d.text(650, 1180, 'EPSICLE', 150, WT, font=SFONT, stroke=6, stroke_fill=LINE)
    return d.out()


def boxes(face='default'):                                   # boxes on a freezer shelf, the name on every box (win: a gold winner ribbon)
    d = Draw(1800, 1300); d.rrect(60, 900, 1740, 1000, 20, fill=(200, 230, 240, 255), outline=LINE, width=12)
    for k in range(4):
        x = 270 + k * 420; y = 520 - (k % 2) * 40; d.rrect(x - 170, y, x + 170, 900, 30, fill=(LIME, (90, 200, 255, 255), PINKP, BUT)[k], outline=LINE, width=12)
        d.text(x, y + 110, 'POPSICLE', 66, CHR, font=SFONT, stroke=4, stroke_fill=WT); icepop(d, x, y + 290, 0.32, col=(CHR, (255, 150, 60, 255), (140, 80, 200, 255), CHR)[k])
    if face == 'win': d.dot(1500, 200, 150, BUT); d.ellipse(1500, 200, 150, 150, outline=LINE, width=12); star(d, 1500, 200, 90, WT); [d.poly([(1500 + sg * 60, 320), (1500 + sg * 110, 500), (1500 + sg * 20, 440)], fill=CHR, outline=LINE, width=8) for sg in (-1, 1)]
    return d.out()


def mess(face='default'):                                    # a kid's mess left outside: tipped cup, drip puddle, toy wagon, ball, a stick
    d = Draw(1700, 1100); d.ellipse(700, 900, 520, 120, fill=(250, 120, 160, 220)); d.poly([(500, 760), (800, 680), (900, 900), (600, 980)], fill=(210, 240, 255, 220), outline=LINE, width=12)
    d.rrect(1080, 620, 1500, 860, 30, fill=CHR, outline=LINE, width=12); [d.dot(x, 900, 60, (60, 60, 70, 255)) for x in (1160, 1420)]; d.dot(320, 820, 110, (90, 200, 255, 255)); d.ellipse(320, 820, 110, 110, outline=LINE, width=10)
    d.rrect(820, 760, 1060, 800, 18, fill=WOOD, outline=LINE, width=8); peyes(d, 700, 880, 0.4, 'shocked'); [d.ellipse(x, y, 20, 30, fill=(250, 120, 160, 255), outline=LINE, width=5) for x, y in ((500, 650), (900, 600), (640, 560))]
    return d.out()


def askcard():
    d = Draw(1000, 380); bubble(d, 500, 160, "POP'S SICLE!", 110, CHR); return d.out()


def popswing(d, w, h):                                       # stopper extra: a little ice pop swinging in to knock the letters
    icepop(d, w - 120, h * 0.4, 0.32, face='happy')


# ------------------------------------------------------------------ set pictures (no text on them)
def icecave(path):                                           # aqua-violet ice-crystal stage: glowing crystals, snow sparkles
    im = M.sky((70, 50, 160), (120, 220, 240), 1.0); d = Draw(W2, H2); r = np.random.RandomState(4); [star(d, r.randint(0, W2), r.randint(0, 700), r.randint(6, 16), (255, 255, 255, 200)) for _ in range(70)]
    for x, h, c in ((100, 500, (150, 230, 255, 255)), (420, 320, (190, 170, 255, 255)), (1800, 460, (150, 230, 255, 255)), (2150, 300, (200, 180, 255, 255)), (700, 200, (170, 240, 250, 255)), (1500, 240, (190, 170, 255, 255))):
        d.poly([(x - 90, 940), (x, 940 - h), (x + 90, 940)], fill=c, outline=(255, 255, 255, 200), width=8); d.poly([(x - 20, 920), (x, 960 - h), (x + 20, 920)], fill=(255, 255, 255, 120))
    fl(d, (150, 200, 240, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 700, 180, (200, 250, 255, 110), 50) for x in (100, 1800)]; im.convert('RGB').save(path)


def kitchen(path):                                           # buttercup-mint 1905 kitchen: tiles, shelf of jars, iron stove, window
    im = M.sky((255, 226, 130), (255, 244, 200), 1.0); d = Draw(W2, H2); [d.rect(x, 600, x + 60, 660, ((160, 225, 200, 255), (250, 250, 240, 255))[(x // 60) % 2]) for x in range(0, W2, 60)]
    d.rect(200, 300, 900, 320, (150, 100, 60, 255)); [d.rrect(220 + j * 110, 200, 300 + j * 110, 300, 16, fill=((255, 180, 200, 255), (160, 225, 200, 255), (255, 210, 120, 255))[j % 3], outline=LINE, width=6) for j in range(6)]
    d.rrect(1600, 160, 2000, 520, 20, fill=(150, 220, 255, 255), outline=(150, 100, 60, 255), width=20); d.rrect(1100, 600, 1450, 940, 24, fill=(200, 70, 80, 255), outline=LINE, width=10); d.rect(1250, 200, 1300, 600, (150, 150, 165, 255)); [d.dot(x, 680, 26, (255, 210, 120, 255)) for x in (1180, 1370)]
    fl(d, (220, 190, 120, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def grove(path):                                             # peach-coral California grove at golden hour: orange trees, hills, a palm
    im = M.sky((255, 140, 120), (255, 220, 160), 1.0); d = Draw(W2, H2); d.dot(1700, 620, 160, (255, 236, 180, 255)); d.chord(1000, 900, 1400, 360, 180, 360, fill=(200, 130, 120, 255))
    for x in range(100, 2400, 300): d.rect(x - 14, 760, x + 14, 940, (110, 70, 40, 255)); d.dot(x, 720, 100, (90, 160, 80, 255)); [d.dot(x + a, 720 + b, 16, (255, 150, 40, 255)) for a, b in ((-40, -20), (30, 10), (0, 40), (50, -40))]
    d.stroke(bez((2250, 940), (2230, 700), (2260, 500), (2240, 380)), (120, 80, 50, 255), 26); [d.stroke([(2240, 380), (2240 + 180 * math.cos(a), 380 + 90 * math.sin(a))], (70, 140, 80, 255), 22) for a in np.linspace(3.4, 6.0, 5)]
    fl(d, (220, 160, 110, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 620, 320, (255, 220, 170, 110), 60); im.convert('RGB').save(path)


def porchnight(path):                                        # indigo moonlit porch: big moon, stars, wooden rail posts, a fence
    im = M.sky((30, 30, 100), (80, 90, 170), 1.0); d = Draw(W2, H2); d.dot(1800, 260, 150, (250, 245, 220, 255)); [d.dot(x, y, 5, (255, 255, 255, 200)) for x, y in ((200, 100), (500, 220), (900, 80), (1300, 180), (2200, 120), (700, 400))]
    [d.rect(x, 700, x + 30, 940, (200, 190, 230, 255)) for x in range(0, W2, 90)]; d.rect(0, 690, W2, 720, (210, 200, 240, 255)); d.rect(0, 0, 120, 940, (120, 90, 120, 255)); d.rect(2280, 0, W2, 940, (120, 90, 120, 255))
    fl(d, (90, 80, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 1800, 260, 300, (255, 250, 220, 100), 60); im.convert('RGB').save(path)


def porchdawn(path):                                         # pink-peach frosty sunrise porch: low sun, frosty rail, glittering lawn
    im = M.sky((255, 150, 180), (255, 220, 180), 1.0); d = Draw(W2, H2); d.dot(600, 700, 170, (255, 240, 190, 255))
    [d.rect(x, 700, x + 30, 940, (250, 250, 255, 255)) for x in range(0, W2, 90)]; d.rect(0, 690, W2, 720, (255, 255, 255, 255)); r = np.random.RandomState(7); [star(d, r.randint(0, W2), r.randint(740, 930), 10, (255, 255, 255, 230)) for _ in range(40)]
    fl(d, (230, 190, 200, 255)); im.alpha_composite(d.out()); CE.glow(im, 600, 700, 360, (255, 230, 180, 120), 60); im.convert('RGB').save(path)


def parlor(path):                                            # teal-coral 1920s parlor: striped wallpaper, a coral sofa, lamp, radio
    im = M.sky((40, 140, 140), (120, 200, 190), 1.0); d = Draw(W2, H2); [d.rect(x, 0, x + 40, 940, (60, 160, 160, 255)) for x in range(0, W2, 120)]
    d.rrect(200, 620, 1000, 900, 60, fill=CORAL, outline=LINE, width=12); d.rrect(160, 560, 1040, 700, 60, fill=(240, 100, 90, 255), outline=LINE, width=12); d.rect(1700, 500, 1740, 940, (60, 50, 50, 255)); d.chord(1720, 520, 160, 120, 180, 360, fill=BUT, outline=LINE, width=8)
    d.rrect(1300, 640, 1560, 900, 30, fill=(150, 100, 60, 255), outline=LINE, width=10); d.dot(1430, 740, 60, (230, 200, 150, 255))
    fl(d, (150, 90, 80, 255)); im.alpha_composite(d.out()); CE.glow(im, 1720, 560, 220, (255, 230, 150, 120), 40); im.convert('RGB').save(path)


def candy(path):                                             # mint-pink candy shop: striped awning, jars, freezer chest
    im = M.sky((70, 190, 170), (255, 150, 190), 1.0); d = Draw(W2, H2); [d.rect(x, 0, x + 120, 220, (PINKP, WT)[(x // 120) % 2]) for x in range(0, W2, 120)]; [d.chord(x + 60, 220, 60, 40, 0, 180, fill=(PINKP, WT)[(x // 120) % 2]) for x in range(0, W2, 120)]
    for x0 in (120, 1700): [d.rrect(x0 + j * 150, 420, x0 + j * 150 + 120, 600, 30, fill=((255, 200, 220, 220), (200, 240, 255, 220), (255, 240, 160, 220))[j % 3], outline=LINE, width=6) for j in range(4)]
    d.rrect(800, 640, 1600, 940, 30, fill=(90, 200, 220, 255), outline=LINE, width=10); d.rect(820, 700, 1580, 730, (255, 120, 170, 255))
    fl(d, (200, 170, 190, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('frank', 'pop', 'lulu', 'tad'), faces=('happy', 'shocked'))
    kn = lambda lines, a, ex=None: knock(lines, a, (255, 255, 255, 255), (220, 30, 70, 255), (40, 26, 90, 255), LIME, extra=ex)
    L1, L2, L3 = ['INVENTED', 'BY A KID?!'], ['BY TOTAL', 'ACCIDENT!'], ['WHY THE NAME?!', 'WAIT FOR IT']
    stop = {'default': kn(L1, 0), 'k1': kn(L1, 30, popswing), 'k2': kn(L1, 75), 'esc': kn(L2, 0), 'e1': kn(L2, 30, popswing), 'e2': kn(L2, 75), 'wait': kn(L3, 0)}
    multi = dict(stop=stop, pop={'default': pop(), 'oops': pop('oops')}, sampler={'default': sampler()}, mix={'default': mix(), 'stir': mix('stir')}, calmap={'default': calmap()},
                 tumbler={'default': tumbler('night'), 'frozen': tumbler('frozen')}, bed={'default': bed()}, pull={'default': pull('pop'), 'bite': pull('bite')}, epsicle={'default': epsicle()},
                 boxes={'default': boxes(), 'win': boxes('win')}, mess={'default': mess()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(name=P_('FRANK', 'EPPERSON', (40, 120, 200, 255), 900, 120, 130, YEL), solid=stamp('FROZEN SOLID!', 860, (60, 140, 220, 255), 120, -3), himself=stamp('AFTER HIMSELF!', 860, CHR, 110, 3),
                 ask=askcard(), won=M.bigneon('THAT NAME', 'WON!', 640, YEL, LIME), mess_=stamp('A MESS OUTSIDE?', 900, VIO, 100, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('icefl.jpg'), (160, 210, 245), (146, 196, 232)); CE.tiles(T('kitfl.jpg'), (240, 220, 160), (160, 225, 200)); M.sandtex(T('grovefl.jpg'), (220, 170, 120), (206, 156, 108)); B.tex_wood(T('porchfl.jpg'))
    M.sandtex(T('dawnfl.jpg'), (235, 200, 210), (222, 188, 198)); CE.tiles(T('parfl.jpg'), (170, 100, 90), (150, 86, 78)); CE.tiles(T('candyfl.jpg'), (250, 200, 220), (240, 240, 245))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 220, 240), (186, 206, 226))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(icecave=icecave, kitchen=kitchen, grove=grove, porchnight=porchnight, porchdawn=porchdawn, parlor=parlor, candy=candy)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
