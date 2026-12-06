#!/usr/bin/env python3
"""Assets for video 41: the Fourth of July is the wrong birthday for America (Congress voted on July 2, 1776; Adams wrote it would be
celebrated forever with bonfires, bells and parades; the Fourth only approved the written Declaration; fifty years later Adams and
Jefferson both died on the Fourth). World (new palette): firework-night toy town (navy-violet + sparkler orange, hook + loop), sage-gold
Assembly Room, teal-indigo candle study, sky-blue parade street with bunting, amber parchment desk, plum joke stage, rose-lilac dusk hill.
Accent sparkler orange #ff7a1a. Cast (new): John Adams (white side tufts, brown delegate coat + lace jabot + quill), Thomas Jefferson
(ginger hair, plum delegate coat). Props are the stars; dark beats shown as candles gently going out and two stars rising.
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
ORG, NAVYJ, VIOJ, CRM, SAGE, GOLDJ, REDJ, BLUJ, PARCH, TEALJ, LILJ, ROSEJ, BRN = (255, 122, 26, 255), (24, 30, 80, 255), (90, 50, 150, 255), (255, 246, 228, 255), (150, 180, 150, 255), (240, 190, 80, 255), (225, 45, 55, 255), (45, 80, 180, 255), (244, 226, 180, 255), (30, 90, 100, 255), (190, 150, 220, 255), (245, 150, 160, 255), (130, 80, 50, 255)
LA.NEW.update({
    'adams': dict(sk=0, style='bald', hair=(244, 244, 244, 255), suit=BRN, shade=(108, 64, 40, 255), body='congress', acc=GOLDJ),
    'jefferson': dict(sk=1, style='part', hair=(205, 95, 50, 255), suit=(120, 50, 95, 255), shade=(98, 38, 78, 255), body='congress', acc=GOLDJ, freckles=1),
})


def mini(d, cx, cy, s, coat, hair=None, bald=False, arm=0):   # tiny doodle delegate / extra (cream head, dot eyes, brows, bean body)
    d.rrect(cx - 50 * s, cy + 50 * s, cx + 50 * s, cy + 190 * s, 40 * s, fill=coat, outline=LINE, width=int(8 * s) + 2)
    if arm: d.stroke([(cx + 40 * s, cy + 90 * s), (cx + 80 * s, cy - 20 * s * arm)], LINE, int(8 * s) + 2); d.dot(cx + 80 * s, cy - 20 * s * arm, 14 * s, (255, 236, 214, 255))
    d.dot(cx, cy, 66 * s, (250, 244, 232, 255)); d.ellipse(cx, cy, 66 * s, 66 * s, outline=LINE, width=int(8 * s) + 2)
    if hair and not bald: d.chord(cx, cy - 20 * s, 68 * s, 50 * s, 180, 360, fill=hair, outline=LINE, width=int(7 * s) + 2)
    if bald and hair: [d.dot(cx + sg * 60 * s, cy - 4 * s, 22 * s, hair) for sg in (-1, 1)]
    for sg in (-1, 1): d.dot(cx + sg * 22 * s, cy + 2 * s, 8 * s, LINE); d.stroke([(cx + sg * 12 * s, cy - 22 * s), (cx + sg * 34 * s, cy - 26 * s)], LINE, int(6 * s) + 1)
    d.arc(cx, cy + 26 * s, 16 * s, 10 * s, 20, 160, LINE, int(5 * s) + 1)


def burst(d, cx, cy, r, col, n=14, w=16):                    # firework burst: rays with sparkle tips
    for a in np.linspace(0, 6.28, n, endpoint=False):
        d.stroke([(cx + r * 0.25 * math.cos(a), cy + r * 0.25 * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], col, w); d.dot(cx + r * 1.08 * math.cos(a), cy + r * 1.08 * math.sin(a), w * 0.9, (255, 250, 220, 255))


def calpage(d, cx, cy, w, month, num, col=REDJ, foot=None):  # glossy tear-off calendar page
    h = w * 1.15; d.rrect(cx - w / 2 + 14, cy - h / 2 + 18, cx + w / 2 + 14, cy + h / 2 + 18, 40, fill=(0, 0, 0, 70)); d.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 40, fill=CRM, outline=LINE, width=16)
    d.rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + w * 0.32, 40, fill=col, outline=LINE, width=16); d.text(cx, cy - h / 2 + w * 0.16, month, int(w * 0.2), WT, stroke=5, stroke_fill=LINE)
    d.text(cx, cy + w * 0.12, num, int(w * 0.52), NAVYJ, stroke=6, stroke_fill=LINE)
    if foot: d.text(cx, cy + h / 2 - w * 0.12, foot, int(w * 0.13), col)
    for k in (-1, 1): d.dot(cx + k * w * 0.25, cy - h / 2, 18, (120, 120, 130, 255))
    d.rrect(cx - w / 2 + 30, cy - h / 2 + 20, cx - w / 2 + 56, cy - h / 2 + w * 0.28, 12, fill=(255, 255, 255, 110))


def cake(face='default'):                                    # HOOK: America's birthday cake topped with a JULY 4 calendar (x: big X + WRONG DAY!)
    d = Draw(1500, 1600)
    if face == 'boom': burst(d, 360, 330, 260, GOLDJ); burst(d, 1160, 280, 230, (90, 220, 255, 255)); burst(d, 760, 140, 150, ROSEJ, 12, 12)
    for k, (w, y, c) in enumerate(((1200, 1380, BLUJ), (980, 1130, CRM), (740, 900, REDJ))):
        d.rrect(750 - w / 2, y - 230, 750 + w / 2, y, 60, fill=c, outline=LINE, width=16)
        [d.ellipse(750 - w / 2 + 70 + j * 110, y - 226, 58, 40, fill=CRM if c != CRM else (255, 220, 230, 255), outline=LINE, width=8) for j in range(int(w / 110))]
        [star(d, 750 - w / 2 + 110 + j * 170, y - 100, 30, (255, 220, 90, 255) if c != CRM else BLUJ) for j in range(int((w - 120) / 170))]
    d.rrect(150, 1380, 1350, 1440, 30, fill=(230, 230, 240, 255), outline=LINE, width=12); peyes(d, 750, 1210, 0.9, 'shocked' if face == 'x' else 'happy')
    calpage(d, 750, 450, 420, 'JULY', '4')
    for x in (470, 1030): d.rrect(x - 18, 520, x + 18, 690, 10, fill=(255, 230, 120, 255), outline=LINE, width=8); burst(d, x, 480, 60, ORG, 10, 8)
    if face == 'x':
        d.stroke([(500, 180), (1000, 720)], REDJ, 60); d.stroke([(1000, 180), (500, 720)], REDJ, 60)
        s_ = stamp('WRONG DAY!', 760, REDJ, 130, -8); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(370 * 3), int(640 * 3)))
    return d.out()


def crowd(face='default'):                                   # tiny chibi extras watching fireworks, waving flags (cheer: arms up, a wave)
    d = Draw(1900, 900)
    for k in range(14):
        x, y = 120 + (k % 7) * 270 + (k // 7) * 130, 260 + (k // 7) * 290 - (60 if face == 'cheer' and k % 2 else 0); col = (REDJ, BLUJ, CRM, ORG, VIOJ, SAGE, GOLDJ)[k % 7]
        mini(d, x, y, 1.1, col, ((90, 60, 40, 255), (240, 200, 90, 255), (40, 30, 30, 255), (200, 100, 60, 255))[k % 4], arm=1.6 if face == 'cheer' else 0.6)
        if k % 3 == 0: d.stroke([(x + 88, y - 22), (x + 88, y - 200)], LINE, 8); d.rect(x + 92, y - 200, x + 200, y - 130, REDJ); [d.rect(x + 92, y - 186 + j * 28, x + 200, y - 172 + j * 28, WT) for j in range(2)]; d.rect(x + 92, y - 200, x + 136, y - 160, BLUJ)
    return d.out()


def delegates(face='default'):                               # Assembly Room diorama: delegates at green-cloth tables (vote: every hand up, YES bubbles)
    d = Draw(1900, 1000); d.rrect(760, 40, 1140, 210, 26, fill=PARCH, outline=LINE, width=12); d.text(950, 125, 'VOTE', 110, REDJ, stroke=5, stroke_fill=LINE)
    for row in range(2):
        y = 470 + row * 300; d.rrect(140 + row * 60, y + 70, 1760 - row * 60, y + 170, 30, fill=(60, 120, 80, 255), outline=LINE, width=12)
        for k in range(6):
            x = 260 + row * 60 + k * 270; mini(d, x, y - 40, 1.0, (BRN, (60, 60, 90, 255), (120, 50, 95, 255), (70, 100, 70, 255))[(k + row) % 4], (244, 244, 244, 255) if k % 3 == 0 else (90, 60, 40, 255), bald=k % 3 == 0, arm=2.2 if face == 'vote' else 0)
            if face == 'vote' and (k + row) % 2 == 0: d.ellipse(x + 40, y - 230, 70, 46, fill=WT, outline=LINE, width=8); d.text(x + 40, y - 230, 'YES', 44, (40, 140, 70, 255))
    return d.out()


def bigcal(face='default'):                                  # PROOF hero: the JULY 2, 1776 calendar (slam: burst rays + gavel)
    d = Draw(1300, 1400)
    if face == 'slam': [d.stroke([(650, 720), (650 + 700 * math.cos(a), 720 + 700 * math.sin(a))], (255, 200, 90, 150), 50) for a in np.linspace(0, 6.28, 16, endpoint=False)]
    calpage(d, 650, 700, 820, 'JULY', '2', REDJ, '1776'); peyes(d, 650, 1180, 0.55, 'happy')
    return d.out()


def letter(face='default'):                                  # Adams' letter home under a quill: July 2 ... celebrated forever (glow: sparkles)
    d = Draw(1400, 1300); d.poly([(180, 160), (1220, 120), (1260, 1160), (140, 1200)], fill=PARCH, outline=LINE, width=14)
    d.text(700, 290, 'July 2', 120, REDJ, font=SFONT); [d.stroke([(260, y), (1140, y - 12)], (170, 140, 100, 255), 10) for y in (450, 540, 630)]
    d.text(700, 790, 'celebrated', 110, NAVYJ, font=SFONT); d.text(700, 930, 'forever!', 120, ORG, font=SFONT, stroke=4, stroke_fill=LINE)
    d.poly([(1100, 1150), (1300, 600), (1340, 640), (1130, 1160)], fill=WT, outline=LINE, width=10); d.stroke([(1110, 1160), (1060, 1260)], LINE, 12)
    if face == 'glow': [star(d, x, y, 40, GOLDJ, LINE, 5) for x, y in ((220, 120), (1180, 80), (130, 700), (1300, 420))]
    return d.out()


def predict(face='b3'):                                      # Adams' prediction cloud: bonfire, then bells, then a parade drum + flags
    d = Draw(1700, 1200); [d.dot(x, y, r, WT) for x, y, r in ((850, 560, 470), (450, 600, 330), (1250, 600, 330), (650, 330, 300), (1050, 330, 300))]
    [d.ellipse(x, y, r, r, outline=LINE, width=14) for x, y, r in ((450, 600, 330), (1250, 600, 330), (650, 330, 300), (1050, 330, 300))]; [d.dot(x, y, r, WT) for x, y, r in ((850, 560, 460), (450, 600, 320), (1250, 600, 320), (650, 330, 290), (1050, 330, 290))]
    d.dot(700, 1060, 50, WT); d.ellipse(700, 1060, 50, 50, outline=LINE, width=10); d.dot(620, 1150, 30, WT); d.ellipse(620, 1150, 30, 30, outline=LINE, width=8)
    n = {'b1': 1, 'b2': 2, 'b3': 3}[face]
    for k in range(4): d.stroke([(400 + k * 50, 820), (480 - k * 20, 700)], BRN, 30)
    d.poly([(330, 780), (470, 380), (600, 780)], fill=ORG, outline=LINE, width=12); d.poly([(400, 780), (470, 540), (540, 780)], fill=(255, 220, 90, 255)); peyes(d, 465, 690, 0.35, 'happy')
    if n >= 2:
        d.chord(850, 640, 170, 260, 180, 360, fill=GOLDJ, outline=LINE, width=14); d.rrect(670, 620, 1030, 680, 20, fill=dk(GOLDJ, 0.8), outline=LINE, width=12); d.dot(850, 720, 40, BRN)
        [d.arc(850, 450, 230 + k * 50, 160 + k * 40, 200, 340, ORG, 10) for k in range(2)]; peyes(d, 850, 540, 0.4, 'happy')
    if n >= 3:
        d.rrect(1110, 560, 1390, 800, 40, fill=REDJ, outline=LINE, width=12); [d.stroke([(1110 + j * 56, 560), (1138 + j * 56, 800)], WT, 8) for j in range(5)]; d.ellipse(1250, 560, 140, 40, fill=CRM, outline=LINE, width=10)
        for k, x in enumerate((1160, 1340)): d.stroke([(x, 540), (x + (40 if k else -40), 320)], LINE, 8); fx0, fx1 = sorted((x + (40 if k else -40), x + (150 if k else -150))); d.rect(fx0, 320, fx1, 400, BLUJ if k else REDJ)
    return d.out()


def decl(face='default'):                                    # the written Declaration (approved: APPROVED seal + JULY 4 tag; fw: fireworks burst out of it)
    d = Draw(1400, 1500)
    if face == 'fw': burst(d, 300, 300, 240, ORG); burst(d, 1100, 260, 220, (90, 220, 255, 255)); burst(d, 700, 120, 140, GOLDJ, 12, 12)
    d.rrect(250, 260, 1150, 1360, 30, fill=PARCH, outline=LINE, width=14); d.ellipse(700, 260, 470, 60, fill=dk(PARCH, 0.85), outline=LINE, width=12); d.ellipse(700, 1360, 470, 60, fill=dk(PARCH, 0.85), outline=LINE, width=12)
    d.text(700, 420, 'IN CONGRESS', 80, NAVYJ, font=SFONT); d.text(700, 540, 'The Declaration', 70, BRN, font=SFONT); [d.stroke([(330, y), (1070, y)], (170, 140, 100, 255), 9) for y in range(640, 1180, 56)]
    [d.stroke([(400 + k * 130, 1240), (470 + k * 130, 1210)], LINE, 7) for k in range(5)]
    if face in ('approved', 'fw'): d.dot(1010, 1150, 120, REDJ); d.ellipse(1010, 1150, 120, 120, outline=LINE, width=12); star(d, 1010, 1150, 70, GOLDJ); s_ = stamp('APPROVED', 640, REDJ, 110, -10); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(360 * 3), int(800 * 3)))
    return d.out()


def ballot(face='default'):                                  # the vote already happened: ballot box, slips in, a big green check on JULY 2
    d = Draw(1300, 1300); d.rrect(250, 500, 1050, 1200, 50, fill=(90, 70, 150, 255), outline=LINE, width=16); d.rrect(250, 430, 1050, 560, 40, fill=(120, 96, 190, 255), outline=LINE, width=16)
    d.rrect(480, 470, 820, 510, 16, fill=LINE); peyes(d, 650, 850, 0.8, 'happy' if face == 'done' else 'shocked')
    for k in range(3): d.rrect(500 + k * 60, 220 - k * 40 + (180 if face == 'done' else 0), 680 + k * 60, 470 - k * 40 + (180 if face == 'done' else 0), 10, fill=WT, outline=LINE, width=8)
    if face == 'done': d.dot(1000, 380, 150, (60, 180, 90, 255)); d.ellipse(1000, 380, 150, 150, outline=LINE, width=14); d.stroke([(930, 380), (985, 440), (1080, 310)], WT, 34)
    calpage(d, 330, 330, 220, 'JULY', '2')
    return d.out()


def jack(face='default'):                                    # history plays a joke: a jack-in-the-box (pop: springs out, a laughing calendar head)
    d = Draw(1300, 1500); d.rrect(300, 900, 1000, 1450, 30, fill=(240, 80, 120, 255), outline=LINE, width=16); [star(d, x, 1180, 60, GOLDJ, LINE, 6) for x in (460, 650, 840)]
    if face == 'pop':
        [d.arc(650, 860 - k * 90, 120, 40, 0, 360, (200, 200, 210, 255), 18) for k in range(5)]; calpage(d, 650, 330, 380, 'JULY', '4', ORG); peyes(d, 650, 400, 0.45, 'happy')
        d.text(1080, 220, 'HA!', 150, ORG, font=SFONT, stroke=6, stroke_fill=LINE); d.text(230, 360, 'HA!', 110, GOLDJ, font=SFONT, stroke=6, stroke_fill=LINE)
    else: d.rrect(280, 820, 1020, 920, 26, fill=(250, 120, 160, 255), outline=LINE, width=16); d.text(650, 700, '?', 260, ORG, font=SFONT, stroke=8, stroke_fill=LINE)
    d.stroke([(1000, 1100), (1140, 1100)], LINE, 20); d.dot(1150, 1100, 40, GOLDJ)
    return d.out()


def portraits(face='one'):                                   # fifty years later, July 4: candles gently go out by Adams (one) and Jefferson (two); stars rise
    d = Draw(1800, 1300); calpage(d, 900, 300, 300, 'JULY', '4', ORG)
    for k, (x, hair, coat, bald) in enumerate(((450, (244, 244, 244, 255), BRN, True), (1350, (205, 95, 50, 255), (120, 50, 95, 255), False))):
        if k == 1 and face == 'one': continue
        d.ellipse(x, 660, 260, 320, fill=(200, 150, 60, 255), outline=LINE, width=16); d.ellipse(x, 660, 210, 270, fill=(60, 50, 80, 255), outline=LINE, width=10); mini(d, x, 600, 2.2, coat, hair, bald=bald)
        d.rrect(x - 40, 1040, x + 40, 1240, 16, fill=CRM, outline=LINE, width=10); d.stroke(bez((x, 1040), (x - 30, 990), (x + 40, 950), (x, 880)), (200, 200, 220, 160), 12)
        star(d, x + 180, 260 - k * 40, 56, GOLDJ, LINE, 6); [d.dot(x + 180 + a, 260 - k * 40 + b, 8, WT) for a, b in ((-90, 50), (60, -70), (100, 60))]
    return d.out()


def clock(face='default'):                                   # anyone who thinks the fireworks are on time: an alarm clock with a rocket hand, ON TIME?
    d = Draw(1300, 1400); d.dot(650, 760, 480, CRM); d.ellipse(650, 760, 480, 480, outline=LINE, width=20); d.ellipse(650, 760, 420, 420, outline=REDJ, width=14)
    for k in range(12): a = math.radians(k * 30); d.dot(650 + 360 * math.sin(a), 760 - 360 * math.cos(a), 18, NAVYJ)
    for sg in (-1, 1): d.ellipse(650 + sg * 330, 260, 120, 90, fill=GOLDJ, outline=LINE, width=14)
    a = math.radians(40 if face == 'late' else 0); tx, ty = 650 + 300 * math.sin(a), 760 - 300 * math.cos(a)
    d.stroke([(650, 760), (tx, ty)], LINE, 24); d.poly([(tx - 40, ty + 10), (tx, ty - 80), (tx + 40, ty + 10)], fill=REDJ, outline=LINE, width=8); burst(d, tx, ty - 60, 90, ORG, 10, 8)
    d.text(650, 1020, 'ON TIME?', 110, REDJ, font=SFONT, stroke=5, stroke_fill=LINE); peyes(d, 650, 860, 0.5, 'shocked' if face == 'late' else 'happy')
    return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def fwnight(path):                                           # firework-night toy town: navy-violet sky, bursts, lit rooftops
    im = M.sky((24, 30, 90), (110, 60, 160), 1.0); d = Draw(W2, H2); r = np.random.RandomState(3); [d.dot(r.randint(0, W2), r.randint(0, 600), r.randint(3, 7), (255, 255, 255, 160)) for _ in range(120)]
    for x, y, rr, c in ((400, 240, 200, (255, 140, 40, 200)), (1200, 160, 240, (255, 210, 90, 200)), (2000, 260, 190, (90, 220, 255, 200)), (800, 420, 120, (255, 150, 170, 200)), (1650, 450, 130, (180, 255, 140, 200))): burst(d, x, y, rr, c, 16, 10)
    for x, h in ((0, 200), (260, 260), (560, 180), (820, 300), (1100, 220), (1400, 280), (1700, 200), (1950, 300), (2200, 230)):
        d.rect(x, 940 - h, x + 240, 940, (40, 34, 90, 255)); d.poly([(x - 10, 950 - h), (x + 120, 870 - h), (x + 250, 950 - h)], fill=(60, 40, 110, 255)); [d.rect(x + 40 + j * 70, 960 - h + 30, x + 80 + j * 70, 1000 - h + 30, (255, 210, 120, 255)) for j in range(3)]
    fl(d, (50, 40, 100, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, y, 200, (255, 180, 90, 90), 50) for x, y in ((400, 240), (1200, 160))]; im.convert('RGB').save(path)


def hall(path):                                              # Assembly Room: sage paneling, tall arched windows with warm light, chandelier
    im = M.sky((150, 170, 140), (210, 200, 160), 1.0); d = Draw(W2, H2)
    for x in (250, 850, 1450, 2050): d.rrect(x - 110, 200, x + 110, 760, 100, fill=(255, 236, 190, 255), outline=(110, 120, 100, 255), width=24); d.stroke([(x, 220), (x, 760)], (110, 120, 100, 255), 10)
    [d.rect(x, 780, x + 260, 930, (130, 150, 120, 255)) for x in range(0, W2, 300)]; d.stroke([(1200, 0), (1200, 120)], LINE, 8); d.ellipse(1200, 160, 140, 50, fill=GOLDJ, outline=LINE, width=8); [d.dot(1080 + k * 60, 120, 14, (255, 240, 180, 255)) for k in range(5)]
    fl(d, (150, 110, 70, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 480, 170, (255, 230, 170, 110), 50) for x in (250, 850, 1450, 2050)]; im.convert('RGB').save(path)


def study(path):                                             # candle-lit study at night: teal-indigo, shelves, a moon window
    im = M.sky((20, 50, 80), (40, 100, 110), 1.0); d = Draw(W2, H2); d.rrect(1600, 160, 2100, 700, 30, fill=(30, 40, 90, 255), outline=(120, 80, 50, 255), width=24); d.dot(1780, 330, 80, (250, 245, 220, 255))
    for y in (260, 480, 700):
        d.rect(100, y, 1000, y + 18, (110, 70, 40, 255)); [d.rect(110 + j * 44, y - 150 + (j % 4) * 14, 148 + j * 44, y, ((180, 60, 60, 255), (60, 90, 150, 255), (200, 160, 70, 255), (70, 130, 100, 255))[j % 4]) for j in range(20)]
    fl(d, (60, 70, 90, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 760, 200, (255, 200, 120, 120), 50) for x in (1250, 2250)]; im.convert('RGB').save(path)


def parade(path):                                            # sunny parade street: brick shops, red-white-blue bunting, round trees
    im = M.sky((110, 190, 255), (220, 240, 255), 1.0); d = Draw(W2, H2)
    for x, c in ((0, (190, 80, 70, 255)), (440, (240, 210, 160, 255)), (900, (170, 90, 80, 255)), (1400, (230, 230, 240, 255)), (1900, (200, 100, 80, 255))):
        d.rect(x, 380, x + 420, 940, c); [d.rect(x + 50 + j * 120, 460, x + 120 + j * 120, 560, (170, 220, 255, 255)) for j in range(3)]; d.rect(x + 40, 700, x + 380, 760, (60, 70, 130, 255))
    for k in range(3): d.stroke(bez((0, 330 + k * 30), (800, 430 + k * 30), (1600, 430 + k * 30), (2400, 330 + k * 30)), (REDJ, WT, BLUJ)[k], 26)
    [d.dot(x, 820, 110, (90, 170, 90, 255)) for x in (420, 1320, 2220)]; fl(d, (200, 190, 170, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def desk(path):                                              # amber parchment desk: wall of pigeonholes, ink pots, a brass lamp glow
    im = M.sky((150, 90, 40), (230, 170, 90), 1.0); d = Draw(W2, H2)
    for x in range(200, 2200, 180):
        for y in (220, 420, 620): d.rect(x, y, x + 160, y + 170, (120, 70, 35, 255)); d.rect(x + 20, y + 60, x + 140, y + 170, (240, 220, 170, 255))
    fl(d, (140, 80, 40, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 300, 360, (255, 220, 140, 110), 60); im.convert('RGB').save(path)


def stage(path):                                             # plum joke stage: velvet curtains, spotlight cone, footlights
    im = M.sky((60, 20, 70), (140, 50, 110), 1.0); d = Draw(W2, H2)
    for sg in (0, 1):
        for k in range(6): x = (k * 90 if sg == 0 else W2 - 90 - k * 90); d.rect(x, 0, x + 90, 940, ((150, 30, 80, 255), (120, 20, 64, 255))[k % 2])
    d.poly([(1200, 0), (850, 940), (1550, 940)], fill=(255, 240, 200, 60)); [d.dot(x, 930, 22, (255, 230, 140, 255)) for x in range(600, 1900, 120)]
    fl(d, (90, 40, 70, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def dusk(path):                                              # rose-lilac dusk hill: low sun, two round trees, the first stars
    im = M.sky((90, 70, 150), (250, 160, 150), 1.0); d = Draw(W2, H2); [d.dot(x, y, 6, (255, 255, 255, 180)) for x, y in ((300, 120), (700, 80), (1500, 140), (1900, 60), (2200, 200), (1100, 40))]
    d.dot(1200, 880, 200, (255, 210, 150, 255)); d.chord(1200, 1300, 1700, 520, 180, 360, fill=(120, 90, 140, 255))
    for x in (700, 1700): d.rect(x - 20, 640, x + 20, 900, (70, 50, 70, 255)); d.dot(x, 600, 120, (100, 80, 130, 255))
    fl(d, (120, 90, 130, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 880, 380, (255, 200, 160, 110), 60); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('adams', 'jefferson'), faces=('happy', 'shocked'))
    fp = lambda lines, n, s=1: flap(lines, n, (255, 236, 150, 255), (22, 26, 70, 255), ORG, seed=s)
    L1, L2, L3 = ['WRONG', 'BIRTHDAY?!'], ['THE VOTE', 'WAS JULY 2!'], ['WHY THE 4TH?!', 'WAIT FOR IT']
    stop = {'f0': fp(L1, 0), 'f1': fp(L1, 8), 'default': fp(L1, 99), 'e0': fp(L2, 3, 2), 'e1': fp(L2, 11, 3), 'esc': fp(L2, 99), 'w0': fp(L3, 4, 4), 'w1': fp(L3, 14, 5), 'wait': fp(L3, 99)}
    multi = dict(stop=stop, cake={'default': cake(), 'x': cake('x'), 'boom': cake('boom')}, crowd={'default': crowd(), 'cheer': crowd('cheer')}, dele={'default': delegates(), 'vote': delegates('vote')},
                 bigcal={'default': bigcal(), 'slam': bigcal('slam')}, letter={'default': letter(), 'glow': letter('glow')}, predict={'b1': predict('b1'), 'b2': predict('b2'), 'b3': predict('b3'), 'default': predict('b1')},
                 decl={'default': decl(), 'approved': decl('approved'), 'fw': decl('fw')}, ballot={'default': ballot(), 'done': ballot('done')}, jack={'default': jack(), 'pop': jack('pop')},
                 portraits={'default': portraits('one'), 'two': portraits('two')}, clock={'default': clock(), 'late': clock('late')})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(forever=stamp('CELEBRATED FOREVER!', 960, ORG, 96, -3), only=stamp('ONLY THE PAPER!', 900, REDJ, 104, 3), already=stamp('ALREADY HAPPENED!', 960, (60, 150, 80, 255), 100, -3),
                 joke=M.bigneon('A JOKE', 'ON ADAMS!', 720, YEL, ORG), same=stamp('THAT VERY SAME DAY', 960, VIOJ, 92, 3), paper=M.bigneon('WE CELEBRATE', 'THE PAPERWORK!', 860, YEL, ORG),
                 vote=P_('CONGRESS VOTED', 'JULY 2, 1776', REDJ, 980, 110, 120, YEL))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('fwfl.jpg'), (60, 50, 120), (50, 40, 104)); CE.tiles(T('hallfl.jpg'), (160, 120, 80), (146, 106, 70)); M.sandtex(T('studyfl.jpg'), (70, 80, 100), (60, 70, 90)); CE.tiles(T('pavefl.jpg'), (210, 200, 180), (196, 186, 166))
    B.tex_wood(T('deskfl.jpg')); M.sandtex(T('stagefl.jpg'), (110, 50, 80), (98, 42, 70)); M.sandtex(T('duskfl.jpg'), (130, 100, 140), (118, 90, 128))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 220), (186, 176, 206))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(fwnight=fwnight, hall=hall, study=study, parade=parade, desk=desk, stage=stage, dusk=dusk)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
