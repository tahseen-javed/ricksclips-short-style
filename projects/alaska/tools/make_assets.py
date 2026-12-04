#!/usr/bin/env python3
"""Assets for video 39: America bought Alaska for about two cents an acre (1867, the United States paid Russia 7.2 million dollars;
newspapers mocked it as Seward's Folly and Seward's Icebox; critics called it a frozen wasteland fit only for polar bears; more than twice
the size of Texas; prospectors found gold, later oil; the icebox became a treasure chest; today the largest state).
Arctic-aurora + treasure-gold world (new palette): teal-violet aurora glacier night (hook + loop), emerald-gold 1867 treaty room,
lavender-rose dusk newsstand street, frosty cyan ice house, pale-blue + pink dawn wasteland, parchment-orange map table, golden-hour gold
rush canyon, deep-teal night oil field with an orange flare, pink-gold sunrise podium. Accent amber gold #ffb800.
Star: Alaska as a snowy land chunk with a face (wearing a 2-cent price tag). Cute cast (new): Seward (white wavy hair, navy frock coat,
big cream cravat), the Russian envoy (fur ushanka, fur-trimmed parka), the critic (red beret, tweed, glasses), the prospector (dented
slouch hat, plaid flannel + suspenders, beard).
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from v37_assets import *
from assets_base import bez

ROOT = B.ROOT
AMB, ICE, SNOW, TEALA, VIOA, EMER, ROSEA, LAV, PARCH, ORGA, OILB, GOLDA, PINKA, RUS = (255, 184, 0, 255), (170, 230, 255, 255), (245, 250, 255, 255), (40, 200, 180, 255), (140, 90, 220, 255), (20, 120, 90, 255), (255, 150, 170, 255), (190, 160, 230, 255), (250, 230, 190, 255), (255, 150, 60, 255), (30, 30, 40, 255), (255, 200, 40, 255), (255, 170, 190, 255), (200, 50, 60, 255)
LA.NEW.update({
    'seward': dict(sk=0, style='quiff', hair=(240, 240, 245, 255), suit=(40, 50, 100, 255), shade=(30, 38, 80, 255), body='frock', acc=AMB),
    'envoy': dict(sk=0, style='side', hair=(120, 80, 50, 255), suit=(150, 60, 60, 255), shade=(120, 46, 46, 255), body='furcoat', acc=AMB, xhat='ushanka', hatc=(110, 70, 50, 255), beard=1),
    'critic': dict(sk=2, style='part', hair=(40, 30, 30, 255), suit=(150, 120, 80, 255), shade=(120, 96, 64, 255), body='tweed', acc=RUS, xhat='beret', hatc=RUS, glasses=1),
    'miner': dict(sk=1, style='side', hair=(90, 50, 30, 255), suit=(200, 60, 50, 255), shade=(160, 46, 40, 255), body='flannel', acc=(60, 80, 140, 255), xhat='prospector', hatc=(150, 100, 60, 255), beard=1),
})


def land(d, cx, cy, s, col=SNOW, rim=ICE):                 # stylised Alaska: a chunky snowy land with a western tail of islands
    pts = [(-420, -200), (-120, -300), (240, -290), (300, -60), (420, 120), (520, 260), (300, 200), (160, 140), (-60, 220), (-260, 160), (-360, 260), (-470, 120), (-400, -20)]
    P = [(cx + x * s, cy + y * s) for x, y in pts]; d.poly(P, fill=col, outline=LINE, width=14); d.poly([(cx + x * s * 0.8, cy + y * s * 0.8 - 30 * s) for x, y in pts[:6]], fill=rim)
    for k in range(5): d.ellipse(cx + (-520 - k * 70) * s, cy + (200 + k * 22) * s, 26 * s, 16 * s, fill=col, outline=LINE, width=6)
    for x, y in ((-200, -160), (60, -200), (220, -120)): d.poly([(cx + (x - 70) * s, cy + (y + 60) * s), (cx + x * s, cy + (y - 60) * s), (cx + (x + 70) * s, cy + (y + 60) * s)], fill=(200, 220, 240, 255), outline=LINE, width=6); d.poly([(cx + (x - 26) * s, cy + (y - 14) * s), (cx + x * s, cy + (y - 60) * s), (cx + (x + 26) * s, cy + (y - 14) * s)], fill=WT)


def alaska(face='tag'):                                      # the star: Alaska with a face (tag: a swinging 2-cent price tag; gold: crown + sparkles)
    d = Draw(1500, 1200); land(d, 760, 640, 1.25); eyes5(d, 760, 700, 0.9, {'tag': 'shocked', 'gold': 'happy', 'laugh': 'wink'}.get(face, face))
    if face in ('tag', 'laugh'):
        d.stroke([(1100, 560), (1200, 360)], LINE, 8); d.poly([(1120, 360), (1420, 300), (1460, 520), (1160, 580)], fill=AMB, outline=LINE, width=12); d.dot(1170, 380, 16, WT)
        d.text(1300, 400, '2', 130, LINE); d.text(1300, 490, 'CENTS', 62, LINE)
    if face == 'gold':
        d.poly([(560, 280), (600, 140), (680, 230), (760, 110), (840, 230), (920, 140), (960, 280)], fill=GOLDA, outline=LINE, width=12); [d.text(x, y, '*', 130, (255, 240, 120, 255), stroke=6, stroke_fill=LINE) for x, y in ((140, 300), (1380, 300), (1300, 1050))]
    return d.out()


def check():                                                 # the 1867 payment: a big check, $7.2 MILLION, to Russia
    d = Draw(1500, 900); d.rrect(60, 100, 1440, 820, 30, fill=(230, 250, 236, 255), outline=LINE, width=14); d.rrect(100, 140, 1400, 260, 20, fill=EMER); d.text(750, 200, 'PAY TO: RUSSIA', 80, WT)
    d.text(750, 420, '$7.2 MILLION', 170, EMER, stroke=6, stroke_fill=LINE); d.text(400, 600, '1867', 100, LINE); d.stroke([(800, 650), (1300, 650)], LINE, 8); d.stroke(bez((820, 640), (900, 560), (1000, 700), (1200, 600)), (40, 60, 140, 255), 8)
    eyes(d, 1250, 470, 0.35, 'happy'); return d.out()


def paper(face='folly'):                                     # the mocking newspaper: SEWARD'S FOLLY! (icebox: SEWARD'S ICEBOX!)
    d = Draw(1200, 1400); d.rrect(80, 60, 1120, 1340, 20, fill=(250, 246, 232, 255), outline=LINE, width=14); d.text(600, 160, 'THE DAILY NEWS', 90, LINE); d.stroke([(120, 230), (1080, 230)], LINE, 8)
    d.text(600, 360, "SEWARD'S", 130, RUS, stroke=5, stroke_fill=LINE); d.text(600, 510, 'ICEBOX!' if face == 'icebox' else 'FOLLY!', 150, RUS, stroke=5, stroke_fill=LINE)
    d.rrect(200, 620, 1000, 1000, 20, fill=ICE, outline=LINE, width=10); land(d, 600, 820, 0.55)
    for x in range(140, 1080, 40):
        for y in range(1060, 1290, 40): d.dot(x, y, 8, (200, 190, 170, 255))
    eyes5(d, 980, 160, 0.3, 'wink'); return d.out()


def icebox(face='default'):                                  # Seward's Icebox: an 1860s wooden ice chest with a face (open: snow + tiny Alaska; treasure: gold overflowing)
    d = Draw(1300, 1300); d.rrect(200, 460, 1100, 1240, 40, fill=(170, 110, 60, 255), outline=LINE, width=16); [d.stroke([(220, y), (1080, y)], (140, 88, 46, 255), 8) for y in range(560, 1240, 100)]
    for x in (260, 980): d.rrect(x - 30, 600, x + 30, 760, 10, fill=(200, 200, 210, 255), outline=LINE, width=8)
    if face == 'treasure':
        d.poly([(200, 470), (1100, 470), (1060, 160), (240, 160)], fill=(190, 120, 60, 255), outline=LINE, width=14); d.rect(200, 440, 1100, 500, GOLDA)
        r = np.random.RandomState(2); [d.dot(r.randint(260, 1040), r.randint(380, 520), 44, (GOLDA, (255, 220, 90, 255))[k % 2]) for k in range(26)]; [d.ellipse(x, 440, 44, 44, outline=LINE, width=6) for x in range(300, 1040, 120)]
        [d.text(x, y, '*', 140, (255, 240, 120, 255), stroke=6, stroke_fill=LINE) for x, y in ((140, 220), (1180, 260), (650, 120))]
    elif face == 'open':
        d.poly([(200, 470), (1100, 470), (1140, 120), (160, 120)], fill=(190, 130, 70, 255), outline=LINE, width=14); d.rect(220, 380, 1080, 470, ICE); land(d, 650, 420, 0.4)
        [d.dot(x, 120 + (x * 7) % 140, 16, WT) for x in range(220, 1100, 70)]
    else: d.rrect(160, 360, 1140, 480, 30, fill=(190, 130, 70, 255), outline=LINE, width=14); d.rrect(560, 400, 740, 450, 20, fill=(200, 200, 210, 255), outline=LINE, width=8)
    eyes5(d, 650, 900, 0.8, {'treasure': 'happy', 'open': 'shocked'}.get(face, 'sad')); return d.out()


def bears():                                                 # cute polar bears on an ice floe, waving
    d = Draw(1600, 1000); d.ellipse(800, 860, 720, 120, fill=ICE, outline=LINE, width=12)
    for x, s in ((520, 1.0), (1080, 0.8)):
        d.ellipse(x, 640, 200 * s, 170 * s, fill=SNOW, outline=LINE, width=12); d.dot(x, 420 * (1 if s == 1 else 1.08), 130 * s, SNOW); d.ellipse(x, 420 * (1 if s == 1 else 1.08), 130 * s, 130 * s, outline=LINE, width=12)
        yy = 420 * (1 if s == 1 else 1.08)
        for sg in (-1, 1): d.dot(x + sg * 95 * s, yy - 100 * s, 40 * s, SNOW); d.ellipse(x + sg * 95 * s, yy - 100 * s, 40 * s, 40 * s, outline=LINE, width=8)
        d.dot(x - 44 * s, yy - 10 * s, 14 * s, LINE); d.dot(x + 44 * s, yy - 10 * s, 14 * s, LINE); d.dot(x, yy + 40 * s, 22 * s, LINE); d.dot(x - 80 * s, yy + 40 * s, 18 * s, (255, 170, 190, 255)); d.dot(x + 80 * s, yy + 40 * s, 18 * s, (255, 170, 190, 255))
        d.ellipse(x + 220 * s, 520, 50 * s, 70 * s, fill=SNOW, outline=LINE, width=10)
    return d.out()


def compare(face='default'):                                 # map compare: Alaska outline swallowing two Texas shapes
    d = Draw(1600, 1100); d.rrect(40, 40, 1560, 1060, 30, fill=PARCH, outline=(150, 100, 50, 255), width=14); land(d, 800, 560, 1.2, col=(200, 235, 255, 255), rim=ICE)
    tx = [(-120, -120), (40, -120), (40, -40), (160, -20), (180, 60), (60, 180), (0, 220), (-60, 140), (-140, 60), (-160, -20)]
    for k, ox in enumerate((560, 1000) if face == 'x2' else (800,)): d.poly([(ox + x * 1.3, 560 + y * 1.3) for x, y in tx], fill=(ORGA[0], ORGA[1], ORGA[2], 230), outline=LINE, width=10)
    if face == 'x2': d.text(800, 160, '2X TEXAS!', 120, RUS, stroke=6, stroke_fill=LINE)
    else: d.text(800, 160, 'TEXAS', 110, ORGA, stroke=6, stroke_fill=LINE)
    return d.out()


def goldpan():                                               # a gold pan full of nuggets, a pickaxe, sparkles
    d = Draw(1500, 1000); d.ellipse(750, 640, 600, 260, fill=(120, 120, 130, 255), outline=LINE, width=14); d.ellipse(750, 610, 520, 200, fill=(80, 150, 190, 255))
    r = np.random.RandomState(4); [d.dot(r.randint(380, 1120), r.randint(520, 720), r.randint(30, 60), (GOLDA, (255, 220, 90, 255), (230, 170, 30, 255))[k % 3]) for k in range(22)]
    d.stroke([(1150, 220), (1380, 820)], (150, 100, 60, 255), 30); d.poly([(1000, 260), (1300, 140), (1340, 220), (1060, 300)], fill=(190, 196, 210, 255), outline=LINE, width=10)
    [d.text(x, y, '*', 120, (255, 240, 120, 255), stroke=5, stroke_fill=LINE) for x, y in ((300, 320), (800, 280), (1200, 900))]; eyes(d, 750, 640, 0.5, 'happy'); return d.out()


def derrick(face='default'):                                 # a cute oil derrick (gush: black oil fountain)
    d = Draw(1300, 1400); d.poly([(400, 1360), (600, 300), (700, 300), (900, 1360)], outline=LINE, width=16); [d.stroke([(420 + k * 30, 1300 - k * 160), (880 - k * 30, 1300 - k * 160)], LINE, 10) for k in range(6)]
    d.stroke([(450, 1200), (850, 900)], LINE, 8); d.stroke([(850, 1200), (450, 900)], LINE, 8); d.rrect(470, 1180, 830, 1360, 30, fill=ORGA, outline=LINE, width=12); eyes(d, 650, 1270, 0.4, 'happy' if face == 'gush' else 'shocked')
    if face == 'gush':
        d.poly([(600, 300), (700, 300), (760, 80), (660, 20), (540, 80)], fill=OILB); [d.dot(650 + 280 * math.cos(a), 160 + 160 * math.sin(a) + abs(math.cos(a)) * 120, 46, OILB) for a in np.linspace(3.4, 6.0, 7)]
        [d.ellipse(650 + 300 * math.cos(a), 200 + 200 * math.sin(a) + 140, 18, 10, fill=(255, 255, 255, 160)) for a in np.linspace(3.6, 5.8, 4)]
    return d.out()


def podium():                                                # today: the US with a huge crowned Alaska, #1 LARGEST STATE
    d = Draw(1600, 1200); d.rrect(60, 760, 1540, 1180, 30, fill=GOLDA, outline=LINE, width=14); d.text(800, 970, '#1 LARGEST STATE', 110, LINE)
    us = [(-300, -120), (260, -140), (320, -40), (300, 80), (140, 130), (60, 220), (-60, 140), (-280, 100), (-330, -20)]
    d.poly([(1180 + x * 0.9, 470 + y * 0.9) for x, y in us], fill=(255, 200, 150, 255), outline=LINE, width=10); land(d, 520, 440, 0.95)
    d.poly([(360, 150), (400, 40), (470, 110), (530, 10), (590, 110), (660, 40), (700, 150)], fill=GOLDA, outline=LINE, width=10); eyes(d, 520, 480, 0.6, 'happy'); return d.out()


def scale(face='even'):                                      # balance scale: a little $7.2M bag vs gold + oil (tip: the treasure side drops)
    d = Draw(1500, 1200); d.stroke([(750, 280), (750, 1080)], (150, 100, 60, 255), 30); d.rrect(560, 1060, 940, 1160, 30, fill=(150, 100, 60, 255), outline=LINE, width=10); d.dot(750, 270, 40, GOLDA)
    a = 0.0 if face == 'even' else -0.22; L_, R_ = (750 - 520 * math.cos(a), 300 - 520 * math.sin(a)), (750 + 520 * math.cos(a), 300 + 520 * math.sin(a))
    d.stroke([L_, R_], LINE, 22)
    for (x, y), side in ((L_, 'L'), (R_, 'R')):
        d.stroke([(x, y), (x - 140, y + 260)], LINE, 6); d.stroke([(x, y), (x + 140, y + 260)], LINE, 6); d.chord(x, y + 260, 200, 70, 0, 180, fill=(200, 200, 210, 255), outline=LINE, width=10)
        if side == 'L': d.dot(x, y + 210, 70, (90, 160, 90, 255)); d.ellipse(x, y + 210, 70, 70, outline=LINE, width=8); d.text(x, y + 214, '$', 80, WT)
        else: [d.dot(x + dx, y + 220 - dy, 40, GOLDA) for dx, dy in ((-90, 0), (0, 0), (90, 0), (-45, 60), (45, 60))]; d.rrect(x + 90, y + 60, x + 170, y + 230, 20, fill=OILB, outline=LINE, width=8)
    eyes(d, 750, 900, 0.5, 'happy' if face == 'tip' else 'shocked'); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def aurora(path):                                            # teal-violet aurora over snowy peaks (bright night)
    im = M.sky((40, 60, 140), (90, 200, 200), 1.0); d = Draw(W2, H2); M.stars(d, 50, 500, 7)
    for k, c in enumerate(((80, 255, 180, 120), (160, 120, 255, 110), (100, 220, 255, 110))): d.stroke(bez((0, 200 + k * 60), (700, 40 + k * 50), (1500, 420 - k * 40), (W2, 160 + k * 60)), c, 60)
    for x, h in ((0, 360), (380, 480), (820, 300), (1300, 520), (1800, 380), (2200, 460)): d.poly([(x - 260, 940), (x, 940 - h), (x + 260, 940)], fill=(220, 236, 255, 255)); d.poly([(x - 80, 940 - h * 0.7), (x, 940 - h), (x + 80, 940 - h * 0.7)], fill=WT)
    fl(d, (200, 220, 240, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 260, 700, (120, 255, 200, 50), 80); im.convert('RGB').save(path)


def treaty(path):                                            # emerald-gold 1867 treaty room: drapes, gold frames, chandelier glow
    im = M.sky((20, 110, 90), (90, 180, 150), 1.0); d = Draw(W2, H2)
    for x in (120, 2140): d.rrect(x, 0, x + 140, 900, 60, fill=(150, 30, 50, 255), outline=LINE, width=6)
    for x in (500, 1700): d.rrect(x, 200, x + 260, 540, 10, fill=(250, 230, 190, 255), outline=GOLDA, width=18)
    d.stroke([(1200, 0), (1200, 120)], GOLDA, 8); [d.dot(1200 + 160 * math.cos(a), 160 + 40 * math.sin(a), 22, (255, 240, 180, 255)) for a in np.linspace(0, 6.28, 8, endpoint=False)]
    fl(d, (120, 70, 50, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 170, 300, (255, 230, 150, 110), 50); im.convert('RGB').save(path)


def newsdusk(path):                                          # lavender-rose dusk street: gas lamps, brick fronts, a newsstand awning
    im = M.sky((150, 110, 200), (255, 170, 180), 1.0); d = Draw(W2, H2)
    for x, h, c in ((0, 560, (170, 90, 80, 255)), (420, 680, (140, 80, 100, 255)), (900, 520, (180, 110, 90, 255)), (1400, 640, (150, 90, 110, 255)), (1900, 560, (170, 100, 90, 255))):
        d.rect(x, 940 - h, x + 460, 940, c); [d.rrect(x + 50 + j * 130, 940 - h + 60 + i * 150, x + 130 + j * 130, 940 - h + 160 + i * 150, 10, fill=(255, 220, 150, 255)) for i in range(h // 220) for j in range(3)]
    for x in (700, 1750): d.stroke([(x, 940), (x, 540)], LINE, 14); d.dot(x, 520, 36, (255, 230, 160, 255))
    fl(d, (130, 110, 130, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 520, 140, (255, 220, 150, 120), 40) for x in (700, 1750)]; im.convert('RGB').save(path)


def icehouse(path):                                          # frosty cyan ice house: stacked ice blocks, sawdust, icicles
    im = M.sky((120, 210, 240), (220, 245, 255), 1.0); d = Draw(W2, H2)
    for row in range(4):
        for k in range(12): x, y = k * 210 + (row % 2) * 100, 940 - (row + 1) * 150; d.rrect(x, y, x + 200, y + 140, 20, fill=(200, 240, 255, 220), outline=(120, 190, 230, 255), width=6)
    [d.poly([(x, 0), (x + 30, 0), (x + 15, 90 + (x % 5) * 20)], fill=WT) for x in range(0, W2, 70)]
    fl(d, (190, 170, 140, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def tundra(path):                                            # pale-blue + pink dawn frozen wasteland: snow drifts, low sun
    im = M.sky((150, 200, 245), (255, 200, 210), 1.0); d = Draw(W2, H2); d.dot(1700, 760, 140, (255, 230, 220, 255))
    for k in range(4): d.chord(300 + k * 620, 940, 460, 120 + k * 20, 180, 360, fill=(240, 246, 255, 255))
    r = np.random.RandomState(4); [d.dot(r.randint(0, W2), r.randint(0, 800), 6, WT) for _ in range(60)]
    fl(d, (235, 240, 252, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 760, 300, (255, 220, 220, 100), 60); im.convert('RGB').save(path)


def maptable(path):                                          # parchment-orange map table: compass rose, rolled maps, brass lamp
    im = M.sky((255, 170, 90), (255, 230, 180), 1.0); d = Draw(W2, H2)
    d.dot(400, 300, 170, PARCH); d.ellipse(400, 300, 170, 170, outline=(150, 100, 50, 255), width=10); [d.poly([(400, 300 - 160), (430, 300), (400, 300 + 160), (370, 300)], fill=(150, 100, 50, 255)) for _ in (0,)]
    for x in (1800, 2050): d.rrect(x, 200, x + 90, 700, 40, fill=PARCH, outline=(150, 100, 50, 255), width=8)
    fl(d, (190, 120, 70, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def canyon(path):                                            # golden-hour gold-rush canyon: snow peaks, river, pine trees
    im = M.sky((255, 170, 80), (255, 230, 150), 1.0); d = Draw(W2, H2)
    for x, h in ((200, 500), (800, 640), (1500, 560), (2200, 600)): d.poly([(x - 420, 940), (x, 940 - h), (x + 420, 940)], fill=(150, 110, 120, 255)); d.poly([(x - 110, 940 - h * 0.72), (x, 940 - h), (x + 110, 940 - h * 0.72)], fill=WT)
    d.poly([(900, 940), (1100, 700), (1300, 700), (1600, 940)], fill=(90, 170, 210, 255))
    for x in range(60, W2, 240): d.poly([(x - 60, 940), (x, 760), (x + 60, 940)], fill=(40, 110, 80, 255))
    fl(d, (170, 130, 90, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 500, (255, 220, 140, 80), 60); im.convert('RGB').save(path)


def oilfield(path):                                          # deep-teal night oil field: far derricks, an orange flare glow, stars
    im = M.sky((30, 90, 110), (80, 170, 170), 1.0); d = Draw(W2, H2); M.stars(d, 30, 400, 8)
    for x in (300, 900, 1800, 2200): d.poly([(x - 60, 940), (x, 560), (x + 60, 940)], outline=(20, 50, 60, 255), width=10)
    d.stroke([(1400, 940), (1400, 640)], (40, 60, 70, 255), 16); d.poly([(1370, 640), (1400, 520), (1430, 640)], fill=ORGA)
    fl(d, (60, 90, 90, 255)); im.alpha_composite(d.out()); CE.glow(im, 1400, 580, 260, (255, 160, 60, 140), 50); im.convert('RGB').save(path)


def sunrise(path):                                           # pink-gold sunrise: big sun, rays, confetti
    im = M.sky((255, 150, 180), (255, 220, 130), 1.0); d = Draw(W2, H2); d.dot(1200, 780, 260, (255, 240, 170, 255))
    [d.stroke([(1200, 780), (1200 + 1400 * math.cos(a), 780 - 1400 * math.sin(a))], (255, 255, 220, 90), 50) for a in np.linspace(0.15, 2.99, 12)]
    r = np.random.RandomState(6); [d.rrect(x, y, x + 30, y + 16, 5, fill=(AMB, PINKA, ICE, VIOA)[k % 4]) for k, (x, y) in enumerate(zip(r.randint(0, W2, 40), r.randint(0, 700, 40)))]
    fl(d, (220, 150, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 780, 500, (255, 240, 180, 90), 60); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast6(('seward', 'envoy', 'critic', 'miner'), faces=('happy', 'shocked'))
    sk = lambda lines: stopper(lines, face=(255, 200, 40, 255), side=(170, 100, 0, 255), plate=(30, 60, 110, 255), rim=(120, 255, 200, 255), h=470)
    base_ = sk(['PRICE PER ACRE:', '2 CENTS?!'])
    stop = {'s0': scratch(base_, 0.0), 's1': scratch(base_, 0.35), 's2': scratch(base_, 0.7), 'default': base_, 'esc': sk(['WHOLE LAND:', '$7.2 MILLION']), 'wait': sk(['GENIUS OR FOLLY?', 'WAIT FOR IT...'])}
    multi = dict(stop=stop, alaska={'default': alaska('tag'), 'gold': alaska('gold'), 'laugh': alaska('laugh')}, check={'default': check()}, paper={'default': paper(), 'icebox': paper('icebox')},
                 icebox={'default': icebox(), 'open': icebox('open'), 'treasure': icebox('treasure')}, bears={'default': bears()}, compare={'default': compare(), 'x2': compare('x2')}, pan={'default': goldpan()},
                 derrick={'default': derrick(), 'gush': derrick('gush')}, podium={'default': podium()}, scale={'default': scale(), 'tip': scale('tip')})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(waste=stamp('FROZEN WASTELAND', 920, (60, 120, 200, 255), 104, -3), bearc=stamp('FIT ONLY FOR POLAR BEARS', 1000, VIOA, 90, 3), goldc=M.bigneon('GOLD IN THE', 'FROZEN GROUND!', 860, YEL, (255, 220, 120, 255)),
                 oilc=stamp('LATER, OIL!', 700, OILB, 130, -3), treas=M.bigneon('TREASURE', 'CHEST!', 700, YEL, (120, 230, 255, 255)), iceboxc=stamp("SEWARD'S ICEBOX", 900, (40, 150, 200, 255), 106, 3),
                 bigger=P_('MORE THAN', 'TWICE TEXAS', ORGA, 880, 110, 130, YEL), laughc=stamp('THE CRITICS LAUGHED...', 960, RUS, 94, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    M.sandtex(T('snowfl.jpg'), (226, 236, 250), (212, 222, 238)); CE.tiles(T('treatyfl.jpg'), (140, 90, 60), (126, 80, 54)); CE.tiles(T('cobfl.jpg'), (140, 120, 140), (126, 108, 126)); CE.tiles(T('icefl.jpg'), (200, 180, 150), (186, 166, 136))
    M.sandtex(T('tundrafl.jpg'), (236, 242, 252), (224, 232, 246)); CE.tiles(T('mapfl.jpg'), (200, 130, 80), (186, 120, 72)); M.sandtex(T('canfl.jpg'), (180, 140, 100), (166, 126, 90)); M.sandtex(T('oilfl.jpg'), (70, 100, 100), (60, 88, 88))
    CE.tiles(T('sunfl.jpg'), (230, 160, 150), (216, 148, 138)); B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (220, 230, 245), (206, 216, 232))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(aurora=aurora, treaty=treaty, newsdusk=newsdusk, icehouse=icehouse, tundra=tundra, maptable=maptable, canyon=canyon, oilfield=oilfield, sunrise=sunrise)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
