#!/usr/bin/env python3
"""Assets for video 42: Uncle Sam began as a real man who packed meat in New York (Samuel Wilson of Troy shipped army beef in the War of
1812 in barrels stamped U.S.; locals called him Uncle Sam; workers joked the letters stood for his name; the joke spread from camp to camp
and into newspapers; in 1961 Congress named Wilson the man behind the symbol). World (new palette): cream-barn-red poster wall at sunrise
(hook + loop), amber lamp meat warehouse, rose-peach Hudson riverside, teal morning dock, sage dusk army camp, ink-blue print shop,
mint-gold Congress chamber. Accent cobalt #2a7bff. Cast (new): Samuel Wilson (curly grey-brown hair, chin beard, striped butcher apron,
red neckerchief), dock workers Ned (red knit cap, coverall) and Moe (flat cap, vest, mustache), 1812 soldier Bo (shako, blue coatee).
The poster Uncle Sam (star top hat, white goatee, star lapels) is drawn on the hero poster prop.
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
COB, CRM, BARN, NAVY, AMB, ROSE, TEAL, SAGE, INK, MINT, GOLD, OAK, HAM = (42, 123, 255, 255), (255, 244, 226, 255), (196, 52, 52, 255), (36, 52, 120, 255), (255, 176, 70, 255), (250, 160, 150, 255), (40, 140, 150, 255), (140, 170, 120, 255), (30, 40, 70, 255), (150, 220, 190, 255), (240, 190, 70, 255), (170, 110, 60, 255), (240, 130, 130, 255)
LA.NEW.update({
    'wilson': dict(sk=0, style='curly', hair=(130, 110, 95, 255), suit=(240, 240, 236, 255), shade=(214, 214, 210, 255), body='butcher', acc=(210, 40, 50, 255), beard=(130, 110, 95, 255)),
    'ned': dict(sk=1, style='flat', hair=(60, 40, 30, 255), suit=(70, 110, 160, 255), shade=(56, 92, 138, 255), body='coverall', acc=AMB, xhat='watchcap', hatc=(214, 60, 60, 255)),
    'moe': dict(sk=2, style='flat', hair=(40, 30, 30, 255), suit=(150, 110, 70, 255), shade=(128, 92, 58, 255), body='vest3', acc=GOLD, add=('stache',), stachec=(50, 36, 30, 255)),
    'bo': dict(sk=0, style='flat', hair=(200, 150, 80, 255), suit=(50, 80, 170, 255), shade=(40, 64, 140, 255), body='coatee', acc=GOLD, xhat='shako'),
})


def samfig(d, cx, cy, s, face='point'):                     # the poster Uncle Sam: star top hat, white goatee, navy tailcoat (point / meat / serious / wink)
    d.rrect(cx - 170 * s, cy + 160 * s, cx + 170 * s, cy + 620 * s, 120 * s, fill=NAVY, outline=LINE, width=int(14 * s) + 2)
    d.poly([(cx - 60 * s, cy + 170 * s), (cx + 60 * s, cy + 170 * s), (cx + 40 * s, cy + 600 * s), (cx - 40 * s, cy + 600 * s)], fill=WT); [d.rect(cx - 50 * s, cy + y * s, cx + 50 * s, cy + (y + 30) * s, BARN) for y in (290, 370, 450, 530)]
    for sg in (-1, 1): star(d, cx + sg * 110 * s, cy + 260 * s, 30 * s, WT)
    d.poly([(cx - 50 * s, cy + 180 * s), (cx, cy + 210 * s), (cx - 50 * s, cy + 240 * s)], fill=BARN); d.poly([(cx + 50 * s, cy + 180 * s), (cx, cy + 210 * s), (cx + 50 * s, cy + 240 * s)], fill=BARN)
    if face == 'point': d.stroke([(cx + 140 * s, cy + 300 * s), (cx + 60 * s, cy + 420 * s)], NAVY, int(70 * s)); d.dot(cx + 50 * s, cy + 430 * s, 50 * s, (255, 226, 200, 255)); d.ellipse(cx + 50 * s, cy + 430 * s, 50 * s, 50 * s, outline=LINE, width=int(10 * s))
    if face == 'meat':
        d.ellipse(cx + 230 * s, cy + 330 * s, 130 * s, 100 * s, fill=HAM, outline=LINE, width=int(12 * s) + 2); d.ellipse(cx + 230 * s, cy + 330 * s, 70 * s, 50 * s, fill=(255, 190, 190, 255)); d.stroke([(cx + 340 * s, cy + 330 * s), (cx + 420 * s, cy + 330 * s)], WT, int(30 * s)); d.dot(cx + 430 * s, cy + 330 * s, 26 * s, WT)
        d.rrect(cx - 130 * s, cy + 320 * s, cx + 130 * s, cy + 620 * s, 40 * s, fill=WT, outline=LINE, width=int(8 * s) + 2); [d.rect(cx + x * s, cy + 320 * s, cx + (x + 20) * s, cy + 620 * s, (70, 110, 190, 255)) for x in (-100, -40, 20, 80)]
    d.dot(cx, cy, 160 * s, (250, 244, 232, 255)); d.ellipse(cx, cy, 160 * s, 160 * s, outline=LINE, width=int(14 * s) + 2); d.chord(cx, cy + 150 * s, 60 * s, 90 * s, 0, 180, fill=WT, outline=LINE, width=int(8 * s) + 2)
    for sg in (-1, 1):
        if face == 'wink' and sg == 1: d.arc(cx + 55 * s, cy - 10 * s, 20 * s, 12 * s, 200, 340, LINE, int(8 * s))
        else: d.dot(cx + sg * 55 * s, cy - 10 * s, 15 * s, LINE)
        d.stroke([(cx + sg * 25 * s, cy - (40 if face == 'serious' else 55) * s), (cx + sg * 90 * s, cy - (70 if face == 'serious' else 60) * s)], WT if face != 'serious' else LINE, int(16 * s))
    if face == 'meat': d.chord(cx, cy + 50 * s, 50 * s, 40 * s, 0, 180, fill=(150, 40, 50, 255), outline=LINE, width=int(6 * s) + 2)
    elif face == 'serious': d.stroke([(cx - 36 * s, cy + 70 * s), (cx + 36 * s, cy + 70 * s)], LINE, int(9 * s))
    else: d.arc(cx, cy + 50 * s, 40 * s, 24 * s, 20, 160, LINE, int(8 * s))
    d.rrect(cx - 105 * s, cy - 420 * s, cx + 105 * s, cy - 110 * s, 16 * s, fill=WT, outline=LINE, width=int(12 * s) + 2); [d.rect(cx + x * s, cy - 412 * s, cx + (x + 26) * s, cy - 180 * s, BARN) for x in (-80, -24, 32)]
    d.rect(cx - 100 * s, cy - 200 * s, cx + 100 * s, cy - 130 * s, NAVY); [star(d, cx + k * 60 * s, cy - 165 * s, 22 * s, WT) for k in (-1, 0, 1)]; d.ellipse(cx, cy - 115 * s, 190 * s, 32 * s, fill=NAVY, outline=LINE, width=int(10 * s) + 2)


def poster(face='default'):                                  # HOOK: the famous Uncle Sam poster (meat: holding a ham in a butcher apron; serious; wink)
    d = Draw(1400, 1700); d.rrect(60, 40, 1340, 1660, 20, fill=CRM, outline=LINE, width=18); d.rrect(110, 90, 1290, 1610, 10, outline=BARN, width=12)
    [star(d, x, 200, 34, BARN) for x in (220, 1180)]; d.text(700, 210, 'UNCLE SAM', 150, NAVY, font=SFONT, stroke=6, stroke_fill=LINE)
    samfig(d, 650, 850, 1.1, {'default': 'point', 'meat': 'meat', 'serious': 'serious', 'wink': 'wink'}[face])
    if face == 'meat': fburst(d, 1110, 1260, 120, COB, 12, 12)
    return d.out()


def barrel(face='default'):                                  # army beef barrel (us: U.S. stamped in red ink; name: U = UNCLE, S = SAM)
    d = Draw(1200, 1400); d.rrect(200, 260, 1000, 1300, 200, fill=OAK, outline=LINE, width=16); [d.stroke([(240 + k * 90, 300), (240 + k * 90, 1260)], dk(OAK, 0.85), 8) for k in range(9)]
    for y in (380, 1180): d.rect(200, y - 30, 1000, y + 30, (120, 120, 130, 255)); d.stroke([(200, y - 30), (1000, y - 30)], LINE, 8); d.stroke([(200, y + 30), (1000, y + 30)], LINE, 8)
    d.ellipse(600, 260, 400, 80, fill=dk(OAK, 0.8), outline=LINE, width=14); peyes(d, 600, 1000, 0.6, 'shocked' if face == 'us' else 'happy')
    if face in ('us', 'name'): d.text(600, 690, 'U.S.', 300, BARN, font=SFONT, stroke=8, stroke_fill=(120, 20, 20, 255)); r = np.random.RandomState(2); [d.dot(r.randint(260, 940), r.randint(500, 880), r.randint(8, 18), BARN) for _ in range(12)]
    if face == 'name':
        for x, w_, tx in ((380, 'UNCLE', 290), (820, 'SAM', 960)): d.stroke([(x, 560), (tx, 140)], COB, 18); bubble(d, tx, 110, w_, 96, COB)
    return d.out()


def nymap(face='default'):                                   # New York map on an easel: glowing pin on NEW YORK (troy: a route line up the river to TROY)
    d = Draw(1500, 1500); [d.stroke([(x, 1100), (x + dx, 1480)], (110, 70, 40, 255), 30) for x, dx in ((350, -100), (1150, 100), (750, 0))]
    d.rrect(120, 100, 1380, 1150, 30, fill=(250, 236, 200, 255), outline=LINE, width=16); d.poly([(300, 300), (900, 220), (1240, 330), (1180, 900), (700, 1040), (420, 960), (330, 620)], fill=(170, 210, 150, 255), outline=LINE, width=10)
    d.stroke(bez((820, 1040), (800, 800), (900, 600), (880, 330)), (90, 170, 230, 255), 26); d.text(560, 700, 'NEW YORK', 110, NAVY, font=SFONT, stroke=4, stroke_fill=WT)
    if face == 'troy': [d.dot(840 + 4 * k, 980 - k * 60, 12, COB) for k in range(10)]; d.dot(890, 380, 44, BARN); d.ellipse(890, 380, 44, 44, outline=LINE, width=10); bubble(d, 1060, 250, 'TROY', 100, BARN)
    else: d.dot(820, 1000, 44, BARN); d.ellipse(820, 1000, 44, 44, outline=LINE, width=10)
    return d.out()


def war(face='default'):                                     # the War of 1812: a toy drum, crossed flags and a big 1812 pennant
    d = Draw(1400, 1300); d.poly([(200, 120), (1200, 120), (1100, 330), (300, 330)], fill=NAVY, outline=LINE, width=14); d.text(700, 225, 'WAR OF 1812', 120, WT, font=SFONT, stroke=5, stroke_fill=LINE)
    for sg in (-1, 1): d.stroke([(700, 1100), (700 + sg * 420, 420)], LINE, 14); fx0, fx1 = sorted((700 + sg * 420, 700 + sg * 220)); d.rect(fx0, 420, fx1, 560, BARN if sg < 0 else COB); [d.rect(fx0, 440 + j * 40, fx1, 456 + j * 40, WT) for j in range(3)]
    d.rrect(430, 760, 970, 1180, 60, fill=BARN, outline=LINE, width=14); [d.stroke([(430 + j * 90, 790), (480 + j * 90, 1160)], WT, 10) for j in range(6)]; d.ellipse(700, 760, 270, 70, fill=CRM, outline=LINE, width=12)
    peyes(d, 700, 990, 0.55, 'shocked' if face == 'boom' else 'happy')
    if face == 'boom': fburst(d, 700, 660, 260, GOLD, 12, 14)
    return d.out()


def boat(face='default'):                                    # a river sloop loaded with army beef barrels (sail: wake + gulls)
    d = Draw(1800, 1300); d.poly([(200, 900), (1600, 900), (1420, 1160), (380, 1160)], fill=BARN, outline=LINE, width=16); d.rect(200, 880, 1600, 930, CRM)
    d.stroke([(900, 900), (900, 120)], LINE, 24); d.poly([(920, 160), (1500, 820), (920, 820)], fill=CRM, outline=LINE, width=14); d.poly([(880, 220), (420, 820), (880, 820)], fill=(250, 250, 255, 255), outline=LINE, width=14)
    for k in range(5): x = 380 + k * 240; d.rrect(x - 90, 700, x + 90, 900, 50, fill=OAK, outline=LINE, width=10); d.text(x, 800, 'U.S.', 60, BARN, font=SFONT)
    peyes(d, 1250, 1030, 0.45, 'happy')
    if face == 'sail': [d.arc(200 - k * 60, 1180, 120, 30, 180, 360, WT, 12) for k in range(3)]; [d.arc(x, y, 40, 20, 200, 340, LINE, 8) for x, y in ((300, 200), (420, 140), (1500, 120))]
    return d.out()


def locals_(face='default'):                                 # Troy locals (call: speech bubbles UNCLE SAM!; salute: hands at the brow)
    d = Draw(1900, 1000)
    for k in range(10):
        x, y = 170 + (k % 5) * 360 + (k // 5) * 150, 440 + (k // 5) * 300; col = (BARN, NAVY, SAGE, AMB, ROSE)[k % 5]
        mini(d, x, y, 1.15, col, ((90, 60, 40, 255), (230, 200, 120, 255), (40, 30, 30, 255), (200, 100, 60, 255))[k % 4], arm=0 if face == 'default' else 1.6, face='laugh' if face == 'call' else 'happy')
        if face == 'salute': d.stroke([(x + 70, y - 30), (x - 20, y - 40)], LINE, 10)
    if face == 'call': bubble(d, 520, 150, 'UNCLE SAM!', 90, COB, tail=1); bubble(d, 1400, 190, 'UNCLE SAM!', 90, BARN)
    return d.out()


def campmap(face='default'):                                 # the joke spreads from camp to camp: tent pins on a map (spread: dotted routes + HA HA bubbles)
    d = Draw(1700, 1300); d.rrect(60, 80, 1640, 1220, 30, fill=(236, 226, 190, 255), outline=LINE, width=16)
    tents = [(300, 900), (700, 520), (1100, 860), (1400, 400), (500, 250)]
    if face == 'spread':
        for (a, b), (c_, e_) in zip(tents[:-1], tents[1:]): [d.dot(a + (c_ - a) * t, b + (e_ - b) * t, 10, COB) for t in np.linspace(0.12, 0.88, 9)]
    for k, (x, y) in enumerate(tents):
        if face == 'default' and k: continue
        d.poly([(x - 110, y + 70), (x, y - 90), (x + 110, y + 70)], fill=(SAGE, CRM, AMB, SAGE, CRM)[k], outline=LINE, width=12); d.poly([(x - 26, y + 70), (x, y - 10), (x + 26, y + 70)], fill=LINE)
        if face == 'spread' and k: bubble(d, x + 60, y - 170, 'HA HA', 64, BARN)
    return d.out()


def press_(face='default'):                                  # the newspaper press (print: a fresh paper flies out, headline UNCLE SAM)
    d = Draw(1600, 1400); d.rrect(260, 700, 1340, 1300, 40, fill=(70, 80, 110, 255), outline=LINE, width=16); [d.dot(x, 820, 80, (120, 130, 160, 255)) for x in (520, 1080)]; [d.ellipse(x, 820, 80, 80, outline=LINE, width=12) for x in (520, 1080)]
    peyes(d, 800, 1080, 0.55, 'happy'); d.rrect(420, 600, 1180, 720, 20, fill=(230, 226, 214, 255), outline=LINE, width=12)
    y = 120 if face == 'print' else 420; d.poly([(380, y + 40), (1220, y), (1240, y + 480), (400, y + 520)], fill=CRM, outline=LINE, width=14)
    d.text(810, y + 120, 'UNCLE SAM', 120, NAVY, font=SFONT, stroke=4, stroke_fill=WT); [d.stroke([(460, y + 230 + j * 60), (1160, y + 214 + j * 60)], (150, 150, 160, 255), 14) for j in range(4)]
    if face == 'print': [d.stroke([(x, y + 560), (x - 30, y + 680)], LINE, 8) for x in (500, 800, 1100)]
    return d.out()


def decree(face='default'):                                  # 1961: Congress names Wilson (seal: a gold seal lands + the gavel)
    d = Draw(1400, 1500); d.rrect(260, 120, 1140, 1360, 30, fill=(248, 240, 220, 255), outline=LINE, width=16); d.text(700, 280, 'CONGRESS', 110, NAVY, font=SFONT)
    d.text(700, 520, 'SAMUEL', 120, BARN, font=SFONT, stroke=4, stroke_fill=LINE); d.text(700, 660, 'WILSON', 130, BARN, font=SFONT, stroke=4, stroke_fill=LINE); [d.stroke([(360, y), (1040, y)], (170, 150, 120, 255), 10) for y in (820, 890, 960)]
    if face == 'seal': d.dot(960, 1150, 140, GOLD); d.ellipse(960, 1150, 140, 140, outline=LINE, width=12); star(d, 960, 1150, 80, CRM); d.poly([(880, 1260), (840, 1440), (920, 1380)], fill=BARN); d.poly([(1040, 1260), (1080, 1440), (1000, 1380)], fill=BARN)
    d.rrect(150, 1200, 520, 1300, 40, fill=OAK, outline=LINE, width=12); d.stroke([(330, 1250), (330 if face == 'seal' else 420, 1460)], OAK, 30)
    return d.out()


def shadow(face='default'):                                  # the man behind the symbol: Wilson by a lamp, his wall shadow turns into Uncle Sam (sam)
    d = Draw(1700, 1500); d.rrect(60, 60, 1640, 1440, 30, fill=(250, 232, 190, 255), outline=LINE, width=14)
    if face == 'sam':
        d.rrect(1000, 300, 1360, 1300, 160, fill=(70, 60, 80, 200)); d.dot(1180, 360, 150, (70, 60, 80, 200)); d.rrect(1080, 20, 1280, 230, 12, fill=(70, 60, 80, 200)); d.ellipse(1180, 230, 190, 30, fill=(70, 60, 80, 200))
        star(d, 1180, 120, 50, (255, 230, 150, 200))
    else: d.rrect(1020, 520, 1340, 1300, 140, fill=(70, 60, 80, 200)); d.dot(1180, 520, 150, (70, 60, 80, 200))
    d.stroke([(260, 1300), (260, 700)], LINE, 16); d.poly([(160, 700), (360, 700), (310, 560), (210, 560)], fill=GOLD, outline=LINE, width=10); CE.glow(d.im, 780, 1830, 300, (255, 240, 180, 90), 40) if False else None
    mini(d, 640, 760, 2.6, WT, (130, 110, 95, 255)); d.chord(640, 820, 70, 60, 0, 180, fill=(130, 110, 95, 255)); [d.rect(640 + x, 950, 650 + x, 1250, (70, 110, 190, 255)) for x in (-90, -30, 30, 90)]
    return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def wall(path):                                              # poster wall at sunrise: cream-red brick, blank peeling posters, bunting, lamps
    im = M.sky((255, 150, 120), (255, 220, 180), 1.0); d = Draw(W2, H2); d.rect(0, 160, W2, 940, (205, 120, 100, 255))
    for y in range(170, 940, 46):
        for x in range(-((y // 46) % 2) * 60, W2, 120): d.rrect(x + 4, y + 4, x + 116, y + 42, 8, fill=((214, 132, 110, 255), (196, 112, 92, 255))[(x // 120 + y // 46) % 2])
    [d.rrect(x, 330, x + 300, 720, 10, fill=(240, 230, 210, 255), outline=(160, 120, 100, 255), width=8) for x in (180, 1920)]
    for k in range(3): d.stroke(bez((0, 140 + k * 26), (800, 230 + k * 26), (1600, 230 + k * 26), (2400, 140 + k * 26)), (BARN, WT, NAVY)[k], 22)
    for x in (700, 1700): d.rect(x - 12, 400, x + 12, 940, (50, 50, 60, 255)); d.dot(x, 390, 40, (255, 230, 150, 255))
    fl(d, (170, 110, 100, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 390, 140, (255, 220, 150, 110), 40) for x in (700, 1700)]; im.convert('RGB').save(path)


def warehouse(path):                                         # amber lamp meat warehouse: beams, barrel stacks, hanging hams
    im = M.sky((120, 70, 30), (220, 150, 80), 1.0); d = Draw(W2, H2); [d.rect(x, 0, x + 40, 940, (110, 70, 40, 255)) for x in (300, 1180, 2060)]; d.rect(0, 120, W2, 160, (110, 70, 40, 255))
    for x in range(380, 2100, 260): d.stroke([(x, 160), (x, 250)], LINE, 6); d.ellipse(x, 300, 50, 60, fill=HAM, outline=LINE, width=6)
    for x0 in (60, 1700):
        for r_ in range(3):
            for c_ in range(4 - r_): x = x0 + c_ * 150 + r_ * 75; y = 860 - r_ * 160; d.rrect(x, y - 140, x + 140, y + 70, 40, fill=OAK, outline=LINE, width=8)
    fl(d, (150, 100, 60, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 200, 160, (255, 200, 110, 120), 40) for x in (740, 1620)]; im.convert('RGB').save(path)


def river(path):                                             # rose-peach Hudson riverside at sunrise: brick town, river, hills
    im = M.sky((250, 150, 160), (255, 214, 170), 1.0); d = Draw(W2, H2); d.dot(1700, 560, 150, (255, 236, 190, 255)); d.chord(600, 760, 900, 260, 180, 360, fill=(170, 130, 160, 255))
    for x in range(0, 1100, 180): h = 200 + (x // 180 % 3) * 70; d.rect(x, 760 - h, x + 160, 760, ((200, 100, 80, 255), (220, 150, 110, 255), (180, 90, 90, 255))[x // 180 % 3]); [d.rect(x + 30, 800 - h, x + 60, 840 - h, (255, 220, 150, 255)) for _ in (0,)]
    d.rect(0, 760, W2, 940, (120, 170, 200, 255)); [d.stroke([(x, 820 + (x // 300 % 2) * 40), (x + 140, 820 + (x // 300 % 2) * 40)], (220, 240, 250, 255), 8) for x in range(0, W2, 300)]
    fl(d, (190, 150, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 560, 300, (255, 220, 170, 110), 60); im.convert('RGB').save(path)


def dock(path):                                              # teal morning dock: water, piers, crates, gulls, a far sloop
    im = M.sky((120, 200, 210), (220, 245, 240), 1.0); d = Draw(W2, H2); d.rect(0, 620, W2, 940, (40, 130, 150, 255)); [d.stroke([(x, 700 + (x // 260 % 3) * 50), (x + 120, 700 + (x // 260 % 3) * 50)], (180, 230, 235, 255), 8) for x in range(0, W2, 260)]
    for x in (200, 900, 1600, 2200): d.rect(x, 560, x + 30, 940, (110, 80, 60, 255))
    d.poly([(1300, 600), (1600, 600), (1560, 650), (1340, 650)], fill=(160, 70, 60, 255)); d.poly([(1450, 590), (1450, 420), (1560, 590)], fill=WT); [d.arc(x, y, 30, 14, 200, 340, LINE, 6) for x, y in ((400, 200), (500, 160), (1900, 240))]
    fl(d, (150, 120, 90, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def camp(path):                                              # sage dusk army camp: rows of tents, campfire glow, flags, low hills
    im = M.sky((90, 110, 130), (220, 190, 150), 1.0); d = Draw(W2, H2); d.chord(1200, 1100, 1800, 420, 180, 360, fill=(110, 140, 100, 255))
    for k, x in enumerate(range(100, 2400, 330)): y = 700 + (k % 2) * 60; d.poly([(x - 130, y + 120), (x, y - 60), (x + 130, y + 120)], fill=(200, 200, 170, 255)); d.poly([(x - 30, y + 120), (x, y + 40), (x + 30, y + 120)], fill=(70, 60, 50, 255))
    for x in (600, 1800): d.stroke([(x, 640), (x, 360)], LINE, 8); d.rect(x, 360, x + 120, 430, BARN)
    fl(d, (120, 140, 100, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 880, 180, (255, 170, 90, 120), 40) for x in (400, 1500)]; im.convert('RGB').save(path)


def shop(path):                                              # ink-blue print shop: paper stacks, type cases, hanging prints, warm lamps
    im = M.sky((40, 60, 110), (90, 120, 170), 1.0); d = Draw(W2, H2)
    for x in range(100, 2300, 200): d.stroke([(x, 100), (x + 160, 100)], LINE, 4); d.rect(x + 10, 100, x + 150, 300, (240, 232, 214, 255))
    for x0 in (80, 1800):
        for y in (460, 620, 780): d.rect(x0, y, x0 + 500, y + 130, (120, 80, 50, 255)); [d.rect(x0 + 10 + j * 49, y + 10, x0 + 52 + j * 49, y + 120, (90, 60, 40, 255)) for j in range(10)]
    fl(d, (80, 90, 120, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 260, 180, (255, 220, 150, 120), 40) for x in (700, 1200, 1700)]; im.convert('RGB').save(path)


def chamber(path):                                           # mint-gold Congress chamber: columns, a gold dome, flags
    im = M.sky((120, 190, 170), (230, 240, 220), 1.0); d = Draw(W2, H2); d.chord(1200, 420, 520, 300, 180, 360, fill=(240, 210, 120, 255)); d.rect(680, 420, 1720, 470, (230, 200, 110, 255))
    for x in range(100, 2400, 260): d.rect(x, 300, x + 90, 900, (240, 244, 236, 255)); d.rect(x - 16, 290, x + 106, 320, (220, 226, 218, 255))
    for x in (900, 1500): d.stroke([(x, 900), (x, 560)], LINE, 8); d.rect(x, 560, x + 120, 640, COB); [d.rect(x, 572 + j * 22, x + 120, 582 + j * 22, WT) for j in range(3)]
    fl(d, (160, 200, 180, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('wilson', 'ned', 'moe', 'bo'), faces=('happy', 'shocked'))
    pr = lambda lines, k: press(lines, k, BARN, (255, 255, 255, 255), (30, 70, 200, 255), (24, 28, 52, 255), COB)
    L1, L2, L3 = ['UNCLE SAM', 'WAS REAL?!'], ['A MEAT', 'PACKER?!'], ['U.S. = ???', 'WAIT FOR IT']
    stop = {'p0': pr(L1, 0), 'p1': pr(L1, 1), 'default': pr(L1, 2), 'q0': pr(L2, 0), 'q1': pr(L2, 1), 'esc': pr(L2, 2), 'r0': pr(L3, 0), 'r1': pr(L3, 1), 'wait': pr(L3, 2)}
    multi = dict(stop=stop, poster={k: poster(k) for k in ('default', 'meat', 'serious', 'wink')}, barrel={k: barrel(k) for k in ('default', 'us', 'name')}, nymap={'default': nymap(), 'troy': nymap('troy')},
                 war={'default': war(), 'boom': war('boom')}, boat={'default': boat(), 'sail': boat('sail')}, locals={k: locals_(k) for k in ('default', 'call', 'salute')}, campmap={'default': campmap(), 'spread': campmap('spread')},
                 press={'default': press_(), 'print': press_('print')}, decree={'default': decree(), 'seal': decree('seal')}, shadow={'default': shadow(), 'sam': shadow('sam')})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(name=P_('SAMUEL', 'WILSON', BARN, 900, 120, 130, YEL), army=stamp('ARMY BEEF!', 760, BARN, 120, -3), stood=M.bigneon('U.S. =', 'UNCLE SAM!', 760, YEL, COB),
                 spread=stamp('CAMP TO CAMP!', 880, (70, 110, 60, 255), 110, 3), y1961=stamp('CONGRESS NAMED WILSON', 980, NAVY, 84, -3), symbol=M.bigneon('THE MAN BEHIND', 'THE SYMBOL!', 860, YEL, COB),
                 joke=stamp('A MEAT JOKE!', 820, BARN, 120, -4))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('wallfl.jpg'), (180, 120, 110), (166, 108, 98)); B.tex_wood(T('whfl.jpg')); M.sandtex(T('riverfl.jpg'), (200, 160, 150), (188, 148, 138)); B.tex_wood(T('dockfl.jpg'))
    M.sandtex(T('campfl.jpg'), (130, 150, 110), (118, 138, 98)); CE.tiles(T('shopfl.jpg'), (90, 100, 130), (80, 90, 120)); CE.tiles(T('chamfl.jpg'), (190, 220, 205), (176, 206, 190))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 180, 170), (186, 166, 156))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(wall=wall, warehouse=warehouse, river=river, dock=dock, camp=camp, shop=shop, chamber=chamber)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
