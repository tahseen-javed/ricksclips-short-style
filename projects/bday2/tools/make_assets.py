#!/usr/bin/env python3
"""Assets for video 48 (Script 4, a fresh look for the same narration as video 44): Happy Birthday was once a song you had to pay to sing on
screen. World (new palette): coral-tangerine sunset rooftop party (hook + loop), maple-amber Louisville street, mint 1893 classroom, navy-brass
record vault, crimson-gold red-carpet premiere, lemon-checker pizza parlor, slate-blue marble courtroom. Accent electric violet #8f5bff.
Cast (new): June (auburn curls, boater, teal frock) and May (black bob, straw hat, coral polka dress) - the two sisters; Mr. Vance the
music boss (grey slick hair, derby, violet suit); Judge Rowe (bald, specs, black robe). Hero = a pink birthday cake whose mouth is zipped
shut with a padlock and a PAY TO SING tag (free: the lock pops, it sings).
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
VIO, CORAL, TANG, GOLD, MINT, NAVYV, CRIM, LEMON, SLATE, PINKC, CREAMC, TEALF = (143, 91, 255, 255), (255, 120, 100, 255), (255, 150, 60, 255), (255, 200, 50, 255), (130, 220, 180, 255), (30, 40, 90, 255), (200, 30, 60, 255), (255, 230, 110, 255), (80, 100, 140, 255), (255, 170, 200, 255), (255, 246, 232, 255), (40, 160, 150, 255)
LA.NEW.update({
    'june': dict(sk=0, style='curly', hair=(170, 80, 40, 255), suit=TEALF, shade=(30, 130, 122, 255), body='frock', acc=GOLD, xhat='boater', hatc=(240, 220, 160, 255)),
    'may': dict(sk=1, style='bob', band=VIO, hair=(40, 30, 30, 255), suit=CORAL, shade=(220, 96, 80, 255), body='polka', acc=WT, xhat='straw', hatc=(250, 230, 150, 255)),
    'vance': dict(sk=2, style='slick', hair=(170, 170, 180, 255), suit=(90, 60, 160, 255), shade=(70, 46, 130, 255), body='suit', acc=GOLD, tie=GOLD, add=('stache',), stachec=(170, 170, 180, 255), xhat='derby', hatc=(40, 30, 50, 255)),
    'rowe': dict(sk=0, style='bald', hair=(240, 240, 244, 255), suit=(34, 30, 44, 255), shade=(24, 20, 34, 255), body='robe', acc=WT, add=('specs',)),
})


def notev(d, cx, cy, s, col):                                # a small music note
    d.ellipse(cx, cy, 46 * s, 36 * s, fill=col, outline=LINE, width=int(8 * s) + 2); d.rect(cx + 30 * s, cy - 150 * s, cx + 46 * s, cy, LINE); d.poly([(cx + 46 * s, cy - 150 * s), (cx + 110 * s, cy - 110 * s), (cx + 46 * s, cy - 100 * s)], fill=LINE)


def cake(d, cx, cy, s, face='default'):                      # two-tier pink cake with candles and a face; default: zipped mouth + padlock
    d.rrect(cx - 420 * s, cy - 40 * s, cx + 420 * s, cy + 300 * s, 60 * s, fill=PINKC, outline=LINE, width=int(14 * s) + 2); d.rrect(cx - 280 * s, cy - 300 * s, cx + 280 * s, cy - 20 * s, 50 * s, fill=CREAMC, outline=LINE, width=int(14 * s) + 2)
    d.stroke(bez((cx - 420 * s, cy + 10 * s), (cx - 200 * s, cy + 110 * s), (cx + 200 * s, cy - 50 * s), (cx + 420 * s, cy + 40 * s)), CREAMC, int(36 * s)); [d.dot(cx + a * s, cy - 300 * s + 6, 16 * s, c) for a, c in ((-200, VIO), (-60, GOLD), (80, MINT), (220, CORAL))]
    for k, a in enumerate((-160, 0, 160)): d.rrect(cx + a * s - 22 * s, cy - 470 * s, cx + a * s + 22 * s, cy - 300 * s, 10 * s, fill=(VIO, MINT, GOLD)[k], outline=LINE, width=int(8 * s) + 2); d.ellipse(cx + a * s, cy - 510 * s, 22 * s, 40 * s, fill=TANG, outline=LINE, width=int(6 * s) + 1)
    peyes(d, cx, cy - 180 * s, 1.0 * s, 'shocked' if face == 'default' else 'happy')
    if face == 'default':
        d.rrect(cx - 220 * s, cy + 100 * s, cx + 220 * s, cy + 150 * s, 20 * s, fill=(200, 200, 214, 255), outline=LINE, width=int(8 * s) + 2); [d.stroke([(cx + x * s, cy + 104 * s), (cx + x * s, cy + 146 * s)], LINE, int(5 * s) + 1) for x in range(-200, 220, 30)]
        d.rrect(cx + 140 * s, cy + 140 * s, cx + 300 * s, cy + 290 * s, 24 * s, fill=GOLD, outline=LINE, width=int(10 * s) + 2); d.arc(cx + 220 * s, cy + 140 * s, 56 * s, 70 * s, 180, 360, LINE, int(18 * s))
    else: d.chord(cx, cy + 110 * s, 150 * s, 110 * s, 0, 180, fill=(150, 40, 60, 255), outline=LINE, width=int(10 * s) + 2)


def hero(face='default'):                                    # HOOK: the zipped, padlocked cake with a PAY TO SING tag (free: sings, confetti, the lock flies off; happy: loop)
    d = Draw(1600, 1500)
    if face == 'free':
        r = np.random.RandomState(3); [d.rrect(x, y, x + 34, y + 18, 6, fill=(VIO, GOLD, MINT, CORAL)[k % 4]) for k, (x, y) in enumerate(zip(r.randint(60, 1500, 40), r.randint(40, 1400, 40)))]
        [notev(d, x, y, 0.9, c) for x, y, c in ((220, 520, VIO), (1380, 460, GOLD), (1300, 900, MINT))]; d.rrect(1240, 150, 1400, 300, 24, fill=GOLD, outline=LINE, width=10); d.arc(1260, 150, 56, 70, 180, 330, LINE, 18)
    cake(d, 800, 900, 1.0, 'free' if face == 'free' else face)
    if face == 'default':
        d.stroke([(1110, 1020), (1300, 640)], LINE, 8); d.poly([(1090, 300), (1580, 350), (1550, 680), (1060, 630)], fill=CREAMC, outline=LINE, width=12)
        d.text(1320, 420, 'PAY TO', 64, VIO, font=SFONT); d.text(1310, 560, 'SING', 104, CRIM, font=SFONT)
    return d.out()


def reel(face='default'):                                    # on screen: a film reel and a film strip showing tiny cakes, a padlock on the strip
    d = Draw(1700, 1200); d.dot(430, 520, 330, (60, 60, 76, 255)); d.ellipse(430, 520, 330, 330, outline=LINE, width=16); [d.dot(430 + 180 * math.cos(a), 520 + 180 * math.sin(a), 70, (30, 30, 40, 255)) for a in np.linspace(0, 6.28, 6, endpoint=False)]; d.dot(430, 520, 50, GOLD)
    d.rrect(560, 700, 1640, 1000, 10, fill=(40, 40, 50, 255), outline=LINE, width=12); [d.rect(x, 716, x + 30, 740, CREAMC) for x in range(600, 1620, 60)]; [d.rect(x, 960, x + 30, 984, CREAMC) for x in range(600, 1620, 60)]
    for k in range(3): x = 640 + k * 320; d.rect(x, 760, x + 260, 940, (255, 236, 200, 255)); cake(d, x + 130, 880, 0.14, 'happy')
    d.rrect(1300, 560, 1460, 700, 24, fill=GOLD, outline=LINE, width=10); d.arc(1380, 560, 56, 70, 180, 360, LINE, 18); return d.out()


def lamp(face='default'):                                    # Louisville, Kentucky: a street lamp with two sign blades and falling maple leaves
    d = Draw(1500, 1400); d.rrect(700, 160, 790, 1360, 20, fill=(40, 50, 60, 255), outline=LINE, width=10); d.poly([(650, 160), (840, 160), (800, 40), (690, 40)], fill=(255, 236, 170, 255), outline=LINE, width=10)
    d.rrect(120, 330, 1380, 560, 30, fill=(40, 110, 70, 255), outline=WT, width=14); d.text(750, 445, 'LOUISVILLE', 150, WT, font=SFONT); d.rrect(260, 610, 1240, 800, 30, fill=(40, 110, 70, 255), outline=WT, width=14); d.text(750, 705, 'KENTUCKY', 130, LEMON, font=SFONT)
    for x, y in ((240, 960), (1180, 1000), (420, 1180), (1060, 1230)): d.poly([(x, y - 50), (x + 30, y - 10), (x + 60, y - 20), (x + 40, y + 20), (x + 50, y + 50), (x, y + 30), (x - 50, y + 50), (x - 40, y + 20), (x - 60, y - 20), (x - 30, y - 10)], fill=TANG, outline=LINE, width=6)
    return d.out()


def cal(face='default'):                                     # 1893: a tear-off calendar pad (slam: burst)
    d = Draw(1300, 1400)
    if face == 'slam': fburst(d, 650, 700, 600, VIO, 16, 18)
    d.rrect(230, 200, 1070, 1260, 40, fill=CREAMC, outline=LINE, width=16); d.rrect(230, 200, 1070, 460, 40, fill=CRIM, outline=LINE, width=16); [d.dot(x, 200, 30, (200, 200, 214, 255)) for x in (400, 650, 900)]
    d.text(650, 800, '1893', 300 if face == 'slam' else 260, VIO, font=SFONT, stroke=10, stroke_fill=LINE); peyes(d, 650, 1100, 0.6, 'happy'); return d.out()


def bell(face='default'):                                    # a classroom song: a school bell and a scroll (write: the scroll unrolls GOOD MORNING TO ALL, notes)
    d = Draw(1700, 1300); d.chord(330, 560, 220, 300, 180, 360, fill=GOLD, outline=LINE, width=14); d.rect(110, 540, 550, 600, GOLD); d.dot(330, 640, 50, (200, 150, 40, 255)); d.rrect(300, 200, 360, 270, 20, fill=(150, 100, 60, 255), outline=LINE, width=8)
    if face == 'write':
        d.rrect(620, 220, 1620, 1040, 30, fill=CREAMC, outline=LINE, width=14); d.text(1120, 480, 'GOOD MORNING', 92, TEALF, font=SFONT); d.text(1120, 700, 'TO ALL', 150, VIO, font=SFONT); [notev(d, x, 930, 0.6, c) for x, c in ((800, VIO), (1440, MINT))]
    else: d.rrect(660, 300, 1580, 420, 60, fill=CREAMC, outline=LINE, width=14); d.ellipse(660, 360, 50, 60, fill=(236, 220, 190, 255), outline=LINE, width=10)
    peyes(d, 330, 470, 0.6, 'happy'); return d.out()


def deed(face='default'):                                    # the music company's contract for the BIRTHDAY LYRICS (owned: a wax seal OWNED; void: NOT VALID + gavel)
    d = Draw(1500, 1500); d.rrect(260, 120, 1240, 1380, 30, fill=CREAMC, outline=LINE, width=16); d.text(750, 300, 'BIRTHDAY', 120, NAVYV, font=SFONT); d.text(750, 430, 'LYRICS', 120, NAVYV, font=SFONT)
    [d.stroke([(360, y), (1140, y)], (190, 180, 170, 255), 10) for y in range(560, 1250, 70)]
    if face == 'owned': d.dot(750, 1040, 220, CRIM); d.ellipse(750, 1040, 220, 220, outline=LINE, width=12); d.text(750, 1040, 'OWNED', 72, CREAMC, font=SFONT)
    if face == 'void':
        s_ = stamp('NOT VALID', 860, CRIM, 140, -12); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(220 * 3), int(700 * 3))); fburst(d, 1200, 1250, 200, GOLD, 12, 12)
        d.rrect(1030, 1140, 1370, 1280, 40, fill=(110, 60, 40, 255), outline=LINE, width=12); d.stroke([(1200, 1140), (1200, 1450)], (150, 100, 60, 255), 34)
    return d.out()


def till(face='default'):                                    # film studios paid fees: a golden cash register with a clapperboard and FEES (paid: coins fly, drawer open)
    d = Draw(1600, 1300); d.rrect(300, 520, 1300, 1160, 50, fill=GOLD, outline=LINE, width=16); d.rrect(380, 300, 1020, 540, 30, fill=(250, 240, 200, 255), outline=LINE, width=14); d.text(700, 420, 'FEES', 150, CRIM, font=SFONT, stroke=4, stroke_fill=LINE)
    [d.rrect(420 + i * 130, 640 + j * 110, 520 + i * 130, 720 + j * 110, 16, fill=CREAMC, outline=LINE, width=8) for i in range(5) for j in range(2)]; d.poly([(1060, 300), (1400, 260), (1420, 380), (1070, 420)], fill=(40, 40, 50, 255), outline=LINE, width=12)
    if face == 'paid': d.rrect(360, 1100, 1240, 1240, 20, fill=(220, 170, 30, 255), outline=LINE, width=12); [(d.dot(x, y, 46, GOLD), d.ellipse(x, y, 46, 46, outline=LINE, width=8)) for x, y in ((240, 400), (1400, 600), (1300, 140), (200, 760))]
    peyes(d, 800, 940, 0.7, 'shocked' if face == 'paid' else 'happy'); return d.out()


def band(face='default'):                                    # restaurants invent strange birthday songs: three cupcake waiters with a kazoo, a tambourine and a trumpet (sing: ??? notes)
    d = Draw(1800, 1200)
    for k in range(3):
        x = 330 + k * 570; c = (PINKC, MINT, LEMON)[k]; d.poly([(x - 170, 640), (x + 170, 640), (x + 130, 1000), (x - 130, 1000)], fill=(VIO, CORAL, TEALF)[k], outline=LINE, width=12)
        d.ellipse(x, 600, 220, 150, fill=c, outline=LINE, width=12); d.dot(x, 440, 40, CRIM); peyes(d, x, 640, 0.6, 'happy' if face == 'sing' else 'shocked')
    d.rrect(520, 720, 700, 760, 14, fill=GOLD, outline=LINE, width=6); d.ellipse(1100, 760, 80, 80, outline=GOLD, width=18); d.poly([(1560, 700), (1760, 640), (1760, 780)], fill=GOLD, outline=LINE, width=8)
    if face == 'sing': [d.text(x, y, '?', 130, VIO, font=SFONT, stroke=5, stroke_fill=WT) for x, y in ((180, 200), (900, 160), (1620, 220))]; [notev(d, x, y, 0.7, c) for x, y, c in ((560, 260, CORAL), (1280, 260, MINT))]
    return d.out()


def tv(face='default'):                                      # sitcoms: a retro TV with a laughing family singing a strange song
    d = Draw(1600, 1300); d.rrect(160, 160, 1440, 1060, 90, fill=(170, 110, 70, 255), outline=LINE, width=16); d.rrect(240, 240, 1180, 980, 70, fill=(170, 230, 230, 255), outline=LINE, width=12)
    for k in range(3): mini(d, 420 + k * 240, 600, 1.4, (VIO, CORAL, TEALF)[k], ((90, 60, 40, 255), (240, 200, 110, 255), (40, 30, 30, 255))[k], face='laugh')
    [d.text(x, y, '?', 90, CRIM, font=SFONT) for x, y in ((380, 330), (1040, 330))]; [d.dot(1310, y, 40, (60, 60, 70, 255)) for y in (400, 560)]; d.stroke([(560, 160), (440, 20)], LINE, 10); d.stroke([(1000, 160), (1120, 20)], LINE, 10); return d.out()


def piggy(face='default'):                                   # to avoid paying: a sneaky piggy bank in sunglasses tiptoeing away (shut: coin slot zipped)
    d = Draw(1500, 1200); d.ellipse(700, 640, 430, 320, fill=PINKC, outline=LINE, width=16); [d.rrect(x, 860, x + 110, 1080, 30, fill=PINKC, outline=LINE, width=12) for x in (420, 640, 860)]
    d.ellipse(1110, 640, 110, 90, fill=(255, 140, 180, 255), outline=LINE, width=12); [d.dot(1080 + a, 640, 16, LINE) for a in (0, 60)]; d.poly([(480, 340), (560, 200), (620, 340)], fill=PINKC, outline=LINE, width=10)
    d.rrect(760, 480, 1080, 580, 30, fill=LINE); d.stroke([(760, 520), (620, 500)], LINE, 12); d.rrect(560, 320, 820, 360, 16, fill=GOLD if face == 'shut' else LINE)
    if face == 'shut': [d.stroke([(x, 316), (x, 364)], LINE, 5) for x in range(580, 810, 26)]
    [(d.dot(x, y, 40, GOLD), d.ellipse(x, y, 40, 40, outline=LINE, width=8)) for x, y in ((200, 300), (260, 140))]; return d.out()


def mbag(face='default'):                                    # the payout: a giant money bag 14 MILLION DOLLARS with gold coins and sparkles
    d = Draw(1600, 1400); d.poly([(560, 380), (1040, 380), (1300, 900), (1220, 1280), (380, 1280), (300, 900)], fill=(120, 190, 110, 255), outline=LINE, width=16); d.poly([(560, 380), (680, 220), (920, 220), (1040, 380)], fill=(120, 190, 110, 255), outline=LINE, width=14)
    d.rrect(560, 360, 1040, 420, 20, fill=GOLD, outline=LINE, width=10); d.text(800, 760, '14', 260, GOLD, font=SFONT, stroke=10, stroke_fill=LINE); d.text(800, 980, 'MILLION', 150, CREAMC, font=SFONT, stroke=6, stroke_fill=LINE); d.text(800, 1150, 'DOLLARS', 100, VIO, font=SFONT, stroke=4, stroke_fill=WT)
    [(d.dot(x, y, 50, GOLD), d.ellipse(x, y, 50, 50, outline=LINE, width=8)) for x, y in ((220, 1240), (330, 1180), (1380, 1250), (1270, 1200))]; [d.dot(x, y, 14, LEMON) for x, y in ((200, 300), (1420, 360), (1500, 800))]; return d.out()


def cat(face='default'):                                     # the friend who sings it worst: a chibi cat friend wailing, wobbly green notes (worst: louder, cracked glass)
    d = Draw(1500, 1400); d.ellipse(600, 960, 260, 230, fill=(255, 190, 110, 255), outline=LINE, width=14); d.dot(600, 560, 280, (255, 190, 110, 255)); d.ellipse(600, 560, 280, 280, outline=LINE, width=14)
    [d.poly([(600 + sg * 250, 380), (600 + sg * 230, 180), (600 + sg * 90, 320)], fill=(255, 190, 110, 255), outline=LINE, width=12) for sg in (-1, 1)]; [d.stroke([(600 + sg * 230, 520), (600 + sg * 400, 500 + j * 40)], LINE, 6) for sg in (-1, 1) for j in (0, 1)]
    peyes(d, 600, 500, 1.0, 'shocked'); d.ellipse(600, 680, 70, 90, fill=(150, 40, 60, 255), outline=LINE, width=10); d.rrect(300, 260, 360, 320, 10, fill=VIO)
    for k in range(4 if face == 'worst' else 2): x, y = 1000 + k * 110, 520 - k * 110; notev(d, x, y, 0.8, (120, 200, 90, 255)); d.stroke(bez((x - 60, y + 80), (x - 20, y + 40), (x + 20, y + 120), (x + 60, y + 80)), LINE, 8)
    d.poly([(1180, 900), (1360, 900), (1320, 1240), (1220, 1240)], fill=(210, 240, 255, 200), outline=LINE, width=10)
    if face == 'worst': d.stroke([(1240, 920), (1280, 1000), (1250, 1060), (1300, 1150)], LINE, 8)
    return d.out()


def crowd(face='default'):                                   # so sing it loud: a rooftop crowd with megaphones and party horns
    d = Draw(1900, 1000)
    for k in range(10):
        x, y = 170 + (k % 5) * 360 + (k // 5) * 150, 460 + (k // 5) * 280; col = (VIO, CORAL, TEALF, GOLD, MINT)[k % 5]; mini(d, x, y, 1.15, col, ((170, 80, 40, 255), (40, 30, 30, 255), (240, 200, 110, 255))[k % 3], arm=1.6 if face == 'loud' else 0.4, face='laugh')
        if k % 3 == 0: d.poly([(x + 90, y - 60), (x + 200, y - 120), (x + 200, y + 10)], fill=GOLD, outline=LINE, width=7)
    if face == 'loud': [notev(d, x, y, 0.6, (VIO, CRIM, TEALF)[k % 3]) for k, (x, y) in enumerate(((150, 200), (600, 140), (1100, 190), (1600, 150)))]
    return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def roof(path):                                              # coral-tangerine sunset rooftop: city silhouettes, string lights, bunting
    im = M.sky((255, 110, 110), (255, 190, 110), 1.0); d = Draw(W2, H2); d.dot(1800, 560, 180, (255, 236, 170, 255))
    for x, w, h in ((0, 300, 360), (320, 240, 460), (600, 360, 300), (1500, 280, 420), (1800, 300, 340), (2120, 280, 480)): d.rect(x, 900 - h, x + w, 900, (150, 60, 90, 255)); [d.rect(x + 30 + i * 60, 900 - h + 40 + j * 70, x + 55 + i * 60, 900 - h + 70 + j * 70, (255, 220, 150, 255)) for i in range(int(w // 60) - 1) for j in range(int(h // 70) - 1) if (i + j) % 3]
    d.stroke(bez((0, 140), (800, 300), (1600, 300), (2400, 140)), LINE, 6); [d.dot(x, 140 + 150 * math.sin(math.pi * x / 2400), 14, (255, 240, 170, 255)) for x in range(60, 2400, 110)]
    [d.poly([(x, 120 + 110 * math.sin(math.pi * x / 2400)), (x + 70, 120 + 110 * math.sin(math.pi * (x + 70) / 2400)), (x + 35, 210 + 110 * math.sin(math.pi * x / 2400))], fill=(VIO, MINT, GOLD)[(x // 140) % 3]) for x in range(30, 2300, 140)]
    fl(d, (190, 90, 90, 255)); im.alpha_composite(d.out()); CE.glow(im, 1800, 560, 300, (255, 230, 170, 120), 60); im.convert('RGB').save(path)


def street(path):                                            # maple-amber Louisville 1893 street: cream Victorian houses, orange maples, gas lamps
    im = M.sky((255, 170, 90), (255, 226, 170), 1.0); d = Draw(W2, H2)
    for x in (200, 900, 1700): d.rect(x, 420, x + 480, 900, (250, 236, 210, 255)); d.poly([(x - 30, 430), (x + 240, 260), (x + 510, 430)], fill=(140, 60, 60, 255)); [d.rect(x + 50 + i * 150, 520, x + 130 + i * 150, 640, (120, 160, 200, 255)) for i in range(3)]
    for x in (700, 1500, 2300): d.rect(x - 14, 600, x + 14, 900, (110, 70, 50, 255)); d.dot(x, 520, 140, (235, 110, 40, 255)); d.dot(x - 70, 580, 90, (250, 150, 50, 255))
    fl(d, (170, 110, 70, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def mintroom(path):                                          # mint 1893 classroom: big windows, a teal chalkboard, alphabet pennants
    im = M.sky((120, 200, 170), (210, 245, 225), 1.0); d = Draw(W2, H2); [d.rrect(x, 180, x + 320, 620, 20, fill=(220, 246, 255, 255), outline=(150, 110, 70, 255), width=20) for x in (100, 1980)]
    d.rrect(700, 200, 1700, 640, 20, fill=(30, 100, 90, 255), outline=(150, 110, 70, 255), width=24); [d.poly([(560 + k * 140, 120), (680 + k * 140, 120), (620 + k * 140, 200)], fill=(VIO, CORAL, GOLD, TEALF)[k % 4]) for k in range(9)]
    d.rect(0, 760, W2, 790, (150, 110, 70, 255)); fl(d, (150, 120, 90, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 400, 200, (255, 250, 220, 110), 50) for x in (260, 2140)]; im.convert('RGB').save(path)


def vault(path):                                             # navy-brass record vault: shelves of golden records, brass bars, velvet glow
    im = M.sky((30, 40, 100), (80, 90, 170), 1.0); d = Draw(W2, H2)
    for x in (100, 1600): d.rect(x, 180, x + 700, 880, (60, 40, 90, 255)); [(d.dot(x + 100 + i * 170, 300 + j * 200, 70, GOLD), d.dot(x + 100 + i * 170, 300 + j * 200, 18, LINE)) for i in range(4) for j in range(3)]
    [d.rect(x, 140, x + 24, 900, (200, 160, 60, 255)) for x in range(900, 1520, 90)]; fl(d, (50, 50, 110, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 400, 340, (255, 210, 120, 80), 60); im.convert('RGB').save(path)


def carpet(path):                                            # crimson-gold red-carpet premiere: searchlight beams, velvet ropes, a marquee shape
    im = M.sky((120, 20, 50), (220, 80, 90), 1.0); d = Draw(W2, H2); [d.poly([(x, 900), (x - 60 + dx, 0), (x + 60 + dx, 0)], fill=(255, 240, 200, 46)) for x, dx in ((500, -300), (1900, 300), (1200, 0))]
    d.rrect(800, 180, 1600, 460, 30, fill=(250, 220, 120, 255), outline=LINE, width=12); [d.dot(x, 200, 14, WT) for x in range(830, 1590, 50)]; [d.dot(x, 440, 14, WT) for x in range(830, 1590, 50)]
    for x in range(200, 2300, 300): d.rect(x - 10, 760, x + 10, 900, GOLD); d.dot(x, 750, 22, GOLD)
    d.stroke([(200, 790), (2300, 790)], CRIM, 14); fl(d, (170, 30, 60, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def pizza(path):                                             # lemon-checker pizza parlor: checker band, round red booths, a menu board shape, hanging lamps
    im = M.sky((255, 210, 90), (255, 240, 180), 1.0); d = Draw(W2, H2); [d.rect(x, 620, x + 60, 680, (CRIM, WT)[(x // 60) % 2]) for x in range(0, W2, 60)]
    for x in (200, 1000, 1800): d.rrect(x, 680, x + 420, 920, 40, fill=CRIM, outline=LINE, width=8)
    d.rrect(900, 120, 1500, 480, 20, fill=(40, 60, 50, 255), outline=(150, 100, 60, 255), width=16); [d.chord(x, 80, 80, 60, 0, 180, fill=TEALF) for x in (400, 2000)]
    fl(d, (230, 150, 70, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 120, 160, (255, 240, 200, 100), 40) for x in (400, 2000)]; im.convert('RGB').save(path)


def marble(path):                                            # slate-blue marble courtroom: columns, a gold seal, the bench
    im = M.sky((60, 80, 130), (150, 170, 210), 1.0); d = Draw(W2, H2); [d.rect(x, 160, x + 140, 900, (180, 190, 214, 255)) for x in (200, 600, 1660, 2060)]; [d.rect(x - 20, 140, x + 160, 190, (200, 208, 230, 255)) for x in (200, 600, 1660, 2060)]
    d.dot(1200, 300, 150, GOLD); d.ellipse(1200, 300, 150, 150, outline=LINE, width=10); d.dot(1200, 300, 90, (220, 170, 40, 255)); d.rect(860, 600, 1540, 900, (60, 50, 70, 255)); d.rect(840, 580, 1560, 620, GOLD)
    fl(d, (90, 100, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 260, (255, 230, 150, 100), 50); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('june', 'may', 'vance', 'rowe'), faces=('happy', 'shocked'))
    FACE, SIDE, PLATE, RIM = (255, 255, 255, 255), (90, 40, 200, 255), (40, 20, 90, 255), GOLD
    L1, L2, L3 = ['PAY TO SING', 'HAPPY BIRTHDAY?!'], ['IT WAS A', 'CLASSROOM SONG!'], ['WHO CASHED IN?!', 'WAIT FOR IT']
    st = lambda L: stopper(L, FACE, SIDE, PLATE, RIM)
    b2, b3 = st(L2), st(L3); stop = {'default': st(L1), 'b': b2, 'c': b3}
    for k, f in enumerate((0.0, 0.4, 0.75)): stop['b%d' % k] = scratch(b2, f, GOLD, 4 + k); stop['c%d' % k] = scratch(b3, f, GOLD, 7 + k)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'free', 'happy')}, reel={'default': reel()}, lamp={'default': lamp()}, cal={'default': cal(), 'slam': cal('slam')}, bell={'default': bell(), 'write': bell('write')},
                 deed={k: deed(k) for k in ('default', 'owned', 'void')}, till={'default': till(), 'paid': till('paid')}, band={'default': band(), 'sing': band('sing')}, tv={'default': tv()}, piggy={'default': piggy(), 'shut': piggy('shut')},
                 mbag={'default': mbag()}, cat={'default': cat(), 'worst': cat('worst')}, crowd={'default': crowd(), 'loud': crowd('loud')})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b1', 'b', 'c'))]
    cards = dict(twoc=stamp('TWO SISTERS', 760, TEALF, 120, -3), avoidc=stamp('TO AVOID PAYING', 900, CORAL, 100, 3), judgec=P_('A FEDERAL', 'JUDGE', SLATE, 760, 120, 130, YEL),
                 freec=M.bigneon('FREE', 'NOW!', 600, YEL, VIO), worstc=stamp('SINGS IT WORST', 900, (90, 150, 60, 255), 100, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('roofl.jpg'), (200, 100, 100), (186, 88, 90)); CE.tiles(T('streetfl.jpg'), (180, 120, 80), (166, 108, 70)); B.tex_wood(T('mintfl.jpg')); CE.tiles(T('vaultfl.jpg'), (60, 60, 120), (52, 52, 106))
    M.sandtex(T('carpetfl.jpg'), (190, 40, 70), (176, 32, 62)); CE.tiles(T('pizzafl.jpg'), (250, 240, 220), (210, 60, 70)); CE.tiles(T('marblefl.jpg'), (110, 120, 160), (98, 108, 146))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(roof=roof, street=street, mintroom=mintroom, vault=vault, carpet=carpet, pizza=pizza, marble=marble)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
