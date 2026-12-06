#!/usr/bin/env python3
"""Assets for video 44: Happy Birthday was once a song you had to pay to sing on screen (the tune came from two sisters in Louisville,
Kentucky, 1893, as the classroom song Good Morning to All; a music company claimed it owned the lyrics; film studios paid fees;
restaurants and sitcoms invented strange birthday songs; a federal judge ruled the claim not valid; the company agreed to pay 14 million
dollars; now it is free). World (new palette): magenta-violet neon party stage (hook + loop), sky-blue + red-brick Louisville schoolhouse,
chalkboard-green classroom, emerald-gold music-company vault office, cool-blue film soundstage, teal-cherry diner, mahogany-gold courtroom.
Accent hot magenta #ff2bd6. Cast (new): Mildred Hill (chestnut bun, glasses, lavender high-collar blouse), Patty Hill (blonde bun, sage
blouse), music-company boss Mr. Grubb (slick black hair, green suit, gold tie), Judge Ida (white curly wig, black robe, glasses).
Hero = a glossy golden music note in a party hat, chained to a PAY TO SING coin meter.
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
MAG, VIOB, GOLDB, CRMB, SKYB, BRICK, CHALK, EMER, STEEL, TEALB, CHER, MAHO, LAVB, SAGEB = (255, 43, 214, 255), (90, 40, 170, 255), (255, 200, 60, 255), (255, 246, 230, 255), (120, 190, 255, 255), (190, 70, 60, 255), (40, 90, 70, 255), (30, 110, 80, 255), (70, 90, 140, 255), (50, 170, 170, 255), (220, 40, 70, 255), (110, 50, 40, 255), (190, 160, 230, 255), (150, 190, 150, 255)
LA.NEW.update({
    'mildred': dict(sk=0, style='flat', hair=(120, 70, 40, 255), suit=LAVB, shade=(166, 138, 206, 255), body='gibson', acc=MAG, skirt=(90, 60, 130, 255), add=('bun', 'specs'), ribbon=MAG),
    'patty': dict(sk=1, style='flat', hair=(240, 200, 110, 255), suit=SAGEB, shade=(128, 166, 128, 255), body='gibson', acc=GOLDB, skirt=(60, 100, 70, 255), add=('bun',), ribbon=(90, 160, 230, 255)),
    'grubb': dict(sk=2, style='slick', hair=(30, 26, 30, 255), suit=EMER, shade=(24, 90, 64, 255), body='suit', acc=GOLDB, tie=GOLDB),
    'ida': dict(sk=1, style='bald', hair=(246, 244, 236, 255), suit=(40, 36, 50, 255), shade=(30, 26, 40, 255), body='robe', acc=WT, xhat='judgewig', add=('specs',)),
})


def note(d, cx, cy, s, col=GOLDB, face='happy', hat=True):   # glossy music note with a face (cy = centre of the note head)
    d.rrect(cx + 120 * s, cy - 620 * s, cx + 190 * s, cy + 20 * s, 30 * s, fill=col, outline=LINE, width=int(12 * s) + 2)
    d.poly([(cx + 170 * s, cy - 620 * s), (cx + 420 * s, cy - 480 * s), (cx + 400 * s, cy - 340 * s), (cx + 180 * s, cy - 460 * s)], fill=col, outline=LINE, width=int(12 * s) + 2)
    d.ellipse(cx, cy, 220 * s, 170 * s, fill=col, outline=LINE, width=int(14 * s) + 2); d.ellipse(cx - 90 * s, cy - 70 * s, 60 * s, 30 * s, fill=(255, 255, 255, 150)); peyes(d, cx, cy - 20 * s, 0.75 * s, face)
    if hat: d.poly([(cx - 150 * s, cy - 130 * s), (cx + 10 * s, cy - 150 * s), (cx - 90 * s, cy - 400 * s)], fill=MAG, outline=LINE, width=int(10 * s) + 2); d.dot(cx - 90 * s, cy - 410 * s, 30 * s, GOLDB); [d.dot(cx + a * s, cy + b * s, 12 * s, WT) for a, b in ((-110, -190), (-70, -260), (-40, -180))]


def hero(face='default'):                                    # HOOK: the birthday song (a golden note) chained to a PAY TO SING coin meter (coin: paying; free: chain broken, confetti)
    d = Draw(1500, 1700)
    if face == 'free': r = np.random.RandomState(3); [d.rrect(x, y, x + 34, y + 18, 6, fill=(MAG, GOLDB, SKYB, (120, 230, 120, 255))[k % 4]) for k, (x, y) in enumerate(zip(r.randint(60, 1400, 40), r.randint(40, 1500, 40)))]
    d.rrect(980, 700, 1340, 1620, 50, fill=(200, 200, 215, 255), outline=LINE, width=16); d.rrect(1020, 760, 1300, 1000, 30, fill=(30, 40, 60, 255), outline=LINE, width=10)
    d.text(1160, 840, 'PAY TO', 70, MAG if face != 'free' else (120, 230, 120, 255), font=SFONT); d.text(1160, 930, 'SING', 80, MAG if face != 'free' else (120, 230, 120, 255), font=SFONT)
    d.rrect(1130, 1060, 1190, 1180, 20, fill=LINE); d.dot(1160, 1360, 70, CHER); d.ellipse(1160, 1360, 70, 70, outline=LINE, width=10); d.text(1160, 1360, '$', 80, WT, font=SFONT)
    if face == 'coin': d.dot(1160, 1100, 56, GOLDB); d.ellipse(1160, 1100, 56, 56, outline=LINE, width=10); [d.stroke([(1160 + a, 1060), (1160 + a, 1110)], (255, 255, 255, 255), 8) for a in (-90, 90)]
    if face != 'free': [d.ellipse(560 + k * 70, 1100 + (k % 2) * 10, 40, 26, outline=(120, 120, 140, 255), width=14) for k in range(7)]
    else: [d.ellipse(x, y, 40, 26, outline=(120, 120, 140, 255), width=14) for x, y in ((640, 1180), (1000, 1240), (720, 1300))]; fburst(d, 520, 900, 300, GOLDB, 14, 14)
    note(d, 470, 1150, 1.15, face='shocked' if face == 'default' else 'happy')
    if face in ('coin', 'free'): [d.text(x, y, t, 90, MAG, font=SFONT, stroke=4, stroke_fill=LINE) for x, y, t in ((200, 380, '$'), (880, 300, '!'))]
    return d.out()


def screen(face='film'):                                     # on screen: a cinema screen with a birthday cake film + padlock (sitcom: a TV family singing a strange song)
    d = Draw(1700, 1300)
    if face == 'film':
        [d.rect(x, 60, x + 80, 1100, ((150, 30, 60, 255), (120, 20, 50, 255))[k % 2]) for k, x in enumerate(list(range(40, 280, 80)) + list(range(1420, 1660, 80)))]; d.rrect(300, 120, 1400, 940, 20, fill=(240, 240, 255, 255), outline=LINE, width=14)
        d.rrect(620, 520, 1080, 820, 40, fill=(255, 180, 200, 255), outline=LINE, width=12); [d.rect(x, 420, x + 24, 520, GOLDB) for x in (700, 840, 980)]; [d.dot(x + 12, 400, 16, (255, 140, 40, 255)) for x in (700, 840, 980)]
        d.rrect(1160, 600, 1340, 780, 30, fill=GOLDB, outline=LINE, width=12); d.arc(1250, 600, 60, 80, 180, 360, LINE, 22)
    else:
        d.rrect(220, 160, 1480, 1060, 80, fill=(150, 100, 60, 255), outline=LINE, width=16); d.rrect(300, 230, 1260, 990, 60, fill=(160, 220, 230, 255), outline=LINE, width=12)
        for k in range(3): mini(d, 480 + k * 240, 600, 1.4, (MAG, TEALB, GOLDB)[k], ((90, 60, 40, 255), (240, 200, 110, 255), (40, 30, 30, 255))[k], face='laugh')
        [d.text(x, y, '?', 90, VIOB, font=SFONT) for x, y in ((420, 330), (760, 300), (1100, 340))]; [d.dot(1370, y, 40, (60, 60, 70, 255)) for y in (400, 560)]
    return d.out()


def sheet(face='default'):                                   # 1893 sheet music, notes dancing off the page (slam: burst + big 1893)
    d = Draw(1300, 1500)
    if face == 'slam': fburst(d, 650, 700, 560, GOLDB, 16, 20)
    d.poly([(200, 160), (1100, 120), (1140, 1380), (160, 1420)], fill=CRMB, outline=LINE, width=14); [[d.stroke([(240, y + j * 30), (1080, y + j * 30 - 10)], (150, 140, 170, 255), 5) for j in range(5)] for y in (480, 800)]
    [note(d, x, y, 0.22, VIOB, hat=False) for x, y in ((380, 620), (620, 560), (860, 650), (450, 930), (780, 900))]; d.text(650, 300, '1893', 230 if face == 'slam' else 190, MAG, font=SFONT, stroke=8, stroke_fill=LINE)
    peyes(d, 650, 1200, 0.5, 'happy'); return d.out()


def lsign(face='default'):                                   # Louisville, Kentucky signpost with a little horse and a bluegrass tuft
    d = Draw(1500, 1300); d.rrect(700, 500, 780, 1280, 20, fill=(150, 100, 60, 255), outline=LINE, width=10)
    d.rrect(120, 180, 1380, 560, 40, fill=CRMB, outline=LINE, width=16); d.text(750, 300, 'LOUISVILLE', 150, BRICK, font=SFONT, stroke=5, stroke_fill=LINE); d.text(750, 460, 'KENTUCKY', 110, SKYB, font=SFONT, stroke=5, stroke_fill=LINE)
    [d.stroke([(x, 1280), (x + 20, 1180)], (60, 140, 220, 255), 14) for x in range(560, 960, 40)]; return d.out()


def board(face='default'):                                   # classroom chalkboard: GOOD MORNING TO ALL (write: the chalk words appear + notes), kids at desks
    d = Draw(1800, 1300); d.rrect(100, 80, 1700, 860, 20, fill=CHALK, outline=(150, 100, 60, 255), width=30)
    if face == 'write': d.text(900, 300, 'GOOD MORNING', 170, (240, 246, 240, 255), font=SFONT); d.text(900, 520, 'TO ALL', 170, (250, 230, 120, 255), font=SFONT); [note(d, x, 740, 0.16, (240, 246, 240, 255), hat=False) for x in (380, 1360)]
    for k in range(4): x = 300 + k * 400; mini(d, x, 960, 1.2, (MAG, SKYB, GOLDB, (120, 200, 120, 255))[k], ((90, 60, 40, 255), (240, 200, 110, 255), (40, 30, 30, 255), (200, 100, 60, 255))[k], face='laugh' if face == 'write' else 'happy'); d.rrect(x - 120, 1130, x + 120, 1200, 16, fill=(150, 100, 60, 255), outline=LINE, width=8)
    return d.out()


def safe(face='default'):                                    # the music company's vault (owned: OWNED stamp on the lyrics sheet; lock: chained + padlock)
    d = Draw(1400, 1500); d.rrect(160, 200, 1240, 1400, 60, fill=(80, 90, 100, 255), outline=LINE, width=18); d.rrect(240, 280, 1160, 1320, 40, fill=(50, 56, 66, 255), outline=LINE, width=12)
    d.rrect(420, 420, 980, 1160, 20, fill=CRMB, outline=LINE, width=12); d.text(700, 540, 'BIRTHDAY', 90, VIOB, font=SFONT); d.text(700, 650, 'LYRICS', 90, VIOB, font=SFONT); [d.stroke([(480, y), (920, y)], (170, 160, 190, 255), 8) for y in range(760, 1100, 60)]
    if face == 'owned': s_ = stamp('OWNED', 620, CHER, 130, -10); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(390 * 3), int(800 * 3)))
    if face == 'lock': d.stroke([(240, 300), (1160, 1300)], (150, 150, 170, 255), 34); d.stroke([(1160, 300), (240, 1300)], (150, 150, 170, 255), 34); d.rrect(580, 760, 820, 980, 30, fill=GOLDB, outline=LINE, width=12); d.arc(700, 760, 80, 100, 180, 360, LINE, 26)
    d.dot(1100, 800, 60, GOLDB); d.ellipse(1100, 800, 60, 60, outline=LINE, width=10); return d.out()


def fees(face='default'):                                    # film studios paid fees: a clapperboard + a FEES jar (paid: coins pour in)
    d = Draw(1600, 1300); d.rrect(100, 500, 700, 1000, 20, fill=(40, 40, 50, 255), outline=LINE, width=14); d.poly([(100, 380), (700, 300), (720, 440), (110, 500)], fill=WT, outline=LINE, width=12)
    [d.poly([(160 + k * 120, 370 - k * 16), (220 + k * 120, 362 - k * 16), (240 + k * 120, 470 - k * 16), (180 + k * 120, 478 - k * 16)], fill=LINE) for k in range(5)]; d.text(400, 760, 'TAKE 1', 90, WT, font=SFONT)
    d.rrect(900, 400, 1460, 1180, 90, fill=(200, 240, 255, 180), outline=LINE, width=14); d.rrect(960, 330, 1400, 420, 20, fill=(150, 100, 60, 255), outline=LINE, width=12); d.text(1180, 640, 'FEES', 120, MAG, font=SFONT, stroke=4, stroke_fill=WT)
    n = 12 if face == 'paid' else 4; [d.dot(1000 + (k % 5) * 90, 1110 - (k // 5) * 60, 40, GOLDB) for k in range(n)]
    if face == 'paid': [d.dot(1180 + a, 200 + b, 40, GOLDB) for a, b in ((-60, 0), (40, -90), (90, 40))]; [d.ellipse(1180 + a, 200 + b, 40, 40, outline=LINE, width=8) for a, b in ((-60, 0), (40, -90), (90, 40))]
    peyes(d, 1180, 900, 0.5, 'shocked' if face == 'paid' else 'happy'); return d.out()


def waiters(face='default'):                                 # restaurants invent strange birthday songs: waiters with a kazoo, tambourine and a ??? song
    d = Draw(1800, 1200)
    for k in range(3):
        x = 360 + k * 540; mini(d, x, 560, 2.0, (CHER, TEALB, (250, 200, 60, 255))[k], ((40, 30, 30, 255), (200, 100, 60, 255), (240, 200, 110, 255))[k], face='laugh' if face == 'sing' else 'happy')
        d.poly([(x - 60, 440), (x + 60, 440), (x, 260)], fill=(MAG, GOLDB, SKYB)[k], outline=LINE, width=8)
    d.rrect(560, 800, 700, 840, 14, fill=(255, 200, 60, 255), outline=LINE, width=6); d.ellipse(1060, 820, 70, 70, fill=GOLDB, outline=LINE, width=8)
    if face == 'sing': [note(d, x, y, 0.16, (MAG, VIOB)[k % 2], hat=False) for k, (x, y) in enumerate(((240, 220), (700, 160), (1180, 200), (1560, 260)))]; [d.text(x, y, '?', 110, VIOB, font=SFONT, stroke=4, stroke_fill=WT) for x, y in ((460, 120), (1400, 120))]
    return d.out()


def purse(face='default'):                                   # to avoid paying: a coin purse zipped shut, coins bouncing away (shut: a big zipper + happy wink)
    d = Draw(1300, 1100); d.chord(650, 700, 480, 380, 180, 360, fill=CHER, outline=LINE, width=16); d.rrect(170, 690, 1130, 1020, 120, fill=CHER, outline=LINE, width=16)
    d.stroke([(220, 700), (1080, 700)], GOLDB if face == 'shut' else LINE, 24); [d.stroke([(x, 680), (x, 720)], LINE, 6) for x in range(240, 1080, 40)]
    for k, (x, y) in enumerate(((150, 300), (1150, 260), (1050, 120))): d.dot(x, y, 50, GOLDB); d.ellipse(x, y, 50, 50, outline=LINE, width=8)
    peyes(d, 650, 860, 0.6, 'happy'); return d.out()


def claim(face='default'):                                   # the claim document + gavel (void: NOT VALID stamp, the gavel lands)
    d = Draw(1500, 1500); d.rrect(260, 120, 1140, 1360, 30, fill=CRMB, outline=LINE, width=16); d.text(700, 280, 'CLAIM', 130, EMER, font=SFONT, stroke=4, stroke_fill=LINE)
    [d.stroke([(360, y), (1040, y)], (170, 160, 150, 255), 10) for y in range(420, 1200, 70)]
    if face == 'void': s_ = stamp('NOT VALID', 840, CHER, 140, -12); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(240 * 3), int(640 * 3))); fburst(d, 1180, 1220, 200, GOLDB, 12, 12)
    a = 0 if face == 'void' else -25; cx, cy = 1180, 1100 if face == 'void' else 900
    d.rrect(cx - 170, cy - 70, cx + 170, cy + 70, 40, fill=MAHO, outline=LINE, width=12); d.stroke([(cx, cy + 60), (cx + 40 * math.sin(math.radians(a)), cy + 380)], (150, 100, 60, 255), 34)
    return d.out()


def check(face='default'):                                   # the payout: a giant check for 14 MILLION DOLLARS with gold confetti
    d = Draw(1800, 1100); r = np.random.RandomState(5); [d.rrect(x, y, x + 30, y + 16, 5, fill=(GOLDB, MAG, SKYB)[k % 3]) for k, (x, y) in enumerate(zip(r.randint(40, 1760, 36), r.randint(30, 300, 36)))]
    d.rrect(80, 320, 1720, 1060, 30, fill=(230, 250, 235, 255), outline=LINE, width=16); d.rect(80, 320, 1720, 420, EMER); d.text(900, 370, 'PAY', 70, WT, font=SFONT)
    d.text(900, 610, '14 MILLION', 200, EMER, font=SFONT, stroke=6, stroke_fill=LINE); d.text(900, 830, 'DOLLARS', 140, MAG, font=SFONT, stroke=5, stroke_fill=LINE); d.stroke([(1240, 990), (1640, 980)], LINE, 8)
    return d.out()


def singer(face='default'):                                  # the friend who sings it worst: big open mouth, wobbly sour notes, a cracked glass (worst: louder, more cracks)
    d = Draw(1500, 1400); mini(d, 600, 600, 3.2, VIOB, (200, 100, 60, 255), face='shocked'); d.poly([(500, 380), (700, 380), (600, 40)], fill=MAG, outline=LINE, width=10); d.dot(600, 40, 34, GOLDB)
    for k in range(4 if face == 'worst' else 2): x, y = 1000 + k * 110, 500 - k * 120; note(d, x, y, 0.2, (120, 200, 90, 255), face='shocked', hat=False); d.stroke(bez((x - 60, y + 80), (x - 20, y + 40), (x + 20, y + 120), (x + 60, y + 80)), LINE, 8)
    d.poly([(1180, 900), (1360, 900), (1320, 1240), (1220, 1240)], fill=(210, 240, 255, 200), outline=LINE, width=10)
    if face == 'worst': d.stroke([(1240, 920), (1280, 1000), (1250, 1060), (1300, 1150)], LINE, 8); d.stroke([(1340, 960), (1300, 1020)], LINE, 6)
    return d.out()


def crowd(face='default'):                                   # so sing it loud: a party crowd in party hats singing, confetti, notes
    d = Draw(1900, 1000)
    for k in range(10):
        x, y = 170 + (k % 5) * 360 + (k // 5) * 150, 460 + (k // 5) * 280; col = (MAG, SKYB, GOLDB, (120, 200, 120, 255), LAVB)[k % 5]; mini(d, x, y, 1.15, col, ((90, 60, 40, 255), (240, 200, 110, 255), (40, 30, 30, 255), (200, 100, 60, 255))[k % 4], arm=1.6 if face == 'loud' else 0.4, face='laugh')
        d.poly([(x - 50, y - 50), (x + 50, y - 50), (x, y - 160)], fill=(GOLDB, MAG, SKYB)[k % 3], outline=LINE, width=7)
    if face == 'loud': [note(d, x, y, 0.2, (MAG, VIOB, GOLDB)[k % 3], hat=False) for k, (x, y) in enumerate(((150, 200), (600, 140), (1100, 190), (1600, 150)))]
    return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def neon(path):                                              # magenta-violet neon party stage: balloons, string lights, disco ball, confetti
    im = M.sky((70, 20, 120), (210, 60, 170), 1.0); d = Draw(W2, H2); r = np.random.RandomState(9); [d.rect(x, y, x + 20, y + 12, (GOLDB, MAG, SKYB, WT)[k % 4]) for k, (x, y) in enumerate(zip(r.randint(0, W2, 90), r.randint(0, 800, 90)))]
    d.stroke(bez((0, 120), (800, 260), (1600, 260), (2400, 120)), LINE, 6); [d.dot(x, 120 + 140 * math.sin(math.pi * x / 2400), 14, (255, 230, 150, 255)) for x in range(60, 2400, 120)]
    d.dot(1200, 330, 110, (200, 210, 230, 255)); [d.rect(1200 + a, 330 + b, 1200 + a + 30, 330 + b + 30, (240, 245, 255, 255)) for a in range(-90, 90, 45) for b in range(-90, 90, 45) if a * a + b * b < 8000]
    for x, c in ((180, MAG), (360, GOLDB), (2050, SKYB), (2230, MAG)): d.stroke([(x, 560), (x + 10, 900)], LINE, 4); d.ellipse(x, 480, 80, 100, fill=c, outline=LINE, width=6)
    fl(d, (120, 40, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 330, 260, (255, 220, 255, 110), 50); im.convert('RGB').save(path)


def school(path):                                            # Louisville 1893: sky-blue morning, red-brick schoolhouse with a bell tower, green hills, white fence
    im = M.sky((110, 180, 250), (220, 240, 255), 1.0); d = Draw(W2, H2); d.chord(600, 900, 1100, 300, 180, 360, fill=(120, 190, 110, 255)); d.chord(1900, 900, 900, 260, 180, 360, fill=(100, 170, 100, 255))
    d.rect(1500, 420, 2200, 900, BRICK); d.poly([(1460, 430), (1850, 220), (2240, 430)], fill=(80, 60, 60, 255)); d.rect(1780, 110, 1920, 260, WT); d.poly([(1760, 120), (1850, 40), (1940, 120)], fill=(80, 60, 60, 255))
    [d.rect(x, 520, x + 110, 660, (200, 230, 255, 255)) for x in (1580, 1800, 2020)]; d.rect(1790, 720, 1910, 900, (110, 70, 50, 255)); [d.rect(x, 860, x + 16, 940, WT) for x in range(0, 1400, 46)]; d.rect(0, 880, 1400, 894, WT)
    fl(d, (130, 180, 110, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def classroom(path):                                         # warm-wood 1893 classroom: big windows, a globe shelf, framed alphabet blocks
    im = M.sky((200, 150, 100), (240, 210, 160), 1.0); d = Draw(W2, H2); [d.rrect(x, 180, x + 300, 620, 20, fill=(200, 236, 255, 255), outline=(150, 100, 60, 255), width=20) for x in (100, 2000)]
    [d.rrect(560 + k * 170, 120, 700 + k * 170, 240, 16, fill=(MAG, SKYB, GOLDB, (120, 200, 120, 255))[k % 4], outline=LINE, width=6) for k in range(8)]; d.rect(0, 760, W2, 790, (150, 100, 60, 255))
    fl(d, (170, 120, 80, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 400, 200, (255, 245, 210, 110), 50) for x in (250, 2150)]; im.convert('RGB').save(path)


def office(path):                                            # emerald-gold music-company office: vault doors, gold frames, a green lamp glow
    im = M.sky((20, 70, 55), (60, 140, 110), 1.0); d = Draw(W2, H2)
    for x in (150, 1950): d.dot(x + 150, 500, 220, (110, 120, 130, 255)); d.ellipse(x + 150, 500, 220, 220, outline=LINE, width=12); d.dot(x + 150, 500, 60, GOLDB); [d.stroke([(x + 150, 500), (x + 150 + 150 * math.cos(a), 500 + 150 * math.sin(a))], GOLDB, 10) for a in np.linspace(0, 6.28, 6, endpoint=False)]
    [d.rrect(x, 200, x + 200, 380, 10, fill=(240, 210, 120, 255), outline=(150, 110, 40, 255), width=14) for x in (800, 1400)]
    fl(d, (60, 90, 70, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 300, (200, 255, 180, 90), 60); im.convert('RGB').save(path)


def stagefs(path):                                           # cool-blue film soundstage: rigging, spotlights, a light cone, film reels
    im = M.sky((30, 50, 110), (80, 120, 190), 1.0); d = Draw(W2, H2); d.rect(0, 90, W2, 120, (60, 60, 80, 255)); [d.stroke([(x, 120), (x, 200)], LINE, 6) for x in range(200, 2400, 400)]
    [d.rrect(x - 50, 190, x + 50, 270, 20, fill=(50, 50, 60, 255), outline=LINE, width=6) for x in range(200, 2400, 400)]; d.poly([(600, 270), (300, 940), (900, 940)], fill=(255, 250, 220, 50)); d.poly([(1800, 270), (1500, 940), (2100, 940)], fill=(255, 250, 220, 50))
    for x in (120, 2280): d.dot(x, 700, 90, (40, 40, 50, 255)); d.dot(x, 700, 30, (120, 120, 140, 255))
    fl(d, (60, 80, 130, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def diner(path):                                             # teal-cherry diner: checker wall band, booths, round neon shapes, pie case
    im = M.sky((60, 180, 180), (190, 240, 230), 1.0); d = Draw(W2, H2); [d.rect(x, 640, x + 60, 700, (CHER, WT)[(x // 60) % 2]) for x in range(0, W2, 60)]
    for x in (200, 900, 1600): d.rrect(x, 700, x + 500, 940, 30, fill=CHER, outline=LINE, width=8); d.rect(x + 180, 780, x + 320, 800, WT)
    for x, c in ((500, MAG), (1200, GOLDB), (1900, SKYB)): d.ellipse(x, 300, 120, 120, outline=c, width=24)
    fl(d, (200, 120, 130, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 300, 160, (255, 200, 240, 100), 40) for x in (500, 1200, 1900)]; im.convert('RGB').save(path)


def court(path):                                             # mahogany-gold courtroom: wood panels, a judge's bench, flags, a round window
    im = M.sky((110, 50, 40), (200, 120, 80), 1.0); d = Draw(W2, H2); [d.rect(x, 300, x + 260, 900, (130, 64, 48, 255)) for x in range(0, W2, 300)]
    d.dot(1200, 220, 140, (255, 230, 170, 255)); d.ellipse(1200, 220, 140, 140, outline=GOLDB, width=20); d.rect(800, 560, 1600, 900, (100, 46, 36, 255)); d.rect(780, 540, 1620, 580, GOLDB)
    for x in (600, 1800): d.stroke([(x, 900), (x, 420)], LINE, 8); d.rect(x, 420, x + 110, 490, (40, 70, 160, 255)); [d.rect(x, 430 + j * 22, x + 110, 440 + j * 22, WT) for j in range(3)]
    fl(d, (120, 70, 50, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 220, 260, (255, 220, 150, 110), 50); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('mildred', 'patty', 'grubb', 'ida'), faces=('happy', 'shocked'))
    tk = lambda lines, off, sl=0: ticker(lines, 'HAPPY BIRTHDAY   *   NOT FREE', off, (255, 255, 255, 255), (200, 20, 160, 255), (30, 20, 60, 255), MAG, slide=sl)
    L1, L2, L3 = ['BIRTHDAY SONG', 'NOT FREE?!'], ['PAY UP', 'TO SING?!'], ['WHO GOT PAID?!', 'WAIT FOR IT']
    stop = {}
    for k in range(6): stop['a%d' % k] = tk(L1, k * 70); stop['b%d' % k] = tk(L2, 420 + k * 70); stop['c%d' % k] = tk(L3, 840 + k * 70)
    stop.update({'default': stop['a0'], 'bs1': tk(L2, 420, 420), 'bs2': tk(L2, 420, 160), 'cs1': tk(L3, 840, 420), 'cs2': tk(L3, 840, 160)})
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'coin', 'free')}, screen={'default': screen('film'), 'sitcom': screen('sitcom')}, sheet={'default': sheet(), 'slam': sheet('slam')},
                 lsign={'default': lsign()}, board={'default': board(), 'write': board('write')}, safe={k: safe(k) for k in ('default', 'owned', 'lock')}, fees={'default': fees(), 'paid': fees('paid')},
                 waiters={'default': waiters(), 'sing': waiters('sing')}, purse={'default': purse(), 'shut': purse('shut')}, claim={'default': claim(), 'void': claim('void')}, check={'default': check()},
                 singer={'default': singer(), 'worst': singer('worst')}, crowd={'default': crowd(), 'loud': crowd('loud')})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k[1:].isdigit() and k[1] != '0')]
    cards = dict(sisters=P_('TWO SISTERS', 'MILDRED + PATTY', MAG, 960, 110, 100, YEL), avoid=stamp('TO AVOID PAYING!', 900, VIOB, 100, -3), judge=P_('A FEDERAL', 'JUDGE', MAHO, 760, 120, 130, YEL),
                 free=M.bigneon('FREE', 'NOW!', 600, YEL, MAG), worst=stamp('SINGS IT WORST', 900, (90, 150, 60, 255), 100, 3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('neonfl.jpg'), (130, 50, 150), (116, 40, 136)); M.sandtex(T('schoolfl.jpg'), (140, 190, 120), (128, 178, 108)); B.tex_wood(T('classfl.jpg')); CE.tiles(T('officefl.jpg'), (70, 100, 80), (60, 88, 70))
    M.sandtex(T('fsfl.jpg'), (70, 90, 140), (60, 80, 128)); CE.tiles(T('dinerfl.jpg'), (240, 236, 230), (200, 60, 80)); B.tex_wood(T('courtfl.jpg'))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 180, 220), (186, 166, 206))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(neon=neon, school=school, classroom=classroom, office=office, stagefs=stagefs, diner=diner, court=court)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
