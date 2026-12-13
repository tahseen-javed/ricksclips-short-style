#!/usr/bin/env python3
"""Assets for video 51: Operation Mincemeat (1943: a dead man with a fake name fools the whole German army; the Allies want to invade Sicily,
Hitler is waiting there; two British officers invent a hero, Major William Martin; love letters, theater tickets, secret plans chained to
his wrist; a submarine drops him into the sea near Spain; the Germans believe every word and move their tanks away from Sicily; the Allies
land, the invasion succeeds; he never lived; one poor stranger saved thousands of lives). Dark topic kept cute: the dead man is a smiling
ghost with a halo, no body. World (new palette): teal-black night map room with a red lamp (hook + loop), turquoise Sicily coast with lemon
hills, bottle-green London office in the rain, warm mahogany desk, deep-blue underwater, pink-orange Spanish dawn beach, sunny landing beach,
violet dusk hill with stars. Accent lime #a6ff2e. Cast (new): the navy officer (side part, garrison cap, navy suit), the RAF officer
(quiff, specs, moustache, aviator cap, blue tweed). Hero = the ghost of Major Martin with a chained briefcase.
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
LIME, NAVY, GRY, DGR, BLK, MAN, RED, GOLD, SEA, PINK = (166, 255, 46, 255), (30, 40, 80, 255), (130, 136, 140, 255), (90, 96, 100, 255), (34, 32, 44, 255), (226, 196, 140, 255), (220, 50, 60, 255), (240, 196, 70, 255), (40, 170, 190, 255), (255, 120, 170, 255)
LA.NEW.update({
    'montagu': dict(sk=0, style='part', hair=(50, 40, 35, 255), suit=NAVY, shade=(20, 30, 64, 255), body='suit', acc=LIME, tie=LIME, xhat='garrison', hatc=NAVY, band=LIME),
    'cholm': dict(sk=1, style='quiff', hair=(170, 110, 60, 255), suit=(90, 110, 150, 255), shade=(70, 90, 130, 255), body='tweed', acc=GOLD, add=('stache', 'specs'), stachec=(170, 110, 60, 255), xhat='aviator', hatc=(110, 80, 50, 255), band=BLK),
})


def heart(d, x, y, r, col):                                  # a little doodle heart
    d.dot(x - r * 0.5, y - r * 0.2, r * 0.6, col); d.dot(x + r * 0.5, y - r * 0.2, r * 0.6, col); d.poly([(x - r * 1.05, y), (x + r * 1.05, y), (x, y + r * 1.2)], fill=col)


def brief(d, cx, cy, s, label=True):                         # a brown briefcase with a steel chain and cuff
    d.rrect(cx - 260 * s, cy - 160 * s, cx + 260 * s, cy + 180 * s, 30 * s, fill=(130, 80, 40, 255), outline=LINE, width=int(12 * s) + 2); d.rrect(cx - 80 * s, cy - 230 * s, cx + 80 * s, cy - 150 * s, 20 * s, outline=LINE, width=int(18 * s) + 2)
    d.rect(cx - 260 * s, cy - 20 * s, cx + 260 * s, cy + 6 * s, (100, 60, 30, 255)); d.dot(cx, cy - 6 * s, 26 * s, GOLD)
    for k in range(5): d.ellipse(cx - 300 * s - k * 46 * s, cy - 120 * s - k * 40 * s, 26 * s, 16 * s, outline=GRY, width=int(10 * s) + 2)
    if label: d.rrect(cx - 220 * s, cy + 40 * s, cx + 220 * s, cy + 150 * s, 16 * s, fill=RED, outline=LINE, width=int(8 * s) + 2); d.text(cx, cy + 95 * s, 'SECRET', int(80 * s), WT, font=SFONT)


def ttank(d, cx, cy, s, col=GRY, face='happy'):              # a chunky grey toy tank (no insignia) with a little face
    d.rrect(cx - 220 * s, cy - 40 * s, cx + 220 * s, cy + 90 * s, 50 * s, fill=DGR, outline=LINE, width=int(10 * s) + 2); [d.dot(cx + x * s, cy + 30 * s, 28 * s, BLK) for x in (-150, -75, 0, 75, 150)]
    d.rrect(cx - 170 * s, cy - 120 * s, cx + 170 * s, cy - 30 * s, 30 * s, fill=col, outline=LINE, width=int(10 * s) + 2); d.rrect(cx - 90 * s, cy - 190 * s, cx + 90 * s, cy - 110 * s, 30 * s, fill=col, outline=LINE, width=int(10 * s) + 2)
    d.rect(cx + 80 * s, cy - 165 * s, cx + 300 * s, cy - 140 * s, DGR); peyes(d, cx, cy - 75 * s, 0.35 * s, face)


def hero(face='default'):                                    # HOOK: the ghost of Major Martin with the chained briefcase above a German map table and a confused toy tank
    d = Draw(1600, 1700); d.poly([(60, 1380), (1540, 1380), (1460, 1660), (140, 1660)], fill=(150, 130, 90, 255), outline=LINE, width=14); [d.stroke([(200 + k * 260, 1400), (170 + k * 260, 1640)], (120, 104, 70, 255), 6) for k in range(6)]
    ttank(d, 1200, 1460, 0.6, face='shocked'); d.text(1380, 1180, '?', 220, LIME, font=SFONT, stroke=8, stroke_fill=LINE)
    if face == 'reveal': fburst(d, 760, 600, 700, GOLD, 16, 14); [heart(d, x, y, 60, PINK) for x, y in ((260, 300), (1320, 420), (300, 980))]
    ghost(d, 720, 760, 1.15, 'happy'); brief(d, 1130, 1080, 0.62, label=False); return d.out()


def idcard(face='default'):                                  # MAJOR WILLIAM MARTIN identity card with a ghost photo (fake: a FAKE NAME stamp)
    d = Draw(1700, 1200); d.rrect(100, 120, 1600, 1080, 50, fill=(236, 230, 210, 255), outline=LINE, width=16); d.rect(110, 130, 1590, 280, NAVY); d.text(850, 205, 'IDENTITY CARD', 90, WT, font=SFONT)
    d.rrect(170, 340, 620, 940, 20, fill=(190, 210, 230, 255), outline=LINE, width=10); ghost(d, 395, 760, 0.55, 'happy')
    d.text(1110, 440, 'MAJOR', 120, BLK, font=SFONT); d.text(1110, 620, 'WILLIAM', 130, NAVY, font=SFONT); d.text(1110, 810, 'MARTIN', 150, RED, font=SFONT)
    if face == 'fake': s_ = stamp('FAKE NAME', 1000, RED, 150, -12); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(400 * 3), int(420 * 3)))
    return d.out()


def fooled(face='default'):                                  # fools the whole German army: grey officer caps and toy tanks round a map, dizzy stars and question marks
    d = Draw(1800, 1300); d.poly([(100, 700), (1700, 700), (1600, 1200), (200, 1200)], fill=(170, 150, 100, 255), outline=LINE, width=14); d.ellipse(900, 950, 420, 160, fill=(120, 170, 120, 255), outline=LINE, width=8)
    for x in (420, 900, 1380): ttank(d, x, 880, 0.55, face='shocked'); [star(d, x + dx, 560, 30, GOLD) for dx in (-90, 0, 90)]
    for x in (300, 1500): d.chord(x, 520, 160, 90, 180, 360, fill=(110, 116, 110, 255), outline=LINE, width=10); d.rect(x - 170, 510, x + 170, 550, BLK); d.text(x, 330, '?', 200, LIME, font=SFONT, stroke=8, stroke_fill=LINE)
    return d.out()


def sicily(face='default'):                                  # Sicily: a triangle island on a turquoise sea with a SICILY sign and little Allied boats heading in
    d = Draw(1800, 1300); d.ellipse(900, 800, 860, 380, fill=SEA, outline=LINE, width=12); d.poly([(500, 900), (1300, 760), (980, 520)], fill=(240, 220, 120, 255), outline=LINE, width=14); [d.dot(x, y, 30, (110, 180, 70, 255)) for x, y in ((900, 760), (1000, 700), (1100, 800))]
    d.stroke([(980, 520), (980, 260)], BRN, 18); d.rrect(640, 120, 1320, 330, 30, fill=WT, outline=LINE, width=14); d.text(980, 225, 'SICILY', 150, (30, 110, 140, 255), font=SFONT)
    for x, y in ((300, 1050), (480, 1130), (1500, 1060)): d.poly([(x - 90, y), (x + 90, y), (x + 60, y + 50), (x - 60, y + 50)], fill=WT, outline=LINE, width=8); d.poly([(x, y - 110), (x, y), (x + 70, y - 30)], fill=LIME, outline=LINE, width=6)
    return d.out()


def tanks(face='default'):                                   # Hitler is waiting there: a row of grey toy tanks parked on the beach, a big exclamation
    d = Draw(1800, 1100); [ttank(d, x, 760, 0.75, face='happy') for x in (330, 900, 1470)]; d.text(900, 300, '!', 300, RED, font=SFONT, stroke=10, stroke_fill=LINE)
    [d.ellipse(x, 1000, 160, 30, fill=(230, 210, 150, 255)) for x in (330, 900, 1470)]; return d.out()


def bulb(face='default'):                                    # invent a hero: a big glowing idea bulb over a blank card and a pen
    d = Draw(1500, 1500); fburst(d, 750, 500, 460, GOLD, 12, 12); d.ellipse(750, 480, 260, 280, fill=(255, 240, 140, 255), outline=LINE, width=16); d.rrect(640, 740, 860, 900, 30, fill=GRY, outline=LINE, width=12)
    peyes(d, 750, 480, 0.8, 'happy'); d.rrect(350, 1000, 1150, 1400, 30, fill=WT, outline=LINE, width=12); [d.stroke([(420, y), (1080, y)], (200, 200, 210, 255), 10) for y in (1120, 1220, 1320)]
    d.stroke([(1150, 1000), (1350, 800)], NAVY, 30); return d.out()


def letters(face='default'):                                 # love letters: a ribboned bundle of envelopes with hearts
    d = Draw(1600, 1300)
    for k in range(3): x, y = 400 + k * 80, 360 + k * 90; d.rrect(x, y, x + 900, y + 540, 20, fill=(250, 240, 230, 255), outline=LINE, width=12); d.poly([(x, y), (x + 450, y + 280), (x + 900, y)], fill=(236, 220, 210, 255), outline=LINE, width=10)
    d.rect(860, 360, 940, 1080, PINK); d.dot(900, 700, 90, PINK); [heart(d, x, y, 60, RED) for x, y in ((300, 260), (1350, 300), (1420, 1000))]
    d.rrect(300, 1080, 1300, 1260, 30, fill=RED, outline=LINE, width=12); d.text(800, 1170, 'LOVE LETTERS', 110, WT, font=SFONT); return d.out()


def tickets(face='default'):                                 # theater tickets: two stubs with gold stars and a curtain doodle
    d = Draw(1600, 1200)
    for k, (x, y, r) in enumerate(((200, 120, -6), (480, 360, 5))): d.rrect(x, y, x + 900, y + 420, 30, fill=(GOLD, (255, 140, 120, 255))[k], outline=LINE, width=12); d.stroke([(x + 640, y + 10), (x + 640, y + 410)], LINE, 6); star(d, x + 770, y + 210, 60, WT)
    d.rrect(200, 900, 1400, 1120, 30, fill=NAVY, outline=LINE, width=12); d.text(800, 1010, 'THEATER TICKETS', 110, GOLD, font=SFONT); return d.out()


def case(face='default'):                                    # chain secret plans to his wrist: the briefcase cuffed to the ghost's little hand, PLANS peeking out
    d = Draw(1600, 1300); d.rrect(400, 160, 1200, 420, 20, fill=(230, 236, 250, 255), outline=LINE, width=10); d.text(800, 290, 'SECRET PLANS', 88, NAVY, font=SFONT)
    brief(d, 900, 800, 1.2); d.ellipse(300, 560, 90, 70, fill=(250, 250, 255, 255), outline=LINE, width=12); d.ellipse(300, 560, 110, 90, outline=GRY, width=18); return d.out()


def sub(face='default'):                                     # a cute submarine with round portholes, a periscope and bubbles
    d = Draw(1800, 1100); d.ellipse(900, 640, 720, 250, fill=(60, 80, 110, 255), outline=LINE, width=16); d.rrect(700, 260, 1060, 440, 40, fill=(70, 90, 120, 255), outline=LINE, width=14); d.stroke([(980, 260), (980, 120), (1080, 120)], LINE, 20)
    [d.ellipse(x, 640, 60, 60, fill=(200, 240, 255, 255), outline=LINE, width=10) for x in (500, 900, 1300)]; peyes(d, 900, 640, 0.0001, 'happy') if False else None; peyes(d, 900, 520, 0.5, 'happy')
    d.poly([(180, 640), (60, 500), (60, 780)], fill=(60, 80, 110, 255), outline=LINE, width=12); [d.ellipse(1600 + k * 40, 400 - k * 90, 30 - k * 4, 30 - k * 4, outline=(200, 240, 255, 255), width=8) for k in range(4)]; return d.out()


def spain(face='default'):                                   # near Spain: a beach sign SPAIN and the little ghost bobbing in a life ring
    d = Draw(1700, 1300); d.rect(1180, 500, 1240, 1250, BRN); d.rrect(900, 300, 1560, 560, 30, fill=(250, 200, 80, 255), outline=LINE, width=14); d.text(1230, 430, 'SPAIN', 170, RED, font=SFONT)
    d.ellipse(560, 980, 330, 120, fill=(80, 190, 210, 200)); d.ellipse(560, 960, 260, 90, outline=RED, width=60); ghost(d, 560, 820, 0.45, 'happy'); return d.out()


def believe(face='default'):                                 # the Germans believe every word: the plans pinned up with a giant lime tick
    d = Draw(1500, 1400); d.rrect(200, 150, 1300, 1150, 20, fill=(236, 240, 250, 255), outline=LINE, width=14); [d.stroke([(280, y), (1220, y)], (180, 190, 210, 255), 12) for y in range(300, 1100, 110)]
    d.stroke([(420, 700), (650, 950), (1150, 380)], LINE, 110); d.stroke([(420, 700), (650, 950), (1150, 380)], LIME, 70); d.dot(750, 150, 40, RED)
    d.rrect(300, 1180, 1200, 1360, 30, fill=NAVY, outline=LINE, width=12); d.text(750, 1270, 'EVERY WORD', 120, LIME, font=SFONT); return d.out()


def mapt(face='default'):                                    # the map table: toy tanks on SICILY (moved: rolled off to GREECE, Sicily empty)
    d = Draw(1800, 1300); d.rrect(80, 200, 1720, 1200, 30, fill=(214, 196, 150, 255), outline=LINE, width=16); d.ellipse(900, 700, 760, 420, fill=(120, 170, 200, 255))
    d.poly([(300, 900), (700, 820), (520, 700)], fill=(170, 200, 120, 255), outline=LINE, width=10); d.poly([(1200, 640), (1500, 560), (1460, 820), (1280, 860)], fill=(170, 200, 120, 255), outline=LINE, width=10)
    d.text(500, 1000, 'SICILY', 90, BLK, font=SFONT); d.text(1370, 960, 'GREECE', 90, BLK, font=SFONT)
    if face == 'moved': [ttank(d, x, 600, 0.35, face='happy') for x in (1260, 1420)]; d.stroke([(560, 760), (1180, 620)], LIME, 26); d.poly([(1180, 580), (1250, 615), (1180, 660)], fill=LIME)
    else: [ttank(d, x, 760, 0.35, face='happy') for x in (440, 600)]
    return d.out()


def boats(face='default'):                                   # the Allies land: landing boats with lime flags nosing onto a sunny beach
    d = Draw(1800, 1100); d.rect(80, 760, 1720, 1060, (240, 214, 140, 255)); d.rect(80, 560, 1720, 780, SEA)
    for x in (380, 900, 1420): d.poly([(x - 220, 640), (x + 220, 640), (x + 180, 820), (x - 180, 820)], fill=(120, 140, 110, 255), outline=LINE, width=12); d.stroke([(x, 640), (x, 360)], BRN, 14); d.poly([(x, 360), (x + 170, 410), (x, 460)], fill=LIME, outline=LINE, width=8)
    return d.out()


def win(face='default'):                                     # the invasion succeeds: a big banner with confetti
    d = Draw(1700, 1200); fburst(d, 850, 600, 560, LIME, 14, 14); d.rrect(150, 380, 1550, 820, 50, fill=NAVY, outline=LINE, width=16)
    d.text(850, 510, 'INVASION', 150, WT, font=SFONT); d.text(850, 690, 'SUCCEEDS', 160, LIME, font=SFONT, stroke=6, stroke_fill=LINE)
    r = np.random.RandomState(4); [d.rect(x, y, x + 30, y + 50, c) for x, y, c in [(r.randint(100, 1600), r.randint(60, 1150), (LIME, PINK, GOLD, SEA)[k % 4]) for k in range(40)] if not (150 < x < 1550 and 380 < y < 820)]; return d.out()


def never(face='default'):                                   # he never lived: the ID card torn in two, a tiny halo floating above the gap
    d = Draw(1700, 1300); d.poly([(120, 300), (820, 300), (760, 520), (840, 700), (780, 1000), (120, 1000)], fill=(236, 230, 210, 255), outline=LINE, width=14)
    d.poly([(900, 340), (1580, 360), (1560, 1040), (860, 1020), (920, 720), (850, 540)], fill=(236, 230, 210, 255), outline=LINE, width=14); d.text(470, 650, 'MAJOR', 110, NAVY, font=SFONT); d.text(1220, 700, 'MARTIN', 120, RED, font=SFONT)
    d.ellipse(840, 160, 160, 40, outline=GOLD, width=26); d.rrect(300, 1080, 1400, 1260, 30, fill=NAVY, outline=LINE, width=12); d.text(850, 1170, 'HE NEVER LIVED', 100, WT, font=SFONT); return d.out()


def stranger(face='default'):                                # one poor stranger: a small grave on a starry hill with flowers, the ghost waving kindly
    d = Draw(1600, 1500); d.rrect(900, 700, 1300, 1300, 200, fill=(170, 170, 190, 255), outline=LINE, width=14); d.chord(900 + 200, 900, 200, 200, 180, 360, fill=(170, 170, 190, 255))
    [d.dot(x, 1300, 40, c) for x, c in ((940, PINK), (1020, GOLD), (1180, PINK), (1260, WT))]; ghost(d, 520, 760, 0.8, 'happy'); [star(d, x, y, 30, GOLD) for x, y in ((200, 160), (1400, 220), (1100, 120))]; return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def maproom(path):                                           # teal-black night map room: wall maps, a red-shaded lamp, filing cabinets
    im = M.sky((16, 50, 60), (50, 110, 120), 1.0); d = Draw(W2, H2)
    for x in (200, 1500): d.rrect(x, 200, x + 700, 620, 10, fill=(200, 186, 140, 255), outline=LINE, width=10); d.ellipse(x + 350, 410, 260, 140, fill=(110, 160, 180, 255))
    d.stroke([(1200, 0), (1200, 200)], LINE, 8); d.chord(1200, 240, 140, 70, 180, 360, fill=RED, outline=LINE, width=8); [d.rect(x, 640, x + 200, 900, (60, 70, 70, 255)) for x in (1000, 1240)]
    fl(d, (40, 60, 66, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 320, (255, 150, 130, 120), 60); im.convert('RGB').save(path)


def coast(path):                                             # turquoise Sicily coast: lemon-tree hills, white houses, the sea
    im = M.sky((60, 170, 230), (200, 240, 255), 1.0); d = Draw(W2, H2); d.rect(0, 640, W2, 900, SEA)
    d.poly([(0, 640), (0, 420), (600, 360), (1200, 460), (1800, 380), (W2, 440), (W2, 640)], fill=(150, 190, 90, 255)); [d.dot(x, y, 26, (250, 230, 70, 255)) for x, y in ((300, 500), (700, 440), (1500, 470), (2000, 500))]
    [d.rect(x, 520, x + 90, 600, WT) for x in (900, 1050, 1700)]; fl(d, (230, 210, 150, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def london(path):                                            # bottle-green London office, rain on a tall window, green desk lamps, a portrait frame
    im = M.sky((30, 80, 60), (90, 150, 120), 1.0); d = Draw(W2, H2); d.rrect(900, 120, 1500, 700, 20, fill=(120, 150, 180, 255), outline=(120, 90, 60, 255), width=24)
    [d.stroke([(x, y), (x - 10, y + 50)], (220, 236, 255, 255), 5) for x in range(950, 1460, 60) for y in range(160, 650, 120)]; d.rect(1190, 120, 1210, 700, (120, 90, 60, 255))
    for x in (400, 2000): d.chord(x, 560, 90, 50, 180, 360, fill=(40, 150, 90, 255)); d.stroke([(x, 560), (x, 700)], GOLD, 10)
    fl(d, (70, 60, 50, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 580, 200, (255, 240, 170, 120), 40) for x in (400, 2000)]; im.convert('RGB').save(path)


def desk(path):                                              # warm mahogany study: bookshelves, a coat on a stand, amber lamplight
    im = M.sky((120, 60, 40), (220, 150, 100), 1.0); d = Draw(W2, H2)
    for x in (100, 1700): d.rect(x, 160, x + 600, 900, (90, 50, 36, 255)); [d.rect(x + 20 + k * 28, 200 + j * 170, x + 44 + k * 28, 330 + j * 170, ((150, 40, 40, 255), (40, 90, 60, 255), GOLD)[(k + j) % 3]) for k in range(20) for j in range(4)]
    d.stroke([(1200, 900), (1200, 300)], (70, 40, 30, 255), 14); d.poly([(1080, 330), (1320, 330), (1360, 760), (1040, 760)], fill=NAVY, outline=LINE, width=8); fl(d, (110, 70, 50, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 400, (255, 210, 140, 90), 60); im.convert('RGB').save(path)


def deep(path):                                              # deep-blue underwater: light shafts, kelp, bubbles
    im = M.sky((10, 40, 100), (40, 120, 180), 1.0); d = Draw(W2, H2)
    for x in (300, 900, 1700): d.poly([(x, 0), (x + 160, 0), (x + 420, 900), (x + 260, 900)], fill=(120, 200, 240, 40))
    for x in range(100, W2, 260): d.stroke(bez((x, 900), (x - 60, 700), (x + 60, 550), (x, 420)), (40, 140, 90, 255), 22)
    r = np.random.RandomState(3); [d.ellipse(r.randint(0, W2), r.randint(50, 800), 14, 14, outline=(200, 240, 255, 200), width=5) for _ in range(30)]; fl(d, (40, 80, 120, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def dawn(path):                                              # pink-orange Spanish dawn beach: the sun on the sea, a lighthouse
    im = M.sky((240, 120, 150), (255, 200, 130), 1.0); d = Draw(W2, H2); d.dot(1700, 600, 150, (255, 230, 160, 255)); d.rect(0, 620, W2, 900, (90, 150, 200, 255))
    d.rect(400, 260, 500, 640, WT); [d.rect(400, y, 500, y + 50, RED) for y in (320, 460)]; d.poly([(380, 260), (520, 260), (450, 190)], fill=RED); fl(d, (240, 200, 150, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 600, 320, (255, 230, 160, 120), 60); im.convert('RGB').save(path)


def landing(path):                                           # sunny landing beach: bright sky, gulls, dunes with grass
    im = M.sky((60, 140, 230), (190, 230, 255), 1.0); d = Draw(W2, H2); d.rect(0, 560, W2, 760, SEA); d.poly([(0, 900), (0, 740), (700, 700), (1500, 760), (W2, 700), (W2, 900)], fill=(240, 214, 140, 255))
    [d.stroke([(x, 740), (x + 20, 660)], (110, 170, 80, 255), 8) for x in range(60, W2, 140)]; [d.arc(x, 200, 40, 20, 200, 340, WT, 8) for x in (500, 600, 1800)]; fl(d, (230, 200, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def hill(path):                                              # violet dusk hill: stars, a crescent moon, soft grass
    im = M.sky((70, 40, 120), (200, 120, 170), 1.0); d = Draw(W2, H2); [star(d, x, y, 16, (255, 255, 255, 170)) for x in range(80, W2, 210) for y in (100, 300)]
    d.dot(1900, 200, 90, (255, 240, 200, 255)); d.dot(1940, 180, 80, (90, 56, 130, 255)); d.poly([(0, 900), (0, 640), (800, 560), (1600, 620), (W2, 560), (W2, 900)], fill=(80, 120, 90, 255))
    fl(d, (70, 100, 80, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub_ in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub_), exist_ok=True)
    items = build_cast7(('montagu', 'cholm'), faces=('happy', 'shocked'))
    stop = stops(rip, ['A DEAD MAN', 'FOOLED HITLER?!'], ['FAKE NAME', 'SECRET PLANS!'], ['WHO WAS HE?!', 'WAIT FOR IT'], face=(250, 250, 255, 255), side=(60, 90, 20, 255), plate=(20, 50, 60, 255), rim=LIME, paper=MAN, stampc=RED)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'reveal')}, idcard={'default': idcard(), 'fake': idcard('fake')}, fooled={'default': fooled()}, sicily={'default': sicily()}, tanks={'default': tanks()},
                 bulb={'default': bulb()}, letters={'default': letters()}, tickets={'default': tickets()}, case={'default': case()}, sub={'default': sub()}, spain={'default': spain()}, believe={'default': believe()},
                 mapt={'default': mapt(), 'moved': mapt('moved')}, boats={'default': boats()}, win={'default': win()}, never={'default': never()}, stranger={'default': stranger()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b0', 'b1', 'c2'))]
    cards = dict(offc=stamp('TWO BRITISH OFFICERS', 900, NAVY, 96, -3), alliesc=stamp('THE ALLIES LAND', 820, (40, 120, 60, 255), 110, 3), lifec=stamp('THOUSANDS OF LIVES', 880, (90, 56, 130, 255), 100, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('mapfl.jpg'), (50, 70, 76), (42, 60, 66)); M.sandtex(T('coastfl.jpg'), (226, 206, 150), (212, 192, 136)); B.tex_wood(T('lonfl.jpg')); B.tex_wood(T('deskfl.jpg')); M.sandtex(T('deepfl.jpg'), (60, 100, 130), (50, 88, 118))
    M.sandtex(T('dawnfl.jpg'), (236, 196, 150), (222, 182, 136)); M.sandtex(T('landfl.jpg'), (232, 204, 136), (218, 190, 122)); CE.tiles(T('hillfl.jpg'), (80, 110, 90), (70, 100, 80))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(maproom=maproom, coast=coast, london=london, desk=desk, deep=deep, dawn=dawn, landing=landing, hill=hill)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
