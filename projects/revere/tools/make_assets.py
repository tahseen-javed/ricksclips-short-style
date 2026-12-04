#!/usr/bin/env python3
"""Assets for video 40: Paul Revere never shouted "the British are coming" (1775: almost everyone in Massachusetts still called
themselves British; his real, quieter warning: the Regulars are coming out; he was not the only rider; a British patrol captured him before
Concord; young doctor Samuel Prescott escaped and warned Concord; an 1860 poem made Revere the lone hero, the doctor faded).
Pop-art + lantern-night colonial world (new palette): crimson-cream halftone pop-art sky (hook + loop), mint spring village green,
amber-indigo lantern lane, lavender-silver moonlit hill road, pine-teal forest with lanterns, mint-silver moonlit meadow with stone walls,
pink-orange dawn Concord, plum-gold library. Accent patriot scarlet #ff2d55.
Stars: the speech bubble that was never said, cute horses + riders. Cute cast (new): Paul Revere (navy tricorn with gold trim, blue colonial
coat + cream waistcoat, brown ponytail), young doctor Samuel Prescott (no hat, light-brown quiff, green colonial coat, freckles).
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
from assets_base import bez
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from v37_assets import *

ROOT = B.ROOT
SCAR, CRMR, NAVYR, MINTR, AMBR, INDI, LAVR, PINE, SILV, DAWN, PLUM, GOLDR, BROWN, RCOAT = (255, 45, 85, 255), (255, 244, 224, 255), (30, 50, 110, 255), (140, 220, 180, 255), (255, 190, 80, 255), (50, 50, 120, 255), (180, 160, 230, 255), (30, 110, 100, 255), (200, 220, 240, 255), (255, 160, 120, 255), (110, 40, 90, 255), (240, 190, 70, 255), (150, 100, 60, 255), (220, 40, 50, 255)
LA.NEW.update({
    'revere': dict(sk=0, style='pony', hair=(110, 70, 40, 255), suit=(50, 80, 170, 255), shade=(40, 64, 140, 255), body='colonial', acc=GOLDR, xhat='tricorn', hatc=NAVYR),
    'prescott': dict(sk=1, style='quiff', hair=(170, 120, 70, 255), suit=(60, 140, 90, 255), shade=(46, 116, 72, 255), body='colonial', acc=GOLDR, freckles=1),
})


def horse(d, cx, cy, s, col=(160, 100, 60, 255), rider=NAVYR, lantern=True, leap=0.0, face='happy'):   # cute chibi horse + tiny tricorn rider
    d.ellipse(cx, cy, 300 * s, 160 * s, fill=col, outline=LINE, width=int(12 * s) + 2)
    for k, dx in enumerate((-200, -100, 120, 220)): a = leap * (1 if k < 2 else -1); d.stroke([(cx + dx * s, cy + 100 * s), (cx + (dx + 120 * a) * s, cy + (280 - 60 * abs(a)) * s)], col, int(50 * s)); d.dot(cx + (dx + 120 * a) * s, cy + (290 - 60 * abs(a)) * s, 30 * s, LINE)
    d.ellipse(cx + 300 * s, cy - 170 * s, 130 * s, 110 * s, fill=col, outline=LINE, width=int(12 * s) + 2); d.ellipse(cx + 390 * s, cy - 140 * s, 70 * s, 56 * s, fill=dk(col, 0.85), outline=LINE, width=int(8 * s) + 2)
    d.poly([(cx + 240 * s, cy - 260 * s), (cx + 260 * s, cy - 340 * s), (cx + 300 * s, cy - 270 * s)], fill=col, outline=LINE, width=int(8 * s) + 2); eyes5(d, cx + 320 * s, cy - 190 * s, 0.45 * s, face)
    [d.ellipse(cx + (200 - k * 50) * s, cy - (200 - k * 30) * s, 50 * s, 30 * s, fill=(60, 40, 30, 255)) for k in range(4)]; d.stroke(bez((cx - 290 * s, cy - 40 * s), (cx - 420 * s, cy - 60 * s), (cx - 430 * s, cy + 80 * s), (cx - 380 * s, cy + 160 * s)), (60, 40, 30, 255), int(40 * s))
    if rider:
        d.rrect(cx - 80 * s, cy - 330 * s, cx + 60 * s, cy - 120 * s, 50 * s, fill=rider, outline=LINE, width=int(10 * s) + 2); d.dot(cx - 10 * s, cy - 410 * s, 90 * s, (255, 222, 196, 255)); d.ellipse(cx - 10 * s, cy - 410 * s, 90 * s, 90 * s, outline=LINE, width=int(10 * s) + 2)
        d.dot(cx - 40 * s, cy - 410 * s, 12 * s, LINE); d.dot(cx + 20 * s, cy - 410 * s, 12 * s, LINE); d.poly([(cx - 130 * s, cy - 470 * s), (cx - 10 * s, cy - 440 * s), (cx + 110 * s, cy - 470 * s), (cx - 10 * s, cy - 560 * s)], fill=NAVYR, outline=LINE, width=int(8 * s) + 2)
        if lantern: d.stroke([(cx + 50 * s, cy - 260 * s), (cx + 150 * s, cy - 330 * s)], LINE, int(8 * s) + 2); d.rrect(cx + 120 * s, cy - 330 * s, cx + 190 * s, cy - 230 * s, 14 * s, fill=AMBR, outline=LINE, width=int(8 * s) + 2)


def bubble(face='default'):                                  # THE BRITISH ARE COMING! speech bubble above a cute rider (x: big scarlet X + NEVER SAID)
    d = Draw(1500, 1500); d.ellipse(750, 440, 680, 360, fill=CRMR, outline=LINE, width=16); d.poly([(560, 760), (700, 760), (520, 940)], fill=CRMR, outline=LINE, width=14); d.rect(570, 740, 690, 780, CRMR)
    d.text(750, 330, 'THE BRITISH', 150, NAVYR, stroke=6, stroke_fill=LINE); d.text(750, 500, 'ARE COMING!', 150, RCOAT, stroke=6, stroke_fill=LINE); horse(d, 700, 1180, 0.62)
    if face == 'x': d.stroke([(220, 120), (1280, 760)], SCAR, 70); d.stroke([(1280, 120), (220, 760)], SCAR, 70); s_ = stamp('NEVER SAID!', 760, SCAR, 140, -8); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(370 * 3), int(560 * 3)))
    return d.out()


def villagers():                                             # 1775 Massachusetts villagers with teacups: WE'RE BRITISH!
    d = Draw(1800, 1100); d.rrect(560, 60, 1240, 260, 30, fill=CRMR, outline=LINE, width=12); d.text(900, 160, "WE'RE BRITISH!", 100, NAVYR)
    for k in range(10):
        x, y = 200 + (k % 5) * 340 + (k // 5) * 120, 520 + (k // 5) * 280; col = (SCAR, NAVYR, MINTR, AMBR, LAVR)[k % 5]
        d.rrect(x - 56, y + 34, x + 56, y + 210, 38, fill=col, outline=LINE, width=8); d.dot(x, y, 70, (255, 222, 196, 255)); d.ellipse(x, y, 70, 70, outline=LINE, width=8)
        d.arc(x - 22, y + 4, 12, 10, 200, 340, LINE, 6); d.arc(x + 22, y + 4, 12, 10, 200, 340, LINE, 6); d.chord(x, y + 28, 18, 14, 0, 180, fill=(200, 60, 80, 255))
        d.poly([(x - 80, y - 40), (x, y - 20), (x + 80, y - 40), (x, y - 110)], fill=((40, 40, 50, 255), (90, 60, 40, 255))[k % 2], outline=LINE, width=6)
        d.rrect(x + 50, y + 70, x + 110, y + 120, 12, fill=WT, outline=LINE, width=6); d.arc(x + 116, y + 94, 16, 18, 270, 90, LINE, 6)
    return d.out()


def door(face='default'):                                    # a lantern-lit door: the quiet warning (whisper bubble)
    d = Draw(1300, 1400); d.rrect(340, 300, 960, 1380, 40, fill=(120, 60, 40, 255), outline=LINE, width=16); d.chord(650, 300, 310, 200, 180, 360, fill=(120, 60, 40, 255), outline=LINE, width=16)
    [d.rrect(x, y, x + 200, y + 280, 14, outline=(90, 40, 30, 255), width=10) for x in (400, 700) for y in (420, 780)]; d.dot(900, 900, 26, GOLDR); d.stroke([(1050, 300), (1050, 480)], LINE, 8); d.rrect(990, 480, 1110, 640, 20, fill=AMBR, outline=LINE, width=10)
    d.ellipse(330, 200, 300, 150, fill=CRMR, outline=LINE, width=10); d.text(330, 170, 'THE REGULARS', 56, NAVYR); d.text(330, 240, 'ARE COMING OUT', 52, RCOAT)
    d.text(1150, 180, 'shh...', 90, (200, 200, 230, 255), stroke=4, stroke_fill=LINE); return d.out()


def riders():                                                # not the only rider: three tiny riders racing along a hill road
    d = Draw(1800, 1000); d.chord(900, 1000, 1000, 420, 180, 360, fill=(120, 110, 170, 255), outline=LINE, width=12)
    for k, (x, y, s, c) in enumerate(((420, 640, 0.5, NAVYR), (900, 520, 0.56, (60, 140, 90, 255)), (1400, 660, 0.5, (150, 60, 60, 255)))): horse(d, x, y, s, col=((160, 100, 60, 255), (90, 70, 60, 255), (200, 170, 140, 255))[k], rider=c, leap=0.4)
    return d.out()


def patrol(face='default'):                                  # a line of cute toy-soldier redcoats (caught: circled around a dizzy rider)
    d = Draw(1800, 1100)
    if face == 'caught': horse(d, 900, 640, 0.6, face='dizzy', leap=0.0)
    xs = (200, 420, 1380, 1600) if face == 'caught' else (220, 500, 780, 1060, 1340, 1620)
    for x in xs:
        y = 560; d.rrect(x - 70, y + 60, x + 70, y + 330, 40, fill=RCOAT, outline=LINE, width=8); d.stroke([(x - 66, y + 90), (x + 66, y + 300)], WT, 16); d.stroke([(x + 66, y + 90), (x - 66, y + 300)], WT, 16)
        d.dot(x, y, 80, (255, 222, 196, 255)); d.ellipse(x, y, 80, 80, outline=LINE, width=8); d.dot(x - 26, y + 6, 10, LINE); d.dot(x + 26, y + 6, 10, LINE); d.dot(x - 50, y + 34, 12, (255, 150, 150, 255)); d.dot(x + 50, y + 34, 12, (255, 150, 150, 255))
        d.poly([(x - 110, y - 40), (x, y - 10), (x + 110, y - 40), (x, y - 130)], fill=(40, 40, 50, 255), outline=LINE, width=6); d.stroke([(x + 90, y + 340), (x + 90, y - 40)], (150, 100, 60, 255), 14); d.poly([(x + 80, y - 40), (x + 100, y - 40), (x + 90, y - 100)], fill=(200, 200, 210, 255))
    return d.out()


def signpost(face='default'):                                # CONCORD signpost (x: NEVER REACHED)
    d = Draw(1100, 1300); d.stroke([(550, 300), (550, 1290)], BROWN, 50); d.poly([(150, 220), (880, 220), (1000, 340), (880, 460), (150, 460)], fill=CRMR, outline=LINE, width=14); d.text(540, 340, 'CONCORD', 130, NAVYR)
    if face == 'x': s_ = stamp('NEVER REACHED', 860, SCAR, 110, -10); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(120 * 3), int(560 * 3)))
    eyes(d, 550, 1000, 0.4, 'sad' if face == 'x' else 'happy'); return d.out()


def leap(face='leap'):                                       # Prescott's escape: horse leaping a stone wall (run: galloping)
    d = Draw(1700, 1200)
    if face == 'leap': [d.rrect(150 + k * 180, 900 + (k % 2) * 20, 320 + k * 180, 1080, 30, fill=(170, 170, 180, 255), outline=LINE, width=8) for k in range(8)]
    horse(d, 820, 560 if face == 'leap' else 700, 0.75, col=(90, 70, 60, 255), rider=(60, 140, 90, 255), lantern=False, leap=0.8 if face == 'leap' else 0.5)
    [d.stroke([(160 + k * 30, 600 + k * 60), (380 + k * 30, 600 + k * 60)], (255, 255, 255, 180), 10) for k in range(3)]; return d.out()


def bell(face='default'):                                    # Concord's bell tower ringing the alarm
    d = Draw(1200, 1500); d.rect(320, 600, 880, 1480, (250, 240, 230, 255)); d.rrect(320, 600, 880, 1480, 4, outline=LINE, width=14); d.poly([(280, 620), (600, 160), (920, 620)], fill=SCAR, outline=LINE, width=14)
    d.rect(420, 700, 780, 1000, (60, 50, 60, 255)); d.chord(600, 900, 130, 150, 180, 360, fill=GOLDR, outline=LINE, width=10); d.rect(470, 880, 730, 920, GOLDR); d.dot(600, 950, 26, (150, 110, 40, 255))
    if face == 'ring': [d.arc(600, 850, 260 + k * 70, 200 + k * 50, 200, 340, AMBR, 14) for k in range(3)]
    eyes(d, 600, 1200, 0.6, 'shocked' if face == 'ring' else 'happy'); return d.out()


def finish(face='default'):                                  # the famous ride never finished: FINISH banner unbroken, a stopped sad horse
    d = Draw(1700, 1200); [d.stroke([(x, 200), (x, 1150)], BROWN, 30) for x in (200, 1500)]; d.rrect(200, 200, 1500, 420, 20, fill=CRMR, outline=LINE, width=12); d.text(850, 310, 'FINISH', 150, NAVYR)
    d.stroke([(200, 800), (1500, 800)], SCAR, 18); horse(d, 560, 820, 0.55, face='sad', leap=0.0); return d.out()


def poem(face='default'):                                    # 1860: the famous poem, a spotlight on the lone hero (fade: the doctor's portrait fades away)
    d = Draw(1600, 1200); d.poly([(100, 300), (800, 380), (1500, 300), (1500, 1100), (800, 1180), (100, 1100)], fill=CRMR, outline=LINE, width=16); d.stroke([(800, 380), (800, 1180)], LINE, 10)
    d.text(450, 470, 'THE FAMOUS', 80, PLUM); d.text(450, 560, 'POEM', 110, PLUM); [d.stroke([(200, y), (700, y)], (210, 200, 180, 255), 12) for y in range(660, 1060, 60)]
    d.poly([(1150, 380), (980, 1060), (1320, 1060)], fill=(255, 240, 170, 160)); horse(d, 1150, 880, 0.32, face='happy')
    if face == 'fade':
        g = Draw(1600, 1200); g.dot(1380, 640, 90, (255, 222, 196, 255)); g.rrect(1310, 720, 1450, 900, 40, fill=(60, 140, 90, 255)); im = g.out(); im.putalpha(im.split()[3].point(lambda v: int(v * 0.3))); d.im.alpha_composite(im.resize((d.im.width, d.im.height)))
        d.text(1380, 980, '...?', 80, (160, 150, 170, 255))
    return d.out()


def megaphone(face='default'):                               # someone still yelling that line: a megaphone with a crossed-out bubble
    d = Draw(1500, 1100); d.poly([(260, 520), (700, 320), (700, 900), (260, 700)], fill=SCAR, outline=LINE, width=14); d.rrect(160, 520, 280, 700, 30, fill=(60, 60, 70, 255), outline=LINE, width=10)
    d.ellipse(700, 610, 70, 290, fill=(200, 30, 60, 255), outline=LINE, width=12); d.ellipse(1100, 360, 360, 220, fill=CRMR, outline=LINE, width=12); d.text(1100, 320, 'THE BRITISH', 70, NAVYR); d.text(1100, 410, 'ARE COMING!', 70, RCOAT)
    d.stroke([(800, 200), (1400, 520)], SCAR, 34); d.stroke([(1400, 200), (800, 520)], SCAR, 34); eyes(d, 470, 610, 0.45, 'shocked'); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def popart(path):                                            # crimson-cream pop-art: halftone dots, burst rays, Boston skyline silhouette
    im = M.sky((255, 90, 110), (255, 220, 190), 1.0); d = Draw(W2, H2)
    [d.stroke([(1200, 500), (1200 + 1600 * math.cos(a), 500 + 1600 * math.sin(a))], (255, 240, 220, 70), 60) for a in np.linspace(0, 6.28, 18, endpoint=False)]
    for x in range(0, W2, 50):
        for y in range(0, 700, 50): d.dot(x + (y // 50 % 2) * 25, y, 7 + y // 140, (255, 255, 255, 90))
    for x, h in ((0, 260), (200, 340), (420, 220), (640, 420), (900, 300), (1500, 360), (1750, 260), (2000, 380), (2200, 280)): d.rect(x, 940 - h, x + 200, 940, NAVYR)
    d.rect(1200, 380, 1250, 940, NAVYR); d.poly([(1180, 400), (1225, 260), (1270, 400)], fill=NAVYR); fl(d, (220, 120, 120, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def village(path):                                           # mint spring village green: colonial houses, picket fence, round trees
    im = M.sky((140, 210, 250), (220, 250, 230), 1.0); d = Draw(W2, H2)
    for x, c in ((100, (250, 240, 220, 255)), (600, (200, 80, 70, 255)), (1500, (250, 220, 150, 255)), (2000, (230, 240, 250, 255))):
        d.rect(x, 560, x + 380, 900, c); d.poly([(x - 20, 570), (x + 190, 420), (x + 400, 570)], fill=(60, 60, 80, 255)); [d.rect(x + 40 + j * 110, 620, x + 110 + j * 110, 720, (170, 220, 250, 255)) for j in range(3)]
    for x in (1150, 1300): d.dot(x, 620, 140, (90, 180, 110, 255)); d.rect(x - 15, 700, x + 15, 900, BROWN)
    [d.rect(x, 860, x + 20, 940, WT) for x in range(0, W2, 50)]; d.rect(0, 880, W2, 896, WT); fl(d, (130, 200, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def lane(path):                                              # amber-indigo lantern lane: brick houses, glowing windows, lanterns
    im = M.sky((60, 60, 140), (150, 120, 200), 1.0); d = Draw(W2, H2); M.stars(d, 20, 300, 4)
    for x in range(0, W2, 400): d.rect(x, 340, x + 380, 940, (110, 70, 80, 255)); [d.rrect(x + 50 + j * 150, 420 + i * 200, x + 140 + j * 150, 540 + i * 200, 10, fill=(255, 200, 110, 255)) for i in range(2) for j in range(2)]
    for x in (300, 1300, 2100): d.stroke([(x, 940), (x, 520)], LINE, 12); d.rrect(x - 40, 460, x + 40, 540, 14, fill=AMBR, outline=LINE, width=6)
    fl(d, (90, 80, 110, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 500, 160, (255, 200, 110, 140), 40) for x in (300, 1300, 2100)]; im.convert('RGB').save(path)


def moonhill(path):                                          # lavender-silver moonlit hills, a big moon, a winding road
    im = M.sky((110, 100, 190), (210, 190, 240), 1.0); d = Draw(W2, H2); d.dot(1800, 260, 150, (255, 250, 230, 255)); M.stars(d, 30, 500, 6)
    for k in range(3): d.chord(400 + k * 800, 940, 700, 260 - k * 40, 180, 360, fill=((150, 130, 200, 255), (130, 110, 180, 255), (160, 140, 210, 255))[k])
    d.stroke(bez((0, 900), (700, 700), (1400, 900), (W2, 720)), (230, 220, 250, 255), 30); fl(d, (140, 120, 170, 255)); im.alpha_composite(d.out()); CE.glow(im, 1800, 260, 300, (255, 250, 230, 90), 60); im.convert('RGB').save(path)


def forest(path):                                            # pine-teal night forest with hanging lanterns
    im = M.sky((30, 100, 110), (90, 170, 160), 1.0); d = Draw(W2, H2); M.stars(d, 20, 300, 3)
    for x in range(0, W2, 160): h = 500 + (x * 37) % 260; d.poly([(x - 90, 940), (x, 940 - h), (x + 90, 940)], fill=((30, 90, 80, 255), (40, 110, 90, 255))[(x // 160) % 2])
    for x in (500, 1700): d.stroke([(x, 0), (x, 300)], LINE, 5); d.rrect(x - 36, 300, x + 36, 380, 14, fill=AMBR, outline=LINE, width=6)
    fl(d, (60, 100, 90, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 340, 170, (255, 200, 110, 140), 40) for x in (500, 1700)]; im.convert('RGB').save(path)


def meadow(path):                                            # mint-silver moonlit meadow, stone walls, fireflies
    im = M.sky((90, 170, 170), (200, 240, 230), 1.0); d = Draw(W2, H2); d.dot(500, 240, 110, (255, 255, 235, 255))
    for y in (820, 880): [d.rrect(x, y, x + 150, y + 50, 20, fill=(170, 180, 190, 255), outline=(90, 100, 110, 255), width=5) for x in range(0 + (y % 2) * 60, W2, 160)]
    r = np.random.RandomState(8); [d.dot(r.randint(0, W2), r.randint(300, 800), 8, (255, 250, 160, 255)) for _ in range(40)]
    fl(d, (110, 170, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 500, 240, 260, (255, 255, 230, 90), 60); im.convert('RGB').save(path)


def concord(path):                                           # pink-orange dawn Concord: rooftops, a white church, sunrise
    im = M.sky((255, 140, 120), (255, 220, 170), 1.0); d = Draw(W2, H2); d.dot(1900, 800, 180, (255, 240, 190, 255))
    for x, c in ((0, (240, 220, 210, 255)), (500, (200, 120, 110, 255)), (1500, (230, 200, 160, 255)), (2000, (210, 180, 200, 255))): d.rect(x, 640, x + 400, 940, c); d.poly([(x - 20, 650), (x + 200, 520), (x + 420, 650)], fill=(90, 60, 70, 255))
    fl(d, (200, 140, 110, 255)); im.alpha_composite(d.out()); CE.glow(im, 1900, 800, 360, (255, 230, 170, 110), 60); im.convert('RGB').save(path)


def library(path):                                           # plum-gold library: tall shelves, a spotlight cone, gold sconces
    im = M.sky((110, 40, 90), (190, 100, 140), 1.0); d = Draw(W2, H2)
    for x0 in (60, 1660):
        for y in (240, 460, 680): d.rect(x0, y, x0 + 680, y + 16, (90, 50, 40, 255)); [d.rect(x0 + j * 40, y - 160 + (j % 3) * 20, x0 + j * 40 + 34, y, ((200, 60, 70, 255), (60, 90, 160, 255), (220, 170, 60, 255), (60, 140, 100, 255))[j % 4]) for j in range(17)]
    d.poly([(1200, 0), (900, 940), (1500, 940)], fill=(255, 240, 190, 50)); fl(d, (120, 70, 80, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 160, 100, (255, 220, 140, 100), 40) for x in (900, 1500)]; im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast6(('revere', 'prescott'), faces=('happy', 'shocked'))
    gl = lambda lines: stopper(lines, face=(255, 255, 255, 255), side=(200, 20, 60, 255), plate=(20, 24, 40, 255), rim=SCAR, h=470)
    base_ = gl(['FAMOUS QUOTE', '= FAKE?!'])
    stop = {'g1': glitch(base_, 1.0, 1), 'g2': glitch(base_, 0.5, 2), 'default': base_, 'esc': gl(['1775: WHAT HE', 'REALLY SAID?!']), 'escg': glitch(gl(['1775: WHAT HE', 'REALLY SAID?!']), 0.7, 3),
            'wait': gl(['WHO ELSE', 'RODE?! WAIT...']), 'waitg': glitch(gl(['WHO ELSE', 'RODE?! WAIT...']), 0.7, 4)}
    multi = dict(stop=stop, bubble={'default': bubble(), 'x': bubble('x')}, village={'default': villagers()}, door={'default': door()}, riders={'default': riders()}, patrol={'default': patrol(), 'caught': patrol('caught')},
                 post={'default': signpost(), 'x': signpost('x')}, leap={'default': leap(), 'run': leap('run')}, bell={'default': bell(), 'ring': bell('ring')}, finish={'default': finish()},
                 poem={'default': poem(), 'fade': poem('fade')}, mega={'default': megaphone()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(notonly=stamp('NOT THE ONLY RIDER!', 960, SCAR, 100, -3), capt=stamp('CAPTURED!', 700, RCOAT, 140, 3), presc=P_('YOUNG DOCTOR', 'SAMUEL PRESCOTT', (60, 140, 90, 255), 980, 110, 100, YEL),
                 escaped=stamp('ESCAPED!', 700, (60, 140, 90, 255), 140, -3), warnedc=M.bigneon('HE WARNED', 'CONCORD!', 760, YEL, (255, 160, 120, 255)), unfin=stamp('NEVER FINISHED', 860, PLUM, 110, 3),
                 y1860=M.cal('THE POEM', '1860', PLUM), lone=M.bigneon('THE LONE', 'HERO?', 700, YEL, (255, 200, 120, 255)), faded=stamp('THE DOCTOR FADED...', 960, (110, 100, 130, 255), 96, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('popfl.jpg'), (230, 130, 130), (255, 236, 220)); M.sandtex(T('grassfl.jpg'), (130, 200, 130), (118, 186, 118)); CE.tiles(T('cobfl.jpg'), (110, 100, 130), (98, 88, 118)); M.sandtex(T('roadfl.jpg'), (160, 140, 190), (146, 126, 176))
    M.sandtex(T('pinefl.jpg'), (70, 110, 100), (60, 98, 88)); M.sandtex(T('meadfl.jpg'), (120, 180, 150), (108, 166, 138)); M.sandtex(T('dawnfl.jpg'), (210, 160, 130), (196, 146, 118)); CE.tiles(T('libfl.jpg'), (130, 80, 90), (116, 70, 80))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (230, 150, 150), (216, 136, 136))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(popart=popart, village=village, lane=lane, moonhill=moonhill, forest=forest, meadow=meadow, concord=concord, library=library)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
