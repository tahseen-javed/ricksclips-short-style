#!/usr/bin/env python3
"""Assets for video 46: Snickers began as the name of a horse (Frank and Ethel Mars owned a horse farm in Tennessee; their favorite horse was
named Snickers; when it died they named their new peanut bar after it in 1930; the farm was called Milky Way Farm; the first Snickers sold for
one nickel in Chicago; today it is widely called the best-selling candy bar on the planet). World (new palette): royal-blue spotlight stage
(hook + loop), peach-green Tennessee morning farm, indigo milky-way night, caramel-orange candy factory, teal-brick 1930 Chicago street,
violet space with a planet, candy-pink vending shop. Accent sunshine yellow #ffd21a. Cast (new): Frank Mars (fedora, moustache, tweed),
Ethel Mars (feather hat, polka dress), the Chicago kid. Hero = a chibi brown horse in a blue SNICKERS blanket.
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
BLU, SUN, CAR, CHOC, HRS, MANE, BRK, CREAM, PINK, GRN, VIO, RED = (36, 84, 210, 255), (255, 210, 26, 255), (255, 160, 40, 255), (92, 52, 36, 255), (176, 112, 64, 255), (70, 42, 30, 255), (200, 90, 70, 255), (255, 244, 226, 255), (255, 150, 190, 255), (80, 170, 90, 255), (110, 60, 170, 255), (226, 40, 60, 255)
LA.NEW.update({
    'frank': dict(sk=0, style='part', hair=(90, 60, 40, 255), suit=(196, 154, 102, 255), shade=(166, 128, 82, 255), body='tweed', acc=BLU, add=('stache',), stachec=(90, 60, 40, 255), xhat='fedora', hatc=(150, 90, 50, 255)),
    'ethel': dict(sk=1, style='bob', hair=(200, 130, 60, 255), suit=(150, 60, 140, 255), shade=(120, 44, 112, 255), body='polka', acc=WT, xhat='feather', hatc=(240, 214, 120, 255), band=(255, 210, 26, 255)),
})


def horse(d, cx, cy, s, face='default', blanket=True):      # chibi horse, side view facing right; (cx, cy) = body centre
    X = lambda v: cx + v * s; Y = lambda v: cy + v * s
    d.stroke(bez((X(-330), Y(-40)), (X(-520), Y(-60)), (X(-500), Y(220)), (X(-400), Y(300))), MANE, int(70 * s)); d.stroke(bez((X(-330), Y(-40)), (X(-520), Y(-60)), (X(-500), Y(220)), (X(-400), Y(300))), (110, 70, 48, 255), int(40 * s))
    for dx in (-230, -90, 150, 290): d.rrect(X(dx - 46), Y(120), X(dx + 46), Y(400), 30 * s, fill=HRS, outline=LINE, width=int(12 * s) + 2); d.rrect(X(dx - 50), Y(350), X(dx + 50), Y(410), 18 * s, fill=MANE, outline=LINE, width=int(10 * s) + 2)
    d.ellipse(X(0), Y(0), 400 * s, 250 * s, fill=HRS, outline=LINE, width=int(14 * s) + 2); d.poly([(X(240), Y(-120)), (X(400), Y(-330)), (X(520), Y(-130)), (X(380), Y(60))], fill=HRS, outline=LINE, width=int(12 * s) + 2)
    d.ellipse(X(470), Y(-250), 255 * s, 235 * s, fill=HRS, outline=LINE, width=int(14 * s) + 2); [d.poly([(X(x0), Y(-420)), (X(x0 + 60), Y(-620)), (X(x0 + 150), Y(-420))], fill=HRS, outline=LINE, width=int(10 * s) + 2) for x0 in (330, 480)]
    d.poly([(X(310), Y(-440)), (X(260), Y(-300)), (X(330), Y(-120)), (X(400), Y(-300)), (X(380), Y(-460))], fill=MANE, outline=LINE, width=int(8 * s) + 2); d.ellipse(X(600), Y(-170), 150 * s, 100 * s, fill=(236, 190, 140, 255), outline=LINE, width=int(10 * s) + 2)
    [d.dot(X(x), Y(-180), 12 * s, LINE) for x in (570, 640)]; d.ellipse(X(380), Y(-120), 50 * s, 30 * s, fill=(255, 150, 150, 90))
    if blanket: d.rrect(X(-220), Y(-170), X(230), Y(110), 36 * s, fill=BLU, outline=LINE, width=int(12 * s) + 2); d.rect(X(-216), Y(-60), X(226), Y(-40), SUN); d.text(X(0), Y(-8), 'SNICKERS', int(88 * s), WT, font=SFONT, stroke=int(5 * s) + 1, stroke_fill=LINE)
    ex = 'shocked' if face in ('default', 'bar') else 'happy'; peyes(d, X(430), Y(-300), 1.35 * s, ex)
    if face == 'angel':
        d.ellipse(X(470), Y(-690), 150 * s, 38 * s, outline=SUN, width=int(26 * s) + 2); [d.ellipse(X(x), Y(-60), 190 * s, 70 * s, fill=(250, 252, 255, 230), outline=LINE, width=int(10 * s) + 2) for x in (-120, 40)]
    if face == 'bar': d.rrect(X(560), Y(-130), X(900), Y(-60), 20 * s, fill=CHOC, outline=LINE, width=int(10 * s) + 2); d.rect(X(660), Y(-128), X(800), Y(-62), BLU); d.text(X(730), Y(-95), 'S', int(60 * s), WT, font=SFONT)


def hero(face='default'):                                    # HOOK: the horse named Snickers (angel: a halo + wings; happy: loop; bar: a peanut bar in its mouth)
    d = Draw(1800, 1500); d.ellipse(840, 1330, 700, 90, fill=(20, 40, 120, 160))
    if face == 'angel': [d.ellipse(x, y, 160, 60, fill=(240, 246, 255, 235), outline=LINE, width=8) for x, y in ((300, 1260), (560, 1300), (1080, 1300), (1400, 1260))]
    horse(d, 760, 900, 0.82, face)
    if face == 'default': [d.text(x, y, '?', 160, SUN, font=SFONT, stroke=7, stroke_fill=LINE) for x, y in ((330, 240), (1500, 420))]
    if face == 'angel': [d.dot(x, y, 12, SUN) for x, y in ((300, 400), (1560, 300), (200, 900), (1620, 800), (1000, 140))]
    return d.out()


def bar(d, cx, cy, s, face='happy', bite=False):             # glossy peanut-caramel bar: chocolate shell, peanuts, caramel cut, blue wrapper end, a face
    d.rrect(cx - 400 * s, cy - 130 * s, cx + 400 * s, cy + 130 * s, 70 * s, fill=CHOC, outline=LINE, width=int(14 * s) + 2); d.rrect(cx - 330 * s, cy - 120 * s, cx + 330 * s, cy - 70 * s, 20 * s, fill=(130, 80, 56, 255))
    [d.ellipse(cx - 300 * s + k * 100 * s, cy - 150 * s + (k % 2) * 14 * s, 34 * s, 22 * s, fill=(236, 190, 120, 255), outline=LINE, width=int(6 * s) + 1) for k in range(7)]
    d.rect(cx - 300 * s, cy + 50 * s, cx + 300 * s, cy + 100 * s, CAR); d.rrect(cx - 440 * s, cy - 140 * s, cx - 280 * s, cy + 140 * s, 30 * s, fill=BLU, outline=LINE, width=int(12 * s) + 2); d.rrect(cx + 280 * s, cy - 140 * s, cx + 440 * s, cy + 140 * s, 30 * s, fill=BLU, outline=LINE, width=int(12 * s) + 2)
    d.text(cx, cy - 2 * s, 'SNICKERS', int(110 * s), WT, font=SFONT, stroke=int(6 * s) + 1, stroke_fill=BLU) if False else None
    if bite: d.dot(cx + 380 * s, cy - 120 * s, 70 * s, (0, 0, 0, 0)); d.ellipse(cx + 360 * s, cy - 130 * s, 60 * s, 60 * s, fill=CREAM, outline=LINE, width=int(8 * s) + 2)
    peyes(d, cx, cy - 10 * s, 0.9 * s, face)


def barc(face='default'):                                    # the new peanut bar (default: the bar with a SNICKERS wrapper band; first: gleaming new)
    d = Draw(1700, 1100); d.rrect(270, 250, 1430, 810, 80, fill=BLU, outline=LINE, width=16); d.text(850, 530, 'SNICKERS', 190, WT, font=SFONT, stroke=9, stroke_fill=LINE); d.rrect(270, 700, 1430, 760, 20, fill=SUN)
    bar(d, 850, 960, 0.5, 'happy'); [d.dot(x, y, 12, SUN) for x, y in ((200, 220), (1500, 200), (150, 600), (1560, 560))]; return d.out()


def nick(face='default'):                                    # not a nickname: a NICKNAME tag with a red X (real: a REAL HORSE tag with a tick and the horse)
    d = Draw(1500, 1300); d.rrect(150, 300, 1350, 1000, 60, fill=CREAM, outline=LINE, width=16); d.rrect(150, 300, 1350, 470, 60, fill=RED, outline=LINE, width=16); d.dot(260, 385, 34, CREAM); d.ellipse(260, 385, 34, 34, outline=LINE, width=8)
    if face == 'default': d.text(750, 700, 'NICKNAME', 190, BLU, font=SFONT, stroke=6, stroke_fill=LINE); d.stroke([(300, 560), (1200, 860)], RED, 40); d.stroke([(1200, 560), (300, 860)], RED, 40)
    else: horse(d, 600, 760, 0.28, 'happy'); d.text(1000, 640, 'REAL', 150, GRN, font=SFONT, stroke=5, stroke_fill=LINE); d.text(1000, 800, 'HORSE', 150, BLU, font=SFONT, stroke=5, stroke_fill=LINE)
    return d.out()


def barn(face='default'):                                    # the horse farm in Tennessee: a red barn, white fence, two horse heads over the doors
    d = Draw(1800, 1200); d.rect(200, 930, 1600, 1000, (110, 190, 100, 255)); d.rrect(420, 330, 1380, 960, 30, fill=BRK, outline=LINE, width=16); d.poly([(380, 340), (900, 120), (1420, 340)], fill=(120, 54, 46, 255), outline=LINE, width=16)
    d.rrect(700, 520, 1100, 960, 20, fill=CREAM, outline=LINE, width=12); d.stroke([(700, 520), (1100, 960)], BRK, 14); d.stroke([(1100, 520), (700, 960)], BRK, 14); d.dot(900, 300, 50, CREAM); d.ellipse(900, 300, 50, 50, outline=LINE, width=8)
    [d.rrect(x, 780, x + 40, 1000, 10, fill=WT, outline=LINE, width=8) for x in range(60, 400, 90)]; [d.rrect(x, 780, x + 40, 1000, 10, fill=WT, outline=LINE, width=8) for x in range(1480, 1760, 90)]; d.rect(60, 830, 400, 860, WT); d.rect(1480, 830, 1760, 860, WT)
    d.rrect(1200, 420, 1330, 520, 18, fill=HRS, outline=LINE, width=8); peyes(d, 1265, 465, 0.4, 'happy'); return d.out()


def sign(face='default'):                                    # MILKY WAY FARM: a wooden farm sign with a galaxy swirl and stars (glow: glittering)
    d = Draw(1700, 1300); d.rrect(780, 700, 920, 1260, 20, fill=BRN, outline=LINE, width=12); d.rrect(130, 140, 1570, 760, 60, fill=(110, 90, 220, 255), outline=LINE, width=18)
    [d.arc(850, 450, 120 + 70 * k, 60 + 36 * k, 200, 340, (200, 190, 255, 255), 10) for k in range(3)]; d.text(850, 260, 'MILKY WAY', 160, SUN, font=SFONT, stroke=6, stroke_fill=LINE); d.text(850, 620, 'FARM', 150, WT, font=SFONT, stroke=6, stroke_fill=LINE)
    r = np.random.RandomState(4); [d.dot(x, y, 7 if k % 3 else 12, (255, 246, 200, 255)) for k, (x, y) in enumerate(zip(r.randint(180, 1520, 26), r.randint(180, 720, 26)))]
    if face == 'glow': fburst(d, 850, 420, 560, SUN, 16, 12)
    return d.out()


def nickel(face='default'):                                  # one nickel: a giant shiny coin with a face (slam: burst)
    d = Draw(1400, 1400)
    if face == 'slam': fburst(d, 700, 680, 600, SUN, 16, 16)
    d.dot(700, 700, 420, (200, 206, 214, 255)); d.ellipse(700, 700, 420, 420, outline=LINE, width=20); d.ellipse(700, 700, 340, 340, outline=(150, 156, 170, 255), width=14); d.text(700, 520, 'ONE', 120, (90, 100, 120, 255), font=SFONT)
    d.text(700, 900, 'NICKEL', 140, (90, 100, 120, 255), font=SFONT); peyes(d, 700, 700, 1.1, 'happy'); d.ellipse(540, 480, 120, 40, fill=(255, 255, 255, 120)); return d.out()


def line(face='default'):                                    # the new peanut bar: a conveyor of bars under a peanut hopper (press: a caramel stamp lands)
    d = Draw(1800, 1200); d.poly([(560, 120), (1240, 120), (1100, 480), (700, 480)], fill=(200, 206, 214, 255), outline=LINE, width=14); [d.ellipse(660 + k * 120, 100 + (k % 2) * 14, 44, 30, fill=(236, 190, 120, 255), outline=LINE, width=8) for k in range(5)]
    d.rect(840, 480, 960, 620, CAR); d.rrect(100, 760, 1700, 900, 60, fill=(70, 70, 86, 255), outline=LINE, width=16); [d.dot(180 + k * 140, 830, 34, (120, 124, 140, 255)) for k in range(12)]
    for k in range(4): bar(d, 360 + k * 360, 700, 0.2, 'happy')
    return d.out()


def street(face='default'):                                  # Chicago 1930: a pushcart candy stand with a CHICAGO flag and a nickel price tag
    d = Draw(1800, 1300); d.rrect(260, 640, 1540, 960, 40, fill=BRK, outline=LINE, width=16); d.poly([(220, 640), (1580, 640), (1500, 420), (300, 420)], fill=(240, 240, 250, 255), outline=LINE, width=14); [d.poly([(300 + k * 240, 420), (540 + k * 240 - 20, 420), (520 + k * 240 - 10, 640), (320 + k * 240, 640)], fill=BLU) for k in range(0, 5, 2)]
    [bar(d, 430 + k * 320, 780, 0.2, 'happy') for k in range(4)]; d.dot(420, 1040, 110, (60, 60, 76, 255)); d.dot(1380, 1040, 110, (60, 60, 76, 255)); d.ellipse(420, 1040, 110, 110, outline=LINE, width=12); d.ellipse(1380, 1040, 110, 110, outline=LINE, width=12)
    d.stroke([(900, 420), (900, 140)], LINE, 10); d.rrect(900, 140, 1360, 300, 20, fill=BLU, outline=LINE, width=10); d.text(1130, 220, 'CHICAGO', 100, WT, font=SFONT); return d.out()


def planet(face='default'):                                  # the best-selling candy bar on the planet: Earth with a bar orbiting it and a gold BEST-SELLING ribbon
    d = Draw(1800, 1500); d.dot(900, 780, 520, (50, 130, 220, 255)); d.ellipse(900, 780, 520, 520, outline=LINE, width=20)
    d.poly([(560, 620), (760, 540), (840, 700), (700, 860), (540, 780)], fill=GRN, outline=LINE, width=10); d.poly([(980, 520), (1220, 600), (1180, 800), (1020, 900), (940, 720)], fill=GRN, outline=LINE, width=10)
    d.arc(900, 780, 640, 150, 190, 350, (250, 250, 255, 230), 18); bar(d, 1280, 360, 0.36, 'happy'); d.poly([(260, 1150), (1540, 1150), (1480, 1330), (320, 1330)], fill=SUN, outline=LINE, width=14); d.text(900, 1240, 'BEST-SELLING', 120, CHOC, font=SFONT)
    if face == 'crown': d.poly([(780, 280), (840, 130), (900, 230), (960, 130), (1020, 280)], fill=SUN, outline=LINE, width=10)
    peyes(d, 900, 760, 1.4, 'happy'); return d.out()


def mystery(face='default'):                                 # tomorrow's famous snack: a wrapped mystery snack with a big ? and a TOMORROW tag
    d = Draw(1500, 1500); d.poly([(300, 360), (1200, 360), (1160, 1240), (340, 1240)], fill=VIO, outline=LINE, width=16); [d.poly([(300 + k * 60, 360), (330 + k * 60, 300), (360 + k * 60, 360)], fill=VIO, outline=LINE, width=10) for k in range(0, 15, 2)]
    d.text(750, 780, '?', 560, SUN, font=SFONT, stroke=12, stroke_fill=LINE); d.rrect(420, 1180, 1080, 1360, 30, fill=CREAM, outline=LINE, width=12); d.text(750, 1270, 'TOMORROW', 110, VIO, font=SFONT); peyes(d, 750, 560, 0.9, 'shocked'); return d.out()


def friend(face='default'):                                  # a friend eating one: a tiny pal chomping a bar, crumbs flying (eat: bigger bite)
    d = Draw(1500, 1200); mini(d, 640, 520, 2.6, (BLU, GRN, VIO)[0], (90, 60, 40, 255), arm=1.0, face='laugh'); d.rrect(900, 520, 1300, 640, 40, fill=CHOC, outline=LINE, width=12); d.rect(1100, 522, 1300, 638, BLU)
    d.ellipse(920, 520, 40, 40, fill=CREAM, outline=LINE, width=8); [d.dot(820 + k * 50, 700 + (k % 2) * 40, 10, CHOC) for k in range(5)]; return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def stage(path):                                             # royal-blue spotlight stage: cobalt sky, light cones, caramel-gold confetti, a star curtain
    im = M.sky((20, 50, 170), (90, 140, 245), 1.0); d = Draw(W2, H2); [d.poly([(x, 120), (x - 220, 940), (x + 220, 940)], fill=(255, 250, 220, 46)) for x in (500, 1200, 1900)]; r = np.random.RandomState(7)
    [d.rect(x, y, x + 20, y + 12, (SUN, CAR, WT)[k % 3]) for k, (x, y) in enumerate(zip(r.randint(0, W2, 90), r.randint(0, 800, 90)))]; d.rect(0, 0, 160, 900, (24, 40, 140, 255)); d.rect(W2 - 160, 0, W2, 900, (24, 40, 140, 255))
    fl(d, (30, 70, 190, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 300, (255, 250, 220, 90), 60); im.convert('RGB').save(path)


def farm(path):                                              # Tennessee morning: peach sky, rolling green hills, a far red barn, a white fence line
    im = M.sky((255, 200, 160), (255, 242, 214), 1.0); d = Draw(W2, H2); d.dot(400, 300, 100, (255, 244, 200, 255)); d.chord(700, 900, 1100, 340, 180, 360, fill=(120, 190, 100, 255)); d.chord(1900, 900, 900, 280, 180, 360, fill=(96, 170, 90, 255))
    d.rect(1700, 580, 2000, 840, BRK); d.poly([(1680, 590), (1850, 480), (2020, 590)], fill=(120, 54, 46, 255)); [d.rect(x, 800, x + 14, 900, WT) for x in range(0, 1500, 70)]; d.rect(0, 830, 1500, 846, WT)
    fl(d, (110, 180, 96, 255)); im.alpha_composite(d.out()); CE.glow(im, 400, 300, 240, (255, 244, 200, 110), 50); im.convert('RGB').save(path)


def night(path):                                             # indigo milky-way night: a glowing star band, a barn silhouette, a crescent moon
    im = M.sky((60, 50, 150), (160, 120, 225), 1.0); d = Draw(W2, H2); r = np.random.RandomState(3)
    [d.dot(x, y, r_, (255, 246, 210, 255)) for x, y, r_ in zip(r.randint(0, W2, 160), r.randint(0, 760, 160), r.randint(2, 7, 160))]
    d.poly([(0, 560), (800, 220), (1600, 100), (2400, 60), (2400, 220), (1600, 300), (800, 520), (0, 760)], fill=(210, 190, 255, 70)); d.dot(2000, 260, 90, (255, 244, 200, 255)); d.dot(2040, 240, 82, (30, 24, 90, 255))
    d.rect(300, 700, 700, 900, (24, 20, 56, 255)); d.poly([(280, 710), (500, 600), (720, 710)], fill=(24, 20, 56, 255)); fl(d, (80, 66, 156, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 280, 400, (200, 180, 255, 70), 60); im.convert('RGB').save(path)


def factory(path):                                           # caramel-orange candy factory: pipes, tall windows, a gear, a drizzle of caramel
    im = M.sky((255, 150, 50), (255, 226, 150), 1.0); d = Draw(W2, H2); [d.rrect(x, 180, x + 260, 620, 14, fill=(255, 236, 190, 255), outline=LINE, width=10) for x in (200, 1000, 1800)]
    [d.rect(x, 0, x + 70, 300, (200, 110, 40, 255)) for x in (700, 1500)]; d.dot(1250, 600, 140, (190, 110, 50, 255)); [d.dot(1250 + 140 * math.cos(a), 600 + 140 * math.sin(a), 30, (190, 110, 50, 255)) for a in np.linspace(0, 6.28, 10, endpoint=False)]; d.dot(1250, 600, 50, (255, 226, 150, 255))
    fl(d, (200, 120, 50, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def chicago(path):                                           # teal-brick 1930 Chicago: grey-teal sky, brick towers with window grids, an elevated rail
    im = M.sky((90, 160, 176), (214, 234, 230), 1.0); d = Draw(W2, H2)
    for x, w, h, c in ((100, 420, 700, (190, 90, 70, 255)), (650, 360, 560, (170, 76, 60, 255)), (1100, 460, 780, (200, 104, 80, 255)), (1650, 380, 620, (176, 84, 66, 255)), (2060, 300, 740, (190, 96, 74, 255))):
        d.rect(x, 900 - h, x + w, 900, c); [d.rect(x + 40 + i * 70, 900 - h + 60 + j * 90, x + 80 + i * 70, 900 - h + 110 + j * 90, (255, 236, 170, 255)) for i in range(int(w // 70 - 1)) for j in range(int(h // 90 - 1))]
    d.rect(0, 860, W2, 890, (60, 66, 76, 255)); [d.rect(x, 890, x + 20, 940, (60, 66, 76, 255)) for x in range(60, W2, 200)]; fl(d, (80, 120, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def space(path):                                             # violet space: stars, a ringed planet and a small moon
    im = M.sky((24, 8, 64), (110, 60, 170), 1.0); d = Draw(W2, H2); r = np.random.RandomState(11); [d.dot(x, y, r_, (255, 246, 230, 255)) for x, y, r_ in zip(r.randint(0, W2, 140), r.randint(0, 880, 140), r.randint(2, 6, 140))]
    d.dot(1750, 440, 260, (240, 150, 90, 255)); d.arc(1750, 450, 420, 90, 190, 350, (255, 224, 170, 255), 22); d.dot(420, 300, 70, (200, 210, 235, 255)); fl(d, (50, 24, 100, 255)); im.alpha_composite(d.out()); CE.glow(im, 1750, 440, 340, (255, 190, 120, 80), 60); im.convert('RGB').save(path)


def shop(path):                                              # candy-pink snack shop: vending machines with colour squares, a checker band, a round neon
    im = M.sky((255, 170, 200), (255, 236, 226), 1.0); d = Draw(W2, H2); [d.rect(x, 640, x + 60, 700, (BLU, WT)[(x // 60) % 2]) for x in range(0, W2, 60)]
    for x in (200, 1000, 1800): d.rrect(x, 160, x + 400, 640, 24, fill=(250, 250, 255, 255), outline=LINE, width=12); [d.rect(x + 40 + i * 110, 200 + j * 110, x + 130 + i * 110, 290 + j * 110, (BLU, SUN, RED, GRN, VIO, CAR)[(i + j * 3) % 6]) for i in range(3) for j in range(3)]
    d.ellipse(1500, 160, 90, 90, outline=SUN, width=20); fl(d, (230, 130, 170, 255)); im.alpha_composite(d.out()); CE.glow(im, 1500, 160, 160, (255, 230, 120, 90), 40); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('frank', 'ethel'), faces=('happy', 'shocked'))
    FACE, SIDE, PLATE, RIM = (255, 255, 255, 255), (176, 100, 24, 255), (20, 50, 150, 255), SUN
    L1, L2, L3 = ['SNICKERS WAS', 'A HORSE?!'], ['NOT A NICKNAME!', 'A REAL HORSE!'], ['HORSE TO CANDY?!', 'WAIT FOR IT']
    su = lambda L, n, cur=False, ex=None: stopper_units(L, n, FACE, SIDE, PLATE, RIM, unit='char', cursor=cur, extra=ex)
    stop = {'default': su(L1, nunits(L1, 'char'))}; n2, n3 = nunits(L2, 'char'), nunits(L3, 'char')
    for k in range(4, n2 + 1, 4): stop['b%d' % k] = su(L2, k, True)
    stop['b%d' % n2] = su(L2, n2, False, burst(SUN)); stop['bf'] = stop['b%d' % n2]
    for k in range(4, n3 + 1, 4): stop['c%d' % k] = su(L3, k, True)
    stop['c%d' % n3] = su(L3, n3, False, burst(SUN)); stop['cf'] = stop['c%d' % n3]
    print('stopper frames', n2, n3)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'happy', 'angel', 'bar')}, barc={'default': barc()}, nick={'default': nick(), 'real': nick('real')}, barn={'default': barn()}, sign={'default': sign(), 'glow': sign('glow')},
                 nickel={'default': nickel(), 'slam': nickel('slam')}, line={'default': line()}, street={'default': street()}, planet={'default': planet(), 'crown': planet('crown')}, mystery={'default': mystery()}, friend={'default': friend()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'bf', 'cf'))]
    cards = dict(marsc=stamp('FRANK AND ETHEL MARS', 900, BLU, 90, -3), tn=stamp('TENNESSEE', 760, (60, 140, 70, 255), 120, -3), y1930=P_('NAMED IN', '1930', BLU, 760, 100, 150, YEL),
                 firstc=stamp('THE FIRST SNICKERS', 900, (200, 120, 30, 255), 100, 3), chic=stamp('CHICAGO', 700, (30, 120, 130, 255), 130, -3), friendc=stamp('A FRIEND EATING ONE', 900, VIO, 90, 3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    M.sandtex(T('stagefl.jpg'), (30, 70, 190), (24, 60, 176)); M.sandtex(T('farmfl.jpg'), (120, 190, 100), (108, 176, 90)); M.sandtex(T('nightfl.jpg'), (90, 76, 170), (80, 66, 156)); CE.tiles(T('factfl.jpg'), (220, 140, 60), (200, 120, 50))
    CE.tiles(T('chifl.jpg'), (90, 130, 140), (78, 118, 128)); M.sandtex(T('spacefl.jpg'), (54, 28, 104), (46, 22, 92)); CE.tiles(T('shopfl.jpg'), (255, 244, 240), (240, 140, 180))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(stage=stage, farm=farm, night=night, factory=factory, chicago=chicago, space=space, shop=shop)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
