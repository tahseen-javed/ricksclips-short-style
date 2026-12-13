#!/usr/bin/env python3
"""Assets for video 49: the Emu War (1932: an army major marches machine guns into the desert to fight twenty thousand emus; the birds
flatten the wheat farms of Western Australia; Major Meredith, two machine guns, ten thousand bullets; the emus split into tiny groups and
sprint away at thirty miles an hour; after a month fewer than a thousand are down; the army quietly retreats, the newspapers laugh).
World (new palette): lilac-peach dusk desert with red dunes (hook + loop), cobalt-sky golden wheat farm, teal-morning olive army camp,
tangerine red-earth chase plain, navy lantern-lit tent, plum newsroom. Accent electric cyan #19c3ff.
Cast (new): Major Meredith (slick hair, moustache, slouch hat, khaki), the gunner (ginger curls, garrison cap, olive tunic), the farmer
(blonde bob, straw hat, denim dungarees). Hero = a giant smug emu in front of an emu wall, facing a toy machine gun.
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
CYA, KHK, OLV, RED, WHEAT, DUNE, BLK, BRN, GRY = (25, 195, 255, 255), (190, 160, 100, 255), (110, 120, 60, 255), (220, 60, 50, 255), (244, 200, 80, 255), (200, 96, 72, 255), (34, 32, 44, 255), (130, 84, 50, 255), (150, 150, 160, 255)
LA.NEW.update({
    'meredith': dict(sk=1, style='slick', hair=(60, 40, 30, 255), suit=KHK, shade=(150, 124, 76, 255), body='khaki', acc=RED, add=('stache',), stachec=(60, 40, 30, 255), xhat='slouch', hatc=(150, 120, 70, 255)),
    'gunner': dict(sk=2, style='curly', hair=(220, 110, 50, 255), suit=OLV, shade=(90, 98, 50, 255), body='tunic', acc=(240, 200, 80, 255), xhat='garrison', hatc=(96, 104, 52, 255)),
    'farmer': dict(sk=0, style='bob', hair=(250, 210, 110, 255), suit=(70, 110, 200, 255), shade=(50, 86, 170, 255), body='dung', acc=(255, 200, 60, 255), xhat='straw', hatc=(240, 200, 110, 255), band=RED),
})


def tgun(d, cx, cy, s, fire=False):                           # chunky toy machine gun on a tripod with an ammo belt (fire: cork puffs + confetti)
    d.stroke([(cx, cy + 80 * s), (cx - 160 * s, cy + 330 * s)], BLK, int(26 * s) + 2); d.stroke([(cx, cy + 80 * s), (cx + 160 * s, cy + 330 * s)], BLK, int(26 * s) + 2); d.stroke([(cx, cy + 80 * s), (cx, cy + 340 * s)], BLK, int(26 * s) + 2)
    d.rrect(cx - 260 * s, cy - 40 * s, cx + 200 * s, cy + 100 * s, 40 * s, fill=OLV, outline=LINE, width=int(14 * s) + 2); d.rrect(cx + 180 * s, cy - 6 * s, cx + 480 * s, cy + 50 * s, 20 * s, fill=(70, 76, 60, 255), outline=LINE, width=int(12 * s) + 2)
    [d.rect(cx + (200 + k * 50) * s, cy - 10 * s, cx + (220 + k * 50) * s, cy + 54 * s, (40, 44, 36, 255)) for k in range(5)]; d.ellipse(cx - 120 * s, cy - 10 * s, 70 * s, 20 * s, fill=(255, 255, 255, 80))
    for k in range(6): x = cx - 260 * s - k * 40 * s; d.rrect(x - 16 * s, cy + 60 * s + k * 30 * s, x + 16 * s, cy + 120 * s + k * 30 * s, 8 * s, fill=(230, 180, 60, 255), outline=LINE, width=int(6 * s) + 2)
    if fire:
        for k, c in enumerate((CYA, (255, 90, 160, 255), WHEAT, (120, 230, 90, 255))): d.ellipse(cx + (560 + k * 70) * s, cy + 20 * s + (k % 2) * 60 * s - 40 * s, 50 * s, 50 * s, fill=(255, 255, 255, 230), outline=LINE, width=int(6 * s) + 2); d.dot(cx + (600 + k * 80) * s, cy - 80 * s + k * 50 * s, 14 * s, c)


def hero(face='default'):                                    # HOOK: a giant smug emu in front of an emu wall, a toy machine gun and a 1932 ammo crate at its feet
    d = Draw(1800, 1500)
    for k, x in enumerate((300, 620, 1180, 1500)): emu(d, x, 520, 0.5, 'happy', col=(100 + 10 * k, 86, 76, 255))
    emu(d, 980, 780, 1.05, 'happy' if face != 'default' else 'shocked'); tgun(d, 300, 1080, 0.75, fire=face == 'fire')
    d.rrect(1300, 1150, 1700, 1420, 20, fill=OLV, outline=LINE, width=14); d.text(1500, 1285, '1932', 140, WHEAT, font=SFONT, stroke=6, stroke_fill=LINE)
    if face == 'laugh': fburst(d, 1170, 360, 300, CYA, 12, 12)
    return d.out()


def gun(face='default'): d = Draw(1700, 1200); tgun(d, 620, 520, 1.25, fire=face == 'fire'); return d.out()


def wheat(face='default'):                                   # a wheat patch (flat: flattened, a giant emu footprint pressed into it)
    d = Draw(1700, 1200); r = np.random.RandomState(3)
    for k in range(26):
        x = 120 + k * 58 + r.randint(-10, 10)
        if face == 'flat': d.stroke([(x, 1120), (x + 160, 1060 + r.randint(-20, 20))], (210, 170, 60, 255), 16); d.ellipse(x + 170, 1056, 40, 18, fill=WHEAT, outline=LINE, width=6)
        else: d.stroke([(x, 1120), (x + r.randint(-30, 30), 460 + r.randint(0, 120))], (210, 170, 60, 255), 16); d.ellipse(x, 430 + r.randint(0, 120), 28, 80, fill=WHEAT, outline=LINE, width=6)
    if face == 'flat':
        for a in (-38, 0, 38): d.stroke([(850, 980), (850 + 300 * math.sin(math.radians(a)), 980 - 300 * math.cos(math.radians(a)))], (150, 100, 60, 255), 70)
        emu(d, 1350, 420, 0.55, 'happy')
    return d.out()


def wasign(face='default'):                                  # a wooden road sign WESTERN AUSTRALIA with a little map outline of the west
    d = Draw(1600, 1300); d.rect(760, 700, 840, 1280, BRN); d.rrect(100, 200, 1500, 760, 40, fill=(200, 140, 80, 255), outline=LINE, width=16); [d.stroke([(110, y), (1490, y)], (170, 110, 60, 255), 6) for y in (380, 580)]
    d.text(800, 360, 'WESTERN', 190, WT, font=SFONT, stroke=8, stroke_fill=LINE); d.text(800, 600, 'AUSTRALIA', 170, CYA, font=SFONT, stroke=8, stroke_fill=LINE); return d.out()


def mplate(face='default'):                                  # MAJOR MEREDITH brass name plate on a stand with a slouch-hat badge
    d = Draw(1600, 1000); d.rrect(100, 150, 1500, 760, 50, fill=(200, 160, 70, 255), outline=LINE, width=16); d.rrect(150, 200, 1450, 710, 30, outline=(255, 230, 150, 255), width=8)
    d.text(800, 330, 'MAJOR', 150, BLK, font=SFONT); d.text(800, 560, 'MEREDITH', 190, RED, font=SFONT, stroke=6, stroke_fill=LINE); d.rect(600, 760, 1000, 900, BRN); return d.out()


def crates(face='default'):                                  # two machine guns on a stack of ammo crates, bullet belts spilling
    d = Draw(1800, 1300)
    for x, y in ((300, 900), (800, 900), (1300, 900), (550, 620), (1050, 620)): d.rrect(x - 220, y - 140, x + 220, y + 140, 20, fill=OLV, outline=LINE, width=14); d.stroke([(x - 200, y), (x + 200, y)], (80, 90, 44, 255), 10)
    tgun(d, 460, 300, 0.55); tgun(d, 1160, 300, 0.55)
    for k in range(12): x = 200 + k * 120; d.rrect(x - 18, 1120, x + 18, 1200, 10, fill=(230, 180, 60, 255), outline=LINE, width=6)
    return d.out()


def split(face='default'):                                   # the emus split into tiny groups: three little packs darting apart with cyan arrows
    d = Draw(1800, 1300)
    for gx, gy, a in ((350, 700, -1), (900, 520, 0), (1450, 700, 1)):
        for k in range(3): emu(d, gx + (k - 1) * 120, gy + (k % 2) * 60, 0.32, 'happy', run=0.6 * (1 if k % 2 else -1))
        d.stroke([(900, 1180), (gx + a * 60, gy + 300)], CYA, 26)
    return d.out()


def speedo(face='default'):                                  # a giant speedometer, needle on 30, THIRTY MILES AN HOUR
    d = Draw(1600, 1400); d.ellipse(800, 700, 620, 620, fill=(250, 246, 236, 255), outline=LINE, width=22); d.ellipse(800, 700, 560, 560, outline=CYA, width=14)
    for k in range(9):
        a = math.radians(210 - k * 30); d.stroke([(800 + 520 * math.cos(a), 700 - 520 * math.sin(a)), (800 + 440 * math.cos(a), 700 - 440 * math.sin(a))], LINE, 14); d.text(800 + 370 * math.cos(a), 700 - 370 * math.sin(a), str(k * 5), 70, BLK, font=SFONT)
    a = math.radians(210 - 6 * 30); d.stroke([(800, 700), (800 + 440 * math.cos(a), 700 - 440 * math.sin(a))], RED, 30); d.dot(800, 700, 50, LINE)
    d.text(800, 980, 'THIRTY MILES', 100, RED, font=SFONT); d.text(800, 1100, 'AN HOUR', 100, BLK, font=SFONT); return d.out()


def herd(face='default'):                                    # the birds just keep running: three emus mid-stride with dust puffs and speed lines
    d = Draw(1800, 1300)
    for k, (x, y) in enumerate(((420, 600), (900, 520), (1380, 640))): emu(d, x, y, 0.62, 'happy', run=0.8 * (1 if k % 2 else -1))
    for k in range(6): d.ellipse(150 + k * 300, 1180, 110, 50, fill=(240, 200, 170, 220), outline=LINE, width=6); d.stroke([(60, 300 + k * 120), (260, 300 + k * 120)], WT, 12)
    return d.out()


def cal(face='default'):                                     # a desk calendar torn through a whole month: AFTER A MONTH
    d = Draw(1500, 1400); d.rrect(250, 200, 1250, 1260, 40, fill=WT, outline=LINE, width=16); d.rect(260, 210, 1240, 420, RED); [d.dot(x, 200, 40, GRY) for x in (450, 1050)]
    d.text(750, 315, 'AFTER', 120, WT, font=SFONT); d.text(750, 700, 'A MONTH', 170, BLK, font=SFONT)
    for j in range(3):
        for k in range(7): d.stroke([(320 + k * 130, 880 + j * 120), (400 + k * 130, 960 + j * 120)], RED, 12)
    return d.out()


def tally(face='default'):                                   # a chalk tally board: FEWER THAN A THOUSAND, a few dizzy emus resting with stars
    d = Draw(1700, 1300); d.rrect(150, 100, 1550, 820, 40, fill=(40, 70, 60, 255), outline=(150, 100, 60, 255), width=30)
    d.text(850, 300, 'FEWER THAN', 140, WT, font=SFONT); d.text(850, 520, 'A THOUSAND', 150, CYA, font=SFONT, stroke=6, stroke_fill=LINE)
    for k in range(4): x = 450 + k * 240; [d.stroke([(x + j * 30, 650), (x + j * 30, 760)], WT, 10) for j in range(4)]; d.stroke([(x - 20, 740), (x + 120, 660)], WT, 10)
    for x in (450, 1250): emu(d, x, 1020, 0.3, 'happy'); [star(d, x + dx, 770, 26, WHEAT) for dx in (-40, 60, 160)]
    return d.out()


def truck(face='default'):                                   # the army quietly retreats: an olive army truck rolling away with a white flag
    d = Draw(1800, 1200); d.rrect(300, 420, 1200, 900, 40, fill=OLV, outline=LINE, width=16); d.rrect(1200, 560, 1560, 900, 40, fill=(90, 100, 50, 255), outline=LINE, width=16); d.rect(1280, 600, 1480, 720, (170, 220, 240, 255))
    [d.ellipse(x, 940, 120, 120, fill=BLK, outline=LINE, width=10) for x in (500, 1350)]; [d.dot(x, 940, 40, GRY) for x in (500, 1350)]
    d.stroke([(420, 420), (420, 80)], BRN, 22); d.poly([(430, 90), (760, 140), (720, 220), (430, 260)], fill=WT, outline=LINE, width=12)
    for k in range(4): d.ellipse(140 - k * 30, 960 - k * 40, 90 - k * 10, 50, fill=(240, 200, 170, 200))
    return d.out()


def paper(face='default'):                                   # the newspapers laugh: a front page ARMY RETREATS with a grinning emu photo
    d = Draw(1500, 1500); d.poly([(180, 120), (1340, 80), (1380, 1400), (140, 1420)], fill=(250, 246, 232, 255), outline=LINE, width=16); d.rect(220, 150, 1300, 190, BLK)
    d.text(760, 330, 'ARMY', 220, BLK, font=SFONT); d.text(760, 560, 'RETREATS', 190, RED, font=SFONT); d.rrect(300, 700, 1200, 1300, 20, fill=(255, 220, 150, 255), outline=LINE, width=12); emu(d, 680, 1080, 0.42, 'happy')
    [d.stroke([(1240, y), (1320, y + 6)], GRY, 8) for y in range(720, 1280, 60)]; return d.out()


def medal(face='default'):                                   # toughest enemy: an emu proudly wearing a big gold medal with a cyan ribbon
    d = Draw(1500, 1500); emu(d, 720, 760, 0.95, 'happy'); d.poly([(560, 560), (700, 560), (780, 900), (640, 900)], fill=CYA, outline=LINE, width=10); d.dot(720, 980, 120, (250, 200, 60, 255)); d.ellipse(720, 980, 120, 120, outline=LINE, width=12)
    star(d, 720, 980, 60, WT); d.rrect(150, 80, 1350, 330, 40, fill=RED, outline=LINE, width=14); d.text(750, 205, 'TOUGHEST ENEMY', 120, WT, font=SFONT, stroke=6, stroke_fill=LINE); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def dusk(path):                                              # lilac-peach dusk desert, red dunes, a band of wheat, a low sun
    im = M.sky((120, 90, 170), (255, 170, 120), 1.0); d = Draw(W2, H2); d.dot(1800, 640, 150, (255, 220, 150, 255))
    d.poly([(0, 900), (0, 640), (500, 560), (900, 700), (1400, 600), (2000, 720), (W2, 620), (W2, 900)], fill=DUNE); d.poly([(0, 900), (0, 760), (700, 700), (1500, 780), (W2, 720), (W2, 900)], fill=(170, 70, 60, 255))
    [d.stroke([(x, 900), (x + 10, 800)], WHEAT, 10) for x in range(0, W2, 26)]; fl(d, (180, 80, 64, 255)); im.alpha_composite(d.out()); CE.glow(im, 1800, 640, 340, (255, 220, 150, 120), 60); im.convert('RGB').save(path)


def farm(path):                                              # cobalt sky, rolling golden wheat, a red windmill and a fence
    im = M.sky((40, 90, 200), (150, 200, 255), 1.0); d = Draw(W2, H2); [d.ellipse(x, 220, 150, 50, fill=WT) for x in (400, 1300, 2000)]
    d.poly([(0, 900), (0, 600), (800, 540), (1600, 620), (W2, 560), (W2, 900)], fill=WHEAT); d.stroke([(1900, 900), (1900, 380)], (120, 120, 130, 255), 16)
    for a in range(0, 360, 60): d.stroke([(1900, 380), (1900 + 160 * math.cos(math.radians(a)), 380 + 160 * math.sin(math.radians(a)))], RED, 22)
    [d.rect(x, 760, x + 12, 880, BRN) for x in range(100, 1400, 120)]; d.rect(100, 790, 1400, 806, BRN); fl(d, (220, 170, 60, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def camp(path):                                              # teal morning army camp: olive tents, a flagpole, crates
    im = M.sky((30, 120, 130), (170, 220, 200), 1.0); d = Draw(W2, H2)
    for x in (200, 800, 1600, 2100): d.poly([(x - 260, 880), (x, 560), (x + 260, 880)], fill=OLV, outline=LINE, width=10); d.poly([(x - 50, 880), (x, 700), (x + 50, 880)], fill=(60, 66, 34, 255))
    d.stroke([(1250, 900), (1250, 260)], GRY, 14); d.poly([(1256, 270), (1440, 320), (1256, 370)], fill=CYA); [d.rect(x, 800, x + 140, 900, (140, 120, 70, 255)) for x in (1000, 1360)]
    fl(d, (150, 130, 80, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def plain(path):                                             # tangerine sky over a red-earth plain, spinifex tufts, a dust haze
    im = M.sky((240, 110, 40), (255, 200, 120), 1.0); d = Draw(W2, H2); d.poly([(0, 900), (0, 700), (W2, 660), (W2, 900)], fill=(190, 80, 50, 255))
    r = np.random.RandomState(5); [d.ellipse(r.randint(0, W2), r.randint(700, 880), 50, 26, fill=(150, 160, 70, 255)) for _ in range(30)]; fl(d, (200, 90, 56, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 640, 900, (255, 230, 180, 70), 80); im.convert('RGB').save(path)


def tent(path):                                              # navy night inside a big tent: canvas folds, a map pinned up, two lanterns
    im = M.sky((20, 30, 70), (60, 70, 140), 1.0); d = Draw(W2, H2); [d.stroke([(x, 0), (x + 200, 900)], (40, 50, 100, 255), 20) for x in range(-200, W2, 400)]
    d.rrect(900, 260, 1500, 640, 20, fill=(220, 200, 150, 255), outline=LINE, width=10); [d.dot(x, y, 14, RED) for x, y in ((1050, 400), (1300, 480), (1200, 360))]
    for x in (500, 1900): d.stroke([(x, 0), (x, 300)], LINE, 6); d.rrect(x - 50, 300, x + 50, 420, 20, fill=(255, 210, 120, 255), outline=LINE, width=8)
    fl(d, (60, 50, 70, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 360, 260, (255, 210, 120, 140), 50) for x in (500, 1900)]; im.convert('RGB').save(path)


def news(path):                                              # plum newsroom: printing press rollers, paper stacks, hanging lamps
    im = M.sky((70, 30, 70), (160, 80, 120), 1.0); d = Draw(W2, H2)
    for x in (200, 1700): d.rrect(x, 420, x + 520, 880, 30, fill=(60, 60, 80, 255), outline=LINE, width=10); [d.ellipse(x + 130 + k * 260, 560, 90, 90, fill=GRY, outline=LINE, width=8) for k in range(2)]
    [d.rect(900 + k * 150, 700 - k * 20, 1020 + k * 150, 880, (250, 246, 232, 255)) for k in range(4)]
    for x in (600, 1200, 1800): d.stroke([(x, 0), (x, 140)], LINE, 6); d.chord(x, 170, 80, 40, 180, 360, fill=(255, 220, 140, 255))
    fl(d, (90, 50, 80, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 190, 240, (255, 220, 140, 120), 50) for x in (600, 1200, 1800)]; im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('meredith', 'gunner', 'farmer'), faces=('happy', 'shocked'))
    stop = stops(inflate, ['ARMY VS', '20,000 EMUS?!'], ['2 MACHINE GUNS', '10,000 BULLETS'], ['WHO WON?!', 'WAIT FOR IT'], face=(255, 255, 255, 255), side=(10, 120, 170, 255), plate=(110, 60, 120, 255), rim=CYA)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'fire', 'laugh')}, gun={'default': gun(), 'fire': gun('fire')}, wheat={'default': wheat(), 'flat': wheat('flat')}, wasign={'default': wasign()},
                 mplate={'default': mplate()}, crates={'default': crates()}, split={'default': split()}, speedo={'default': speedo()}, herd={'default': herd()}, cal={'default': cal()}, tally={'default': tally()},
                 truck={'default': truck()}, paper={'default': paper()}, medal={'default': medal()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b1', 'c2'))]
    cards = dict(retc=stamp('QUIETLY RETREATS', 860, OLV, 100, -3), flockc=stamp('A FLOCK OF BIRDS', 840, (110, 60, 120, 255), 104, 3), gunc=stamp('THE GUNNERS FIRE', 840, RED, 100, -3),
                 worsec=stamp('IT GETS WORSE', 820, (20, 30, 70, 255), 110, 3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    M.sandtex(T('dunefl.jpg'), (196, 92, 70), (182, 82, 62)); M.sandtex(T('farmfl.jpg'), (226, 180, 70), (212, 166, 60)); M.sandtex(T('campfl.jpg'), (160, 136, 86), (146, 122, 76)); M.sandtex(T('plainfl.jpg'), (196, 92, 56), (182, 80, 48))
    B.tex_wood(T('tentfl.jpg')); CE.tiles(T('newsfl.jpg'), (110, 60, 96), (96, 50, 84)); B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg'))
    Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(dusk=dusk, farm=farm, camp=camp, plain=plain, tent=tent, news=news)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
