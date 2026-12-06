#!/usr/bin/env python3
"""Assets for video 45: the Golden Gate Bridge was never meant to be orange (the orange is a primer on the steel; architect Irving Morrow
refused to cover it; the Navy wanted black-yellow bumblebee stripes, the Army Air Corps red-white candy-cane stripes; the name has
nothing to do with gold: John Fremont named it in 1846, two years before the Gold Rush). World (new palette): dawn-fog peach-lavender bay,
steel-blue shipyard, cyan blueprint office, navy harbor, army-airfield sky blue, parchment 1846 shore, gold-rush sunset hills.
Accent mint-teal #19e6c1. Cast (new): Irving Morrow (specs, homburg, teal suit), the Navy admiral (white cap), the Army pilot (leather cap),
John Fremont (coonskin cap, moustache). Hero = a toy bridge whose two towers are big cartoon eyes and whose cable is a smile.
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
ORG, PRIM, TEAL, NAVY, STL, YELB, BLK, PARCH, GOLDB, BRN, RED, SKY2 = (255, 92, 32, 255), (214, 78, 52, 255), (25, 230, 193, 255), (24, 48, 120, 255), (120, 134, 154, 255), (255, 214, 40, 255), (34, 32, 44, 255), (242, 222, 172, 255), (255, 200, 60, 255), (130, 84, 50, 255), (226, 40, 60, 255), (120, 190, 255, 255)
LA.NEW.update({
    'morrow': dict(sk=0, style='part', hair=(70, 50, 40, 255), suit=(30, 120, 130, 255), shade=(24, 96, 106, 255), body='suit', acc=ORG, tie=ORG, add=('specs',), xhat='homburg', hatc=(60, 70, 84, 255)),
    'admiral': dict(sk=1, style='slick', hair=(240, 240, 246, 255), suit=NAVY, shade=(18, 36, 96, 255), body='official', acc=YELB, xhat='garrison', hatc=(244, 244, 250, 255)),
    'pilot': dict(sk=2, style='quiff', hair=(90, 60, 40, 255), suit=(170, 150, 90, 255), shade=(140, 122, 70, 255), body='flannel', acc=RED, xhat='pilot', hatc=(120, 84, 52, 255)),
    'fremont': dict(sk=0, style='curly', hair=(150, 90, 50, 255), suit=(160, 110, 66, 255), shade=(130, 88, 50, 255), body='frock', acc=RED, add=('stache',), stachec=(130, 76, 40, 255), xhat='coonskin', hatc=(120, 90, 60, 255)),
})


def teye(d, x, y, r, face):                                  # a big cartoon eye on a tower (shocked: tiny pupil + raised brow; happy: closed smile)
    d.dot(x, y, r, WT); d.ellipse(x, y, r, r, outline=LINE, width=int(r * 0.12) + 2)
    if face == 'happy': d.arc(x, y + r * 0.25, r * 0.62, r * 0.5, 200, 340, LINE, int(r * 0.2) + 2)
    else: d.dot(x + r * 0.05, y + r * 0.1, r * (0.3 if face == 'shocked' else 0.45), LINE); d.dot(x - r * 0.08, y - r * 0.12, r * 0.12, WT)
    d.stroke([(x - r * 0.9, y - r * (1.5 if face == 'shocked' else 1.25)), (x + r * 0.9, y - r * (1.7 if face == 'shocked' else 1.3))], LINE, int(r * 0.2) + 3)


def bridge(d, ox, oy, s, cols, face=None):                   # toy Golden Gate: two thick towers (eyes), cable (smile), suspenders, deck; cols = 1 or 2 colours
    xl, xr, top, deck, tw = ox - 430 * s, ox + 430 * s, oy - 800 * s, oy - 230 * s, 96 * s; n = 1 if len(cols) == 1 else 7
    for x in (xl, xr):
        for k in range(n): a, b = top + (oy - 120 * s - top) * k / n, top + (oy - 120 * s - top) * (k + 1) / n; d.rrect(x - tw, a, x + tw, b + 2, 14 * s, fill=cols[k % len(cols)], outline=LINE, width=int(9 * s) + 2)
        d.rrect(x - tw - 20 * s, top - 24 * s, x + tw + 20 * s, top + 40 * s, 14 * s, fill=cols[-1], outline=LINE, width=int(9 * s) + 2)
        [d.stroke([(x - tw, y), (x + tw, y)], dk(cols[0], 0.6), int(8 * s) + 2) for y in (deck - 170 * s, deck - 20 * s)]
    Y = (8 * (deck - 80 * s) - 2 * (top + 40 * s)) / 6; main = bez((xl, top + 40 * s), (xl + 220 * s, Y), (xr - 220 * s, Y), (xr, top + 40 * s))
    left = bez((xl, top + 40 * s), (xl - 100 * s, top + 200 * s), (ox - 740 * s, deck - 140 * s), (ox - 860 * s, deck)); right = bez((xr, top + 40 * s), (xr + 100 * s, top + 200 * s), (ox + 740 * s, deck - 140 * s), (ox + 860 * s, deck))
    for pts in (main, left, right):
        for i in range(2, len(pts) - 2, 5): d.stroke([pts[i], (pts[i][0], deck)], dk(cols[0], 0.7), int(5 * s) + 2)
        d.stroke(pts, dk(cols[0], 0.55), int(16 * s) + 3); d.stroke(pts, cols[0], int(9 * s) + 2)
    m = 9 if n > 1 else 1
    for k in range(m): d.rect(ox - 880 * s + 1760 * s * k / m, deck, ox - 880 * s + 1760 * s * (k + 1) / m + 1, deck + 44 * s, cols[k % len(cols)])
    d.rect(ox - 880 * s, deck + 44 * s, ox + 880 * s, deck + 54 * s, LINE); d.stroke([(ox - 880 * s, deck), (ox + 880 * s, deck)], LINE, int(8 * s) + 2)
    if face:
        for x in (xl, xr): teye(d, x, top + 250 * s, 86 * s, face)


def sea(d, w, y0, y1):                                       # teal toy water slab with foam arcs
    d.rrect(40, y0, w - 40, y1, 60, fill=(36, 160, 184, 255), outline=LINE, width=14); [d.arc(160 + k * 240, y0 + 80 + (k % 2) * 50, 70, 20, 200, 340, (210, 248, 252, 255), 8) for k in range((w - 200) // 240)]


def paintcan(d, cx, cy, s, tilt=0, pour=False):              # PRIMER can (red-orange label), optional paint pour
    d.rrect(cx - 170 * s, cy - 150 * s, cx + 170 * s, cy + 190 * s, 40 * s, fill=STL, outline=LINE, width=int(12 * s) + 2); d.rrect(cx - 150 * s, cy - 70 * s, cx + 150 * s, cy + 140 * s, 18 * s, fill=PRIM, outline=LINE, width=int(8 * s) + 2)
    d.ellipse(cx, cy - 150 * s, 170 * s, 40 * s, fill=(170, 180, 196, 255), outline=LINE, width=int(10 * s) + 2); d.ellipse(cx, cy - 150 * s, 120 * s, 22 * s, fill=PRIM)
    d.text(cx, cy + 36 * s, 'PRIMER', int(70 * s), WT, font=SFONT, stroke=int(4 * s) + 1, stroke_fill=LINE)
    d.stroke(bez((cx - 170 * s, cy - 120 * s), (cx - 120 * s, cy - 320 * s), (cx + 120 * s, cy - 320 * s), (cx + 170 * s, cy - 120 * s)), LINE, int(10 * s) + 2)
    if pour: d.poly([(cx + 90 * s, cy + 110 * s), (cx + 170 * s, cy + 60 * s), (cx + 330 * s, cy + 560 * s), (cx + 190 * s, cy + 560 * s)], fill=PRIM, outline=LINE, width=int(8 * s) + 2); d.ellipse(cx + 260 * s, cy + 580 * s, 150 * s, 36 * s, fill=PRIM, outline=LINE, width=int(8 * s) + 2)


def hero(face='default'):                                    # HOOK: the toy bridge with eyes and a smile cable (primer: the can pours red-orange on it; happy: loop)
    d = Draw(1800, 1150); sea(d, 1800, 900, 1130); bridge(d, 900, 950, 0.92, (ORG,), face='happy' if face == 'happy' else 'shocked')
    if face == 'primer': paintcan(d, 1480, 700, 0.8, pour=True)
    if face == 'default': [d.text(x, y, '?', 150, TEAL, font=SFONT, stroke=7, stroke_fill=LINE) for x, y in ((420, 170), (1380, 190))]
    return d.out()


def can(face='default'):                                     # macro: a PRIMER can (pour: paint glugs out and drips)
    d = Draw(1500, 1500); paintcan(d, 640, 640, 2.0 if face == 'default' else 1.7, pour=(face == 'pour')); peyes(d, 640, 840, 0.9, 'happy' if face == 'pour' else 'shocked'); return d.out()


def steel(face='default'):                                   # the steel arrives: a barge of grey girders under a yellow crane hook
    d = Draw(1800, 1200); sea(d, 1800, 930, 1170)
    d.poly([(160, 700), (1640, 700), (1500, 960), (300, 960)], fill=NAVY, outline=LINE, width=14)
    for k, y in enumerate((620, 540, 460)): [d.rrect(260 + k * 40, y - 6 + 0, 1440 - k * 40, y + 70, 16, fill=(STL, (150, 162, 180, 255), (104, 116, 136, 255))[k], outline=LINE, width=10)]; [d.dot(300 + k * 40 + j * 140, y + 32, 10, (60, 66, 84, 255)) for j in range(1, 9 - k)]
    d.rect(1480, 120, 1560, 700, YELB); d.poly([(1560, 140), (1560, 210), (700, 360), (700, 300)], fill=YELB, outline=LINE, width=10); d.stroke([(740, 320), (740, 440)], LINE, 8); d.arc(740, 470, 36, 36, 0, 270, LINE, 14)
    d.rrect(1260, 780, 1480, 910, 20, fill=(240, 240, 250, 255), outline=LINE, width=10); peyes(d, 1370, 840, 0.55, 'happy'); return d.out()


def beam(face='default'):                                    # coated in temporary red-orange paint: a roller paints a grey girder (coat: finished, sparkling)
    d = Draw(1700, 1100); full = face == 'coat'; xe = 1500 if full else 760
    d.rrect(120, 640, 1580, 740, 20, fill=STL, outline=LINE, width=12); d.rrect(120, 900, 1580, 1000, 20, fill=STL, outline=LINE, width=12); d.rect(560, 740, 1140, 900, (104, 116, 136, 255))
    d.rrect(120, 640, xe, 740, 20, fill=PRIM, outline=LINE, width=12); d.rrect(120, 900, xe, 1000, 20, fill=PRIM, outline=LINE, width=12); d.rect(560, 740, max(560, min(xe, 1140)), 900, PRIM)
    if full: fburst(d, 850, 800, 520, TEAL, 14, 14); peyes(d, 850, 820, 0.8, 'happy')
    else:
        d.rrect(xe - 90, 330, xe + 350, 470, 56, fill=PRIM, outline=LINE, width=14); d.stroke([(xe + 130, 470), (xe + 130, 560), (xe + 330, 560), (xe + 330, 330)], LINE, 18); d.rrect(xe + 280, 130, xe + 380, 340, 24, fill=(150, 100, 60, 255), outline=LINE, width=12); peyes(d, 850, 820, 0.7, 'shocked')
    return d.out()


def swatch(face='default'):                                  # Morrow loved the colour: an orange swatch with a heart (no: a grey tarp tries to cover it, a red NO ring)
    d = Draw(1400, 1500); d.rrect(260, 120, 1140, 1380, 40, fill=WT, outline=LINE, width=16); d.rrect(320, 180, 1080, 1000, 24, fill=ORG, outline=LINE, width=12); d.ellipse(540, 330, 120, 50, fill=(255, 255, 255, 90))
    peyes(d, 700, 640, 1.0, 'happy' if face == 'default' else 'shocked')
    if face == 'default': [d.poly([(x, y + 40 * s_), (x - 60 * s_, y - 10 * s_), (x - 30 * s_, y - 50 * s_), (x, y - 20 * s_), (x + 30 * s_, y - 50 * s_), (x + 60 * s_, y - 10 * s_)], fill=RED, outline=LINE, width=6) for x, y, s_ in ((1020, 240, 1.4), (400, 120, 1.0), (1180, 520, 0.9))]
    if face == 'no':
        d.poly([(260, 120), (1140, 120), (1140, 700), (900, 620), (700, 780), (480, 640), (260, 720)], fill=(150, 156, 170, 235), outline=LINE, width=12); [d.stroke([(300 + k * 190, 150), (330 + k * 190, 640)], (110, 116, 132, 255), 10) for k in range(5)]
        d.ellipse(700, 740, 330, 330, outline=RED, width=40); d.stroke([(466, 506), (934, 974)], RED, 40)
    d.text(700, 1230, 'MORROW', 120, BRN, font=SFONT) if False else None; return d.out()


def plans(face='default'):                                   # the military's other plans: a clipboard with two striped bridge sketches and question marks
    d = Draw(1500, 1500); d.rrect(150, 100, 1350, 1440, 40, fill=BRN, outline=LINE, width=16); d.rrect(230, 230, 1270, 1360, 20, fill=PARCH, outline=LINE, width=10); d.rrect(520, 60, 980, 200, 30, fill=STL, outline=LINE, width=12)
    bridge(d, 500, 760, 0.28, (YELB, BLK)); bridge(d, 1000, 1180, 0.28, (RED, WT)); [d.text(x, y, '?', 200, TEAL, font=SFONT, stroke=8, stroke_fill=LINE) for x, y in ((1050, 480), (330, 1000))]
    peyes(d, 750, 1280, 0.5, 'shocked'); return d.out()


def bee(face='default'):                                     # the Navy's black and yellow bumblebee bridge: wings, antennae, a buzzing face
    d = Draw(1800, 1150); sea(d, 1800, 900, 1130); [d.ellipse(x, 120, 150, 70, fill=(230, 245, 255, 190), outline=LINE, width=10) for x in (620, 1180)]
    [(d.stroke([(x, 200), (x + sg * 70, 40)], LINE, 8), d.dot(x + sg * 70, 40, 18, YELB)) for x, sg in ((760, -1), (1040, 1))]; bridge(d, 900, 950, 0.92, (YELB, BLK), face='happy'); return d.out()


def cane(face='default'):                                    # the Army Air Corps' red and white candy-cane bridge with peppermint swirls
    d = Draw(1800, 1150); sea(d, 1800, 900, 1130); bridge(d, 900, 950, 0.92, (RED, WT), face='happy')
    for x in (300, 1500): d.dot(x, 250, 90, WT); d.ellipse(x, 250, 90, 90, outline=LINE, width=10); [d.arc(x, 250, 20 + 24 * j, 20 + 24 * j, 0, 300, RED, 14) for j in range(3)]
    return d.out()


def gold(face='default'):                                    # nothing to do with gold: a pile of gold bars (no: a red NO ring over it)
    d = Draw(1500, 1200); [d.rrect(300 + k * 200 - r_ * 100, 800 - r_ * 160, 560 + k * 200 - r_ * 100, 940 - r_ * 160, 26, fill=GOLDB, outline=LINE, width=12) for r_, n_ in ((0, 4), (1, 3), (2, 2)) for k in range(n_)]
    d.text(750, 560, 'GOLD', 130, BRN, font=SFONT, stroke=4, stroke_fill=WT); [d.dot(300 + k * 150, 1010, 50, GOLDB) for k in range(7)]; [d.ellipse(300 + k * 150, 1010, 50, 50, outline=LINE, width=8) for k in range(7)]
    peyes(d, 750, 880, 0.6, 'shocked' if face == 'no' else 'happy')
    if face == 'no': d.ellipse(750, 640, 400, 400, outline=RED, width=46); d.stroke([(470, 360), (1030, 920)], RED, 46)
    return d.out()


def mapc(face='default'):                                    # 1846 parchment map: two coasts, the strait between them, a sailboat, a compass
    d = Draw(1800, 1300); d.rrect(100, 100, 1700, 1200, 40, fill=PARCH, outline=LINE, width=16); d.poly([(140, 140), (800, 140), (700, 500), (760, 800), (640, 1160), (140, 1160)], fill=(214, 176, 112, 255), outline=LINE, width=10)
    d.poly([(1000, 140), (1660, 140), (1660, 1160), (900, 1160), (1000, 800), (940, 500)], fill=(150, 190, 120, 255), outline=LINE, width=10); d.poly([(800, 140), (1000, 140), (940, 500), (1000, 800), (900, 1160), (640, 1160), (760, 800), (700, 500)], fill=(120, 190, 230, 255))
    d.text(850, 560, 'GOLDEN', 84, NAVY, font=SFONT); d.text(850, 650, 'GATE', 84, NAVY, font=SFONT); d.poly([(780, 880), (900, 880), (840, 700)], fill=WT, outline=LINE, width=8); d.rrect(760, 880, 920, 920, 14, fill=BRN, outline=LINE, width=8)
    d.dot(1400, 960, 90, WT); d.ellipse(1400, 960, 90, 90, outline=LINE, width=10); d.poly([(1400, 880), (1424, 960), (1400, 1040), (1376, 960)], fill=RED, outline=LINE, width=6); return d.out()


def plaque(face='default'):                                  # a wooden year plaque with brass letters: 1846 (slam: burst)
    d = Draw(1500, 1000)
    if face == 'slam': fburst(d, 750, 480, 560, GOLDB, 16, 18)
    d.rrect(150, 220, 1350, 760, 50, fill=BRN, outline=LINE, width=18); d.rrect(190, 260, 1310, 720, 36, outline=GOLDB, width=10); d.text(750, 490, '1846', 330 if face == 'slam' else 290, GOLDB, font=SFONT, stroke=10, stroke_fill=LINE); return d.out()


def rush(face='default'):                                    # the Gold Rush: a crowd of tiny miners with pans, a GOLD RUSH banner, gold glitter
    d = Draw(1900, 1100); d.rrect(260, 80, 1640, 300, 40, fill=RED, outline=LINE, width=14); d.text(950, 190, 'GOLD RUSH', 150, YELB, font=SFONT, stroke=6, stroke_fill=LINE); r = np.random.RandomState(8)
    [d.dot(x, y, r_, GOLDB) for x, y, r_ in zip(r.randint(100, 1800, 40), r.randint(320, 1000, 40), r.randint(8, 22, 40))]
    for k in range(6): x, y = 240 + (k % 3) * 600 + (k // 3) * 220, 560 + (k // 3) * 250; mini(d, x, y, 1.3, (BRN, RED, (60, 120, 200, 255), NAVY, (90, 160, 90, 255), PRIM)[k], ((90, 60, 40, 255), (240, 200, 110, 255), (40, 30, 30, 255))[k % 3], arm=1.5, face='laugh')
    return d.out()


def lens(face='default'):                                    # the next landmark hiding in plain sight: a magnifier over a tower, a statue and an arch
    d = Draw(1500, 1500); d.rrect(100, 1000, 1400, 1180, 30, fill=PARCH, outline=LINE, width=12)
    d.rrect(240, 760, 330, 1000, 14, fill=(150, 160, 180, 255), outline=LINE, width=8); d.poly([(220, 760), (350, 760), (285, 620)], fill=(150, 160, 180, 255), outline=LINE, width=8)
    d.dot(700, 820, 60, (120, 190, 160, 255)); d.rect(660, 860, 740, 1000, (120, 190, 160, 255)); d.stroke([(740, 800), (800, 680)], YELB, 14)
    d.arc(1100, 1000, 150, 220, 180, 360, (190, 150, 120, 255), 60)
    d.stroke([(900, 620), (1240, 160)], BRN, 60); d.dot(700, 520, 340, (200, 240, 255, 110)); d.ellipse(700, 520, 340, 340, outline=TEAL, width=36); d.text(700, 500, '?', 380, TEAL, font=SFONT, stroke=10, stroke_fill=LINE)
    return d.out()


def friend(face='default'):                                  # send this to a friend: two tiny pals, one holding up a phone with a heart
    d = Draw(1500, 1200); mini(d, 480, 520, 2.4, TEAL, (90, 60, 40, 255), arm=1.2, face='laugh'); mini(d, 1000, 560, 2.2, ORG, (40, 30, 30, 255), arm=1.0, face='happy')
    d.rrect(780, 160, 960, 420, 24, fill=(40, 44, 64, 255), outline=LINE, width=10); d.poly([(870, 330), (810, 270), (830, 230), (870, 260), (910, 230), (930, 270)], fill=RED); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def dawn(path):                                              # dawn-fog bay: peach-lavender sky, sun glow, fog bands, green Marin hills
    im = M.sky((150, 120, 210), (255, 206, 170), 1.0); d = Draw(W2, H2); d.dot(1700, 380, 120, (255, 236, 190, 255)); d.chord(500, 900, 900, 280, 180, 360, fill=(70, 120, 120, 255)); d.chord(2000, 900, 800, 220, 180, 360, fill=(90, 140, 130, 255))
    [d.ellipse(x, y, 420, 40, fill=(255, 240, 236, 150)) for x, y in ((300, 640), (1300, 700), (2000, 600), (900, 560))]; fl(d, (60, 150, 170, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 380, 300, (255, 230, 190, 120), 60); im.convert('RGB').save(path)


def yardp(path):                                             # steel-blue shipyard: gantry cranes, stacked girders, a hazard-stripe band
    im = M.sky((70, 90, 130), (170, 190, 220), 1.0); d = Draw(W2, H2)
    for x in (400, 1500): d.rect(x, 200, x + 50, 900, YELB); d.rect(x + 300, 200, x + 350, 900, YELB); d.rect(x - 40, 160, x + 400, 230, YELB); d.stroke([(x + 20, 230), (x + 20, 520)], LINE, 6)
    [d.rrect(1900 + k * 60, 760 - k * 90, 2340, 830 - k * 90, 10, fill=(STL, (150, 162, 180, 255))[k % 2], outline=LINE, width=6) for k in range(3)]; [d.poly([(x, 880), (x + 50, 880), (x + 20, 940), (x - 30, 940)], fill=(YELB, BLK)[(x // 50) % 2]) for x in range(0, W2, 50)]
    fl(d, (80, 96, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def blueprint(path):                                         # cyan blueprint office: grid, framed bridge sketches, a window of dawn light
    im = M.sky((16, 90, 150), (70, 170, 220), 1.0); d = Draw(W2, H2); [d.stroke([(x, 0), (x, 900)], (255, 255, 255, 40), 3) for x in range(0, W2, 100)]; [d.stroke([(0, y), (W2, y)], (255, 255, 255, 40), 3) for y in range(0, 900, 100)]
    for x in (300, 1700): d.rrect(x, 160, x + 400, 520, 14, fill=(30, 120, 180, 255), outline=WT, width=10); bridge(d, x + 200, 440, 0.16, (WT,))
    d.rrect(1000, 140, 1400, 560, 20, fill=(255, 220, 190, 255), outline=WT, width=14); fl(d, (20, 100, 160, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 340, 260, (255, 235, 200, 110), 50); im.convert('RGB').save(path)


def harbor(path):                                            # navy harbor: deep-blue sky, grey warship silhouettes, buoys, a flag
    im = M.sky((30, 60, 140), (150, 200, 245), 1.0); d = Draw(W2, H2)
    for x in (400, 1500): d.poly([(x, 760), (x + 700, 760), (x + 620, 860), (x + 60, 860)], fill=(110, 120, 140, 255), outline=LINE, width=8); d.rect(x + 200, 640, x + 420, 760, (140, 150, 168, 255)); d.rect(x + 280, 560, x + 340, 640, (140, 150, 168, 255))
    [d.dot(x, 880, 30, (RED, YELB)[k % 2]) for k, x in enumerate((200, 1200, 2200))]; d.stroke([(2200, 880), (2200, 400)], LINE, 8); d.rect(2200, 400, 2330, 480, NAVY); fl(d, (30, 70, 150, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def airfield(path):                                          # army airfield: sky blue, hangar, striped windsock, runway band
    im = M.sky((90, 170, 250), (235, 248, 255), 1.0); d = Draw(W2, H2); d.rect(1500, 560, 2300, 900, (110, 128, 84, 255)); d.chord(1900, 560, 400, 150, 180, 360, fill=(120, 140, 92, 255)); d.rect(1760, 700, 2040, 900, (70, 84, 56, 255))
    d.stroke([(400, 900), (400, 380)], LINE, 8); [d.poly([(400 + k * 60, 380 + k * 6), (460 + k * 60, 380 + k * 6 + 6), (460 + k * 60, 440 - k * 4), (400 + k * 60, 440)], fill=(RED, WT)[k % 2], outline=LINE, width=4) for k in range(4)]
    d.rect(0, 880, W2, 920, (90, 94, 104, 255)); [d.rect(x, 892, x + 100, 900, WT) for x in range(40, W2, 220)]; fl(d, (130, 150, 100, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def shore(path):                                             # 1846 shore: parchment sky, tan hills, a calm strait with a sailing ship
    im = M.sky((236, 206, 150), (252, 238, 205), 1.0); d = Draw(W2, H2); d.chord(400, 900, 900, 300, 180, 360, fill=(190, 150, 96, 255)); d.chord(2000, 900, 800, 260, 180, 360, fill=(170, 150, 100, 255))
    d.poly([(1100, 820), (1300, 820), (1260, 880), (1140, 880)], fill=BRN, outline=LINE, width=6); d.poly([(1200, 800), (1200, 560), (1330, 780)], fill=WT, outline=LINE, width=6); d.poly([(1190, 800), (1190, 600), (1100, 780)], fill=(240, 232, 214, 255), outline=LINE, width=6)
    d.dot(300, 220, 90, (255, 240, 190, 255)); fl(d, (120, 170, 190, 255)); im.alpha_composite(d.out()); CE.glow(im, 300, 220, 240, (255, 240, 190, 100), 50); im.convert('RGB').save(path)


def hills(path):                                             # gold-rush sunset: amber sky, big sun, brown hills, a timbered mine mouth
    im = M.sky((255, 150, 40), (255, 230, 150), 1.0); d = Draw(W2, H2); d.dot(1200, 440, 220, (255, 246, 200, 255)); d.chord(500, 900, 1000, 360, 180, 360, fill=(160, 100, 56, 255)); d.chord(1900, 900, 900, 300, 180, 360, fill=(140, 88, 50, 255))
    d.rect(1700, 600, 1760, 900, BRN); d.rect(2040, 600, 2100, 900, BRN); d.rect(1680, 580, 2120, 640, BRN); d.rect(1760, 640, 2040, 900, (40, 30, 36, 255)); fl(d, (170, 120, 70, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 440, 340, (255, 240, 180, 130), 60); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('morrow', 'admiral', 'pilot', 'fremont'), faces=('happy', 'shocked'))
    FACE, SIDE, PLATE, RIM = (255, 255, 255, 255), (0, 150, 128, 255), (22, 44, 84, 255), TEAL
    L1, L2, L3 = ['NEVER MEANT', 'TO BE ORANGE?!'], ['THAT ORANGE', 'IS PRIMER?!'], ['REAL COLOR?!', 'WAIT FOR IT']
    su = lambda L, n, dr=0: stopper_units(L, n, FACE, SIDE, PLATE, RIM, drop=dr)
    stop = {'default': su(L1, nunits(L1))}
    for k in range(1, nunits(L2) + 1): stop['bd%d' % k] = su(L2, k, 80); stop['b%d' % k] = su(L2, k)
    for k in range(1, nunits(L3) + 1): stop['cd%d' % k] = su(L3, k, 80); stop['c%d' % k] = su(L3, k)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'primer', 'happy')}, can={'default': can(), 'pour': can('pour')}, steel={'default': steel()}, beam={'default': beam(), 'coat': beam('coat')},
                 swatch={k: swatch(k) for k in ('default', 'no')}, plans={'default': plans()}, bee={'default': bee()}, cane={'default': cane()}, gold={'default': gold(), 'no': gold('no')}, mapc={'default': mapc()},
                 plaque={'default': plaque(), 'slam': plaque('slam')}, rush={'default': rush()}, lens={'default': lens()}, friend={'default': friend()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b4', 'c5'))]
    cards = dict(morrowc=stamp('ARCHITECT IRVING MORROW', 900, (30, 120, 130, 255), 84, -3), navy=stamp('THE NAVY', 760, NAVY, 120, -3), army=stamp('ARMY AIR CORPS', 900, (150, 130, 60, 255), 100, 3),
                 fremontc=stamp('JOHN FREMONT', 860, BRN, 110, -3), name=stamp('THE NAME', 700, (200, 150, 30, 255), 120, -3), rushc=M.bigneon('GOLD', 'RUSH', 600, YEL, ORG), friendc=stamp('A FRIEND', 700, ORG, 120, 3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    M.sandtex(T('dawnfl.jpg'), (70, 160, 176), (60, 146, 164)); CE.tiles(T('yardfl.jpg'), (100, 116, 150), (88, 104, 138)); CE.tiles(T('bpfl.jpg'), (30, 110, 170), (24, 98, 156)); M.sandtex(T('harborfl.jpg'), (40, 84, 160), (32, 72, 146))
    CE.tiles(T('airfl.jpg'), (150, 170, 120), (138, 158, 108)); M.sandtex(T('shorefl.jpg'), (130, 180, 196), (118, 168, 186)); M.sandtex(T('hillsfl.jpg'), (180, 130, 80), (166, 118, 70))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(dawn=dawn, yardp=yardp, blueprint=blueprint, harbor=harbor, airfield=airfield, shore=shore, hills=hills)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
