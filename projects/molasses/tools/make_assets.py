#!/usr/bin/env python3
"""Assets for video 50: the Boston molasses flood (1919: a wave of syrup twenty-five feet tall races through a Boston street at thirty-five
miles an hour; a giant tank by the harbor holds two million gallons of molasses; it leaks, the company paints it brown to hide the drips;
one warm January lunchtime it cracks with a bang like machine-gun fire; the wave moves faster than a person can run; twenty-one people die;
the walls were far too thin, nobody did the math; on hot summer days Boston still says the old street smells sweet).
World (new palette): mint-winter sky over red-brick North End street with an elevated railway (hook + loop), steel-blue harbor with cranes,
orange scaffold yard, snowy rooftops at noon, purple-amber chase street, navy candle-lit memorial, blueprint-blue inspector office,
pink-lemon summer street. Accent hot magenta #ff3d9a. Cast (new): the dockworker (side part, moustache, flat cap, braces), the kid (curly,
kid cap, knickers), the inspector (bald, specs, homburg, tweed). Hero = a glossy amber syrup wave with big eyes rolling over a little trolley.
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
from assets_base import bez
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from v50_assets import *
from pd_assets import eyes as peyes

ROOT = B.ROOT
MAG, SYR, SYH, STL, BRK, BLK, GRY, CRM, TEAL = (255, 61, 154, 255), (160, 84, 22, 255), (236, 160, 70, 255), (150, 170, 190, 255), (176, 70, 56, 255), (34, 32, 44, 255), (150, 150, 160, 255), (255, 240, 220, 255), (30, 130, 140, 255)
LA.NEW.update({
    'dock': dict(sk=1, style='side', hair=(40, 30, 25, 255), suit=(70, 100, 160, 255), shade=(50, 80, 140, 255), body='braces', acc=(200, 60, 40, 255), add=('stache',), stachec=(40, 30, 25, 255), xhat='flatcap', hatc=(110, 90, 70, 255), band=BLK),
    'kidm': dict(sk=2, style='curly', hair=(150, 80, 40, 255), suit=(240, 130, 60, 255), shade=(210, 100, 40, 255), body='knickers', acc=(60, 140, 200, 255), xhat='kidcap', hatc=(60, 140, 200, 255), band=MAG),
    'insp': dict(sk=0, style='bald', hair=(190, 190, 196, 255), suit=(120, 100, 80, 255), shade=(96, 80, 62, 255), body='tweed', acc=MAG, tie=MAG, add=('specs', 'stache'), stachec=(190, 190, 196, 255), xhat='homburg', hatc=(70, 70, 80, 255), band=MAG),
})


def wave(d, cx, cy, s, face='default'):                        # glossy amber syrup wave: a big curling lip over a hollow, sticky drips, big eyes
    P = lambda x, y: (cx + x * s, cy + y * s)
    pts = bez(P(-650, 420), P(-380, 300), P(-300, 20), P(-420, -150)) + bez(P(-420, -150), P(-520, -230), P(-640, -160), P(-620, -60)) + bez(P(-620, -60), P(-760, -260), P(-560, -470), P(-250, -470)) + bez(P(-250, -470), P(150, -470), P(520, -250), P(640, 420))
    d.poly(pts, fill=SYR, outline=LINE, width=int(16 * s) + 2)
    d.stroke(bez(P(-560, -300), P(-420, -420), P(-100, -430), P(200, -330)), SYH, int(34 * s) + 2); d.stroke(bez(P(-330, 200), P(-280, 60), P(-300, -40), P(-360, -110)), dk(SYR, 0.75), int(26 * s) + 2)
    for x, l in ((-640, 120), (-600, 70), (-560, 150)): d.rrect(cx + x * s - 13 * s, cy - 80 * s, cx + x * s + 13 * s, cy + (l - 60) * s, 13 * s, fill=SYR, outline=LINE, width=int(6 * s) + 2)
    peyes(d, cx + 120 * s, cy - 120 * s, 1.3 * s, 'shocked' if face != 'happy' else 'happy'); d.chord(cx + 120 * s, cy + 70 * s, 120 * s, 90 * s, 0, 180, fill=(90, 40, 20, 255), outline=LINE, width=int(10 * s) + 2)


def trol(d, cx, cy, s):                                      # little red trolley with a pole, round windows, a shocked face
    d.rrect(cx - 260 * s, cy - 160 * s, cx + 260 * s, cy + 120 * s, 50 * s, fill=(220, 50, 50, 255), outline=LINE, width=int(12 * s) + 2); d.rect(cx - 270 * s, cy + 40 * s, cx + 270 * s, cy + 70 * s, (250, 210, 90, 255))
    [d.rrect(cx + x * s - 50 * s, cy - 120 * s, cx + x * s + 50 * s, cy - 30 * s, 16 * s, fill=(200, 230, 250, 255), outline=LINE, width=int(6 * s) + 2) for x in (-170, 170)]; d.stroke([(cx, cy - 160 * s), (cx + 140 * s, cy - 340 * s)], LINE, int(10 * s) + 2)
    [d.ellipse(cx + x * s, cy + 140 * s, 50 * s, 50 * s, fill=BLK) for x in (-160, 160)]; peyes(d, cx, cy - 80 * s, 0.5 * s, 'shocked')


def hero(face='default'):                                    # HOOK: the syrup wave towering over a fleeing trolley beside a lamp post (surge: splash drops)
    d = Draw(1800, 1600); wave(d, 980, 720, 1.25, face)
    trol(d, 420, 1320, 0.75); d.stroke([(1600, 1560), (1600, 1000)], BLK, 22); d.ellipse(1600, 980, 50, 30, fill=(255, 230, 150, 255), outline=LINE, width=8)
    [d.stroke([(60, y), (220, y)], WT, 12) for y in (1200, 1270, 1340)]
    if face == 'surge':
        for k in range(9): a = math.radians(200 + k * 18); d.ellipse(980 + 760 * math.cos(a), 640 + 520 * math.sin(a), 34, 44, fill=SYR, outline=LINE, width=6)
    return d.out()


def crest(face='default'):                                   # macro: the glossy curl of the wave with its big eyes and a dripping lip
    d = Draw(1600, 1400); wave(d, 820, 800, 1.15); [d.ellipse(300 + k * 260, 1300, 40, 50, fill=SYR, outline=LINE, width=6) for k in range(5)]; return d.out()


def pole(face='default'):                                    # a tall striped measuring pole beside the wave: TWENTY-FIVE FEET
    d = Draw(1500, 1700); wave(d, 980, 900, 0.85)
    d.rect(220, 120, 360, 1640, WT); [d.rect(220, y, 360, y + 60, MAG) for y in range(120, 1640, 120)]; d.rect(214, 114, 366, 1646, None) if False else None
    d.stroke([(220, 120), (220, 1640), (360, 1640), (360, 120), (220, 120)], LINE, 10); d.stroke([(150, 140), (760, 140)], LINE, 10)
    d.rrect(40, 300, 760, 600, 30, fill=WT, outline=LINE, width=12); d.text(400, 390, 'TWENTY-FIVE', 76, MAG, font=SFONT); d.text(400, 510, 'FEET', 120, BLK, font=SFONT); return d.out()


def trolley(face='default'):                                 # races through: the trolley fleeing with speed lines and a syrup splash behind
    d = Draw(1700, 1200); trol(d, 900, 620, 1.6); [d.stroke([(1300, y), (1640, y)], WT, 16) for y in (420, 540, 660)]
    for k in range(5): d.ellipse(160 + k * 70, 900 - k * 60, 60, 70, fill=SYR, outline=LINE, width=8)
    return d.out()


def bsign(face='default'):                                   # a green Boston street sign on a cast-iron lamp post
    d = Draw(1500, 1600); d.stroke([(750, 1580), (750, 300)], BLK, 40); d.ellipse(750, 260, 90, 60, fill=(255, 230, 150, 255), outline=LINE, width=12); d.chord(750, 220, 120, 60, 180, 360, fill=BLK)
    d.rrect(150, 560, 1350, 880, 30, fill=(30, 120, 80, 255), outline=LINE, width=14); d.rrect(180, 590, 1320, 850, 20, outline=WT, width=8); d.text(750, 720, 'BOSTON', 220, WT, font=SFONT); return d.out()


def tank(face='default'):                                    # the giant steel molasses tank with a face (leak: drips + worried; brown: painted brown, sly; crack: crack + rivets flying)
    d = Draw(1500, 1600); body = SYR if face == 'brown' else STL
    d.rect(250, 360, 1250, 1500, body); d.ellipse(750, 1500, 500, 90, fill=dk(body, 0.8), outline=LINE, width=14); d.stroke([(250, 360), (250, 1500)], LINE, 14); d.stroke([(1250, 360), (1250, 1500)], LINE, 14)
    d.ellipse(750, 360, 500, 110, fill=dk(body, 1.1) if face != 'brown' else dk(body, 1.2), outline=LINE, width=14); d.chord(750, 300, 300, 120, 180, 360, fill=dk(body, 0.9), outline=LINE, width=12)
    for y in (620, 900, 1180): d.stroke([(254, y), (1246, y)], dk(body, 0.75), 10); [d.dot(x, y + 20, 10, dk(body, 0.6)) for x in range(300, 1220, 70)]
    d.rect(330, 400, 400, 1460, (255, 255, 255, 60))
    peyes(d, 750, 760, 1.2, 'shocked' if face in ('leak', 'crack') else 'happy')
    if face == 'leak':
        for x in (420, 640, 980, 1120): d.rrect(x - 16, 1000, x + 16, 1240, 16, fill=SYR, outline=LINE, width=6); d.ellipse(x, 1260, 26, 32, fill=SYR, outline=LINE, width=6)
    if face == 'brown': d.rrect(1180, 600, 1380, 680, 20, fill=(200, 170, 140, 255), outline=LINE, width=8); d.rect(1270, 680, 1290, 900, BRN)
    if face == 'crack':
        d.stroke([(750, 380), (700, 600), (800, 820), (720, 1060), (790, 1300), (740, 1500)], LINE, 22); d.stroke([(750, 380), (700, 600), (800, 820), (720, 1060), (790, 1300), (740, 1500)], SYH, 8)
        for k in range(8): a = math.radians(k * 45); d.dot(750 + 680 * math.cos(a), 900 + 680 * math.sin(a), 26, GRY); d.ellipse(750 + 680 * math.cos(a), 900 + 680 * math.sin(a), 26, 26, outline=LINE, width=6)
    return d.out()


def paint(face='default'):                                   # a big paint bucket labelled BROWN with a roller dripping brown paint
    d = Draw(1500, 1400); d.poly([(400, 520), (1100, 520), (1040, 1300), (460, 1300)], fill=(220, 226, 236, 255), outline=LINE, width=16); d.ellipse(750, 520, 350, 70, fill=SYR, outline=LINE, width=14)
    d.rrect(470, 800, 1030, 1060, 20, fill=SYR, outline=LINE, width=12); d.text(750, 930, 'BROWN', 116, CRM, font=SFONT)
    d.rrect(820, 140, 1380, 300, 60, fill=SYR, outline=LINE, width=14); d.stroke([(1100, 300), (1100, 420), (900, 460)], BLK, 18); [d.rrect(x - 14, 290, x + 14, 380 + (x % 7) * 10, 14, fill=SYR) for x in (900, 1020, 1200, 1300)]
    return d.out()


def thermo(face='default'):                                  # one warm day: a thermometer shooting up beside melting snow and a smiling sun
    d = Draw(1500, 1500); d.dot(1100, 380, 220, (255, 210, 90, 255)); d.ellipse(1100, 380, 220, 220, outline=LINE, width=12); peyes(d, 1100, 380, 0.7, 'happy')
    d.rrect(420, 160, 620, 1200, 100, fill=WT, outline=LINE, width=16); d.rrect(475, 420, 565, 1200, 45, fill=(240, 60, 60, 255)); d.ellipse(520, 1260, 150, 150, fill=(240, 60, 60, 255), outline=LINE, width=16)
    [d.stroke([(620, y), (680, y)], LINE, 8) for y in range(240, 1160, 90)]; d.text(1080, 900, 'WARM', 200, MAG, font=SFONT, stroke=8, stroke_fill=LINE)
    for x in (900, 1150, 1350): d.chord(x, 1300, 120, 60, 180, 360, fill=WT, outline=LINE, width=8); d.ellipse(x + 60, 1330, 20, 26, fill=(150, 210, 255, 255))
    return d.out()


def noon(face='default'):                                    # January lunchtime: a calendar page JANUARY beside a clock at noon and a lunch pail
    d = Draw(1700, 1300); d.rrect(100, 150, 800, 1050, 30, fill=WT, outline=LINE, width=14); d.rect(110, 160, 790, 380, (60, 120, 200, 255)); d.text(450, 270, 'JANUARY', 110, WT, font=SFONT)
    [d.rect(170 + k * 120, 460 + j * 130, 250 + k * 120, 540 + j * 130, (210, 220, 236, 255)) for k in range(5) for j in range(4)]; d.dot(530, 860, 50, MAG)
    d.dot(1250, 520, 330, (250, 246, 236, 255)); d.ellipse(1250, 520, 330, 330, outline=LINE, width=18); [d.stroke([(1250 + 280 * math.sin(a), 520 - 280 * math.cos(a)), (1250 + 310 * math.sin(a), 520 - 310 * math.cos(a))], LINE, 12) for a in np.linspace(0, 6.28, 12, endpoint=False)]
    d.stroke([(1250, 520), (1250, 250)], LINE, 24); d.stroke([(1250, 520), (1250, 330)], MAG, 16); d.dot(1250, 520, 30, LINE)
    d.rrect(900, 940, 1600, 1220, 30, fill=(250, 210, 90, 255), outline=LINE, width=12); d.text(1250, 1080, 'LUNCHTIME', 80, BLK, font=SFONT); return d.out()


def bang(face='default'):                                    # with a bang: rivets bursting from the tank seam, a comic BANG burst
    d = Draw(1600, 1400); d.rect(100, 300, 700, 1300, STL); d.stroke([(700, 300), (700, 1300)], LINE, 14); fburst(d, 950, 700, 560, MAG, 16, 18)
    for k in range(9): a = math.radians(-70 + k * 18); x, y = 760 + 520 * math.cos(a), 760 + 520 * math.sin(a); d.dot(x, y, 34, GRY); d.ellipse(x, y, 34, 34, outline=LINE, width=8); d.stroke([(x - 70 * math.cos(a), y - 70 * math.sin(a)), (x - 150 * math.cos(a), y - 150 * math.sin(a))], WT, 10)
    d.rrect(820, 560, 1460, 840, 40, fill=(255, 230, 80, 255), outline=LINE, width=14); d.text(1140, 700, 'BANG!', 190, MAG, font=SFONT, stroke=8, stroke_fill=LINE); return d.out()


def runner(face='default'):                                  # faster than a person can run: a tiny doodle man sprinting, the wave right behind him
    d = Draw(1800, 1400); wave(d, 520, 640, 0.75); mini(d, 1300, 900, 1.8, (70, 100, 160, 255), hair=(40, 30, 25, 255), arm=1, face='shocked')
    [d.stroke([(1500, y), (1760, y)], WT, 14) for y in (760, 860, 960)]; [d.ellipse(1150 - k * 80, 1300, 70, 30, fill=(230, 220, 210, 200)) for k in range(4)]; return d.out()


def memorial(face='default'):                                # twenty-one people: a soft memorial plaque with candles and flowers
    d = Draw(1600, 1400); d.rrect(300, 200, 1300, 1000, 60, fill=(70, 80, 120, 255), outline=LINE, width=16); d.rrect(340, 240, 1260, 960, 40, outline=(230, 200, 120, 255), width=8)
    d.text(800, 520, 'TWENTY-ONE', 150, (255, 230, 160, 255), font=SFONT); star(d, 800, 760, 90, (255, 230, 160, 255))
    for k in range(7): x = 220 + k * 195; d.rrect(x - 40, 1080, x + 40, 1300, 14, fill=CRM, outline=LINE, width=8); d.ellipse(x, 1040, 24, 44, fill=(255, 200, 80, 255))
    for x in (160, 1440): [d.dot(x + dx, 1200 + dy, 40, c) for dx, dy, c in ((0, 0, MAG), (-50, 60, (255, 160, 200, 255)), (50, 60, (255, 210, 230, 255)))]
    return d.out()


def flood(face='default'):                                   # the sticky flood: a street knee-deep in glossy syrup, a hat and a boot stuck in it, bubbles
    d = Draw(1800, 1100); d.poly([(60, 560)] + [(x, 520 + 30 * math.sin(x * 0.01)) for x in range(60, 1760, 80)] + [(1740, 1060), (60, 1060)], fill=SYR, outline=LINE, width=14)
    [d.ellipse(x, 640, 140, 20, fill=SYH) for x in (400, 1100)]; d.chord(600, 560, 170, 70, 180, 360, fill=(70, 60, 50, 255), outline=LINE, width=10); d.rect(450, 545, 750, 575, (70, 60, 50, 255))
    d.rrect(1200, 330, 1320, 600, 30, fill=BLK, outline=LINE, width=10); [d.ellipse(x, 760, 30, 30, outline=SYH, width=8) for x in (300, 900, 1500)]; peyes(d, 900, 820, 0.6, 'sad'); return d.out()


def wall(face='default'):                                    # far too thin: a tank wall cut open like a cake slice, a ruler shows how thin, TOO THIN
    d = Draw(1500, 1500); d.rect(600, 120, 660, 1100, STL); d.stroke([(600, 120), (600, 1100), (660, 1100), (660, 120), (600, 120)], LINE, 10); d.rect(662, 120, 1300, 1100, SYR); [d.ellipse(950, y, 220, 30, fill=SYH) for y in (300, 700)]
    d.rect(160, 520, 560, 640, (250, 220, 120, 255)); [d.stroke([(180 + k * 40, 520), (180 + k * 40, 560 + (k % 2) * 30)], LINE, 6) for k in range(10)]; d.stroke([(560, 580), (600, 580)], MAG, 14)
    d.rrect(200, 1180, 1300, 1440, 40, fill=MAG, outline=LINE, width=14); d.text(750, 1310, 'TOO THIN', 190, WT, font=SFONT, stroke=6, stroke_fill=LINE); return d.out()


def math_(face='default'):                                   # nobody ever did the math: an empty chalkboard sum with a giant question mark
    d = Draw(1700, 1300); d.rrect(100, 100, 1600, 1060, 40, fill=(40, 70, 60, 255), outline=(150, 100, 60, 255), width=30)
    d.text(850, 260, 'NOBODY DID', 120, WT, font=SFONT); d.text(850, 420, 'THE MATH', 140, (255, 200, 220, 255), font=SFONT); d.text(600, 760, '? + ? =', 170, WT, font=SFONT); d.text(1260, 760, '?', 300, MAG, font=SFONT, stroke=8, stroke_fill=LINE)
    d.rect(300, 1060, 1400, 1110, (150, 100, 60, 255)); return d.out()


def sweet(face='default'):                                   # summer: a hot sun, scent swirls rising from the cobbles and a sign SMELLS SWEET
    d = Draw(1600, 1500); d.dot(1250, 300, 200, (255, 220, 90, 255)); d.ellipse(1250, 300, 200, 200, outline=LINE, width=12); peyes(d, 1250, 300, 0.6, 'happy')
    for x in (400, 650, 900): d.stroke(bez((x, 1300), (x - 120, 1100), (x + 120, 900), (x, 700)), SYH, 30); d.stroke(bez((x, 1300), (x - 120, 1100), (x + 120, 900), (x, 700)), LINE, 6)
    d.rrect(100, 560, 1050, 820, 40, fill=MAG, outline=LINE, width=14); d.text(575, 690, 'SMELLS SWEET', 110, WT, font=SFONT, stroke=6, stroke_fill=LINE)
    [d.rrect(100 + k * 230, 1330, 300 + k * 230, 1440, 30, fill=(200, 150, 130, 255), outline=LINE, width=8) for k in range(6)]; return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def street(path):                                            # mint-winter sky, red-brick North End rows, an elevated railway on green girders
    im = M.sky((90, 170, 170), (210, 240, 230), 1.0); d = Draw(W2, H2)
    for k, x in enumerate(range(0, W2, 400)): h = 360 + (k % 3) * 80; d.rect(x, 900 - h - 200, x + 380, 900, (BRK, (160, 60, 50, 255), (190, 90, 70, 255))[k % 3]); [d.rect(x + 50 + j * 110, 900 - h - 120 + i * 120, x + 120 + j * 110, 900 - h - 40 + i * 120, (250, 230, 170, 255)) for j in range(3) for i in range(3)]
    d.rect(0, 420, W2, 470, (40, 110, 80, 255)); [d.rect(x, 470, x + 30, 900, (40, 110, 80, 255)) for x in range(100, W2, 500)]; fl(d, (120, 110, 110, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def harbor(path):                                            # steel-blue harbor: water, two cranes, warehouses, gulls
    im = M.sky((60, 110, 170), (190, 220, 240), 1.0); d = Draw(W2, H2); d.rect(0, 700, W2, 900, (40, 90, 140, 255)); [d.stroke([(x, 760), (x + 120, 760)], (150, 200, 240, 255), 8) for x in range(0, W2, 260)]
    for x in (300, 1900): d.stroke([(x, 700), (x, 260)], (230, 120, 40, 255), 24); d.stroke([(x - 100, 280), (x + 360, 280)], (230, 120, 40, 255), 20)
    [d.rect(x, 520, x + 300, 700, (170, 90, 70, 255)) for x in (700, 1100)]; [d.arc(x, 200, 40, 20, 200, 340, WT, 8) for x in (900, 1000, 1500)]; fl(d, (110, 120, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def scaffold(path):                                          # orange scaffold yard: pipes, planks, paint drips on the ground
    im = M.sky((240, 150, 60), (255, 220, 170), 1.0); d = Draw(W2, H2)
    for x in range(100, W2, 300): d.stroke([(x, 900), (x, 200)], (90, 90, 100, 255), 16)
    for y in (360, 600): d.rect(0, y, W2, y + 30, (190, 140, 80, 255))
    [d.ellipse(x, 880, 90, 20, fill=SYR) for x in (400, 1300, 2000)]; fl(d, (200, 150, 110, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def roofs(path):                                             # snowy rooftops at noon under a pale gold winter sun, chimneys puffing
    im = M.sky((120, 170, 230), (255, 236, 190), 1.0); d = Draw(W2, H2); d.dot(1700, 260, 130, (255, 236, 160, 255))
    for k, x in enumerate(range(-100, W2, 420)): d.poly([(x, 900), (x, 600), (x + 210, 450 + (k % 2) * 60), (x + 420, 600), (x + 420, 900)], fill=(170, 80, 70, 255), outline=LINE, width=8); d.poly([(x - 10, 600), (x + 210, 440 + (k % 2) * 60), (x + 430, 600), (x + 210, 520 + (k % 2) * 60)], fill=WT)
    fl(d, (200, 210, 230, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 260, 300, (255, 240, 180, 120), 60); im.convert('RGB').save(path)


def chase(path):                                             # purple-amber chase street: dark brick silhouettes, amber glow at street level
    im = M.sky((90, 40, 120), (240, 150, 80), 1.0); d = Draw(W2, H2)
    for k, x in enumerate(range(0, W2, 300)): d.rect(x, 900 - 300 - (k % 3) * 90, x + 280, 900, (70, 30, 80, 255))
    fl(d, (150, 90, 60, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 860, 900, (255, 170, 80, 110), 80); im.convert('RGB').save(path)


def vigil(path):                                             # navy candle-lit memorial: stars, soft lantern glows, a low wall
    im = M.sky((30, 40, 90), (90, 90, 160), 1.0); d = Draw(W2, H2); [star(d, x, y, 14, (255, 255, 255, 150)) for x in range(100, W2, 230) for y in (120, 330)]
    d.rect(0, 760, W2, 900, (80, 80, 120, 255)); [d.dot(x, 740, 16, (255, 210, 120, 255)) for x in range(150, W2, 260)]; fl(d, (60, 60, 100, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 740, 120, (255, 210, 120, 120), 30) for x in range(150, W2, 260)]; im.convert('RGB').save(path)


def office(path):                                            # blueprint-blue inspector office: pinned drawings, a desk lamp, filing cabinets
    im = M.sky((40, 80, 160), (120, 170, 230), 1.0); d = Draw(W2, H2)
    for x in (300, 900, 1500): d.rect(x, 200, x + 460, 520, (60, 110, 200, 255)); d.ellipse(x + 230, 360, 120, 120, outline=WT, width=6); d.stroke([(x + 40, 480), (x + 420, 240)], WT, 5)
    [d.rect(x, 600, x + 220, 900, (90, 100, 130, 255)) for x in (100, 2100)]; fl(d, (70, 90, 140, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def summer(path):                                            # pink-lemon summer street: striped awnings, a lemon sky, flower boxes
    im = M.sky((255, 150, 190), (255, 240, 150), 1.0); d = Draw(W2, H2)
    for k, x in enumerate(range(0, W2, 480)): d.rect(x + 20, 300, x + 460, 900, (250, 200, 180, 255)); [d.rect(x + 20 + j * 55, 420, x + 75 + j * 55, 500, (MAG, WT)[j % 2]) for j in range(8)]; [d.dot(x + 100 + j * 120, 600, 26, (TEAL, MAG, (255, 210, 60, 255))[j % 3]) for j in range(3)]
    fl(d, (230, 170, 150, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('dock', 'kidm', 'insp'), faces=('happy', 'shocked'))
    stop = stops(drip, ['25 FEET', 'OF SYRUP?!'], ['2 MILLION', 'GALLONS!'], ['HOW?!', 'WAIT FOR IT'], face=CRM, side=(120, 60, 20, 255), plate=(20, 80, 90, 255), rim=MAG, syrup=SYR)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'surge', 'happy')}, crest={'default': crest()}, pole={'default': pole()}, trolley={'default': trolley()}, bsign={'default': bsign()},
                 tank={k: tank(k) for k in ('default', 'leak', 'brown', 'crack')}, paint={'default': paint()}, thermo={'default': thermo()}, noon={'default': noon()}, bang={'default': bang()},
                 runner={'default': runner()}, memorial={'default': memorial()}, flood={'default': flood()}, wall={'default': wall()}, mathb={'default': math_()}, sweet={'default': sweet()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b0', 'b1', 'c2'))]
    cards = dict(leakc=stamp('THE TANK LEAKS', 820, (20, 80, 90, 255), 110, -3), summerc=stamp('HOT SUMMER DAYS', 840, MAG, 104, 3), harborc=stamp('BY THE HARBOR', 800, (40, 90, 140, 255), 110, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('cobfl.jpg'), (130, 116, 112), (116, 104, 100)); B.tex_wood(T('dockfl.jpg')); M.sandtex(T('yardfl.jpg'), (206, 150, 110), (192, 138, 100)); CE.tiles(T('snowfl.jpg'), (196, 206, 226), (184, 194, 216))
    CE.tiles(T('chasefl.jpg'), (150, 90, 60), (136, 80, 52)); CE.tiles(T('vigilfl.jpg'), (70, 70, 110), (60, 60, 100)); CE.tiles(T('offfl.jpg'), (80, 100, 150), (70, 90, 140)); CE.tiles(T('sumfl.jpg'), (236, 180, 160), (222, 166, 146))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(street=street, harbor=harbor, scaffold=scaffold, roofs=roofs, chase=chase, vigil=vigil, office=office, summer=summer)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
