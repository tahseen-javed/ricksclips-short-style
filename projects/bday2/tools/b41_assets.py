"""Shared cast helpers for videos 41-44 (July 4th, Uncle Sam, Popsicle, Happy Birthday; batch 2026-12-06): new hats (starhat, shako,
watchcap, kidcap, derby, party, judgewig), hair add-ons (bun, pigtails, cowlick, stache, specs) and bodies (congress, butcher, unclesam,
coatee, knickers, gibson, partytee, popvest). Stoppers come from v41_assets (knock, ticker, press, flap)."""
import math
import v37_assets as V37
from v41_assets import *
import v41_assets as V41
V41._plate = V37._plate
from v41_assets import _word, _paste
_plate = V37._plate

HATS7 = ('starhat', 'shako', 'watchcap', 'kidcap', 'derby', 'party', 'judgewig')
NEWB7 = ('congress', 'butcher', 'unclesam', 'coatee', 'knickers', 'gibson', 'partytee', 'popvest')
NAVY7 = (36, 52, 120, 255)


def star(d, cx, cy, r, col, outline=None, w=6, rot=0):
    pts = [(cx + (r if k % 2 == 0 else r * 0.45) * math.sin(math.radians(rot + k * 36)), cy - (r if k % 2 == 0 else r * 0.45) * math.cos(math.radians(rot + k * 36))) for k in range(10)]
    d.poly(pts, fill=col, outline=outline, width=w) if outline else d.poly(pts, fill=col)


def head(char, expr):
    c = LA.NEW[char]; im = V37.head(char, expr); d = Draw(im.width, im.height); cx, cy, R = H['cx'], H['hcy'], H['R']
    x = c.get('xhat7'); hc = c.get('hatc', (200, 60, 60, 255)); hr = c.get('hair', (90, 60, 40, 255)); ad = c.get('add', ())
    if 'pigtails' in ad:
        for sg in (-1, 1): d.ellipse(cx + sg * (R + 36), cy + 40, 44, 74, fill=hr, outline=LINE, width=10); d.dot(cx + sg * (R + 14), cy - 30, 22, c.get('ribbon', hc)); d.ellipse(cx + sg * (R + 14), cy - 30, 22, 22, outline=LINE, width=6)
    if 'bun' in ad:
        d.dot(cx, cy - R - 36, 66, hr); d.ellipse(cx, cy - R - 36, 66, 66, outline=LINE, width=12); d.ellipse(cx, cy - R + 8, 50, 16, fill=c.get('ribbon', hc), outline=LINE, width=8); d.ellipse(cx - 20, cy - R - 60, 18, 10, fill=(255, 255, 255, 90))
    if 'cowlick' in ad: d.poly([(cx - 30, cy - R + 14), (cx - 4, cy - R - 64), (cx + 44, cy - R - 54), (cx + 14, cy - R - 30), (cx + 26, cy - R + 16)], fill=hr, outline=LINE, width=10)
    if 'stache' in ad:
        for sg in (-1, 1): d.ellipse(cx + sg * 38, cy + 46, 44, 17, fill=c.get('stachec', hr), outline=LINE, width=7); d.dot(cx + sg * 80, cy + 38, 12, c.get('stachec', hr))
    if 'specs' in ad:
        for sg in (-1, 1): d.ellipse(cx + sg * 62, cy - 6, 40, 36, outline=LINE, width=8)
        d.stroke([(cx - 22, cy - 10), (cx + 22, cy - 10)], LINE, 8)
    if x == 'starhat':                                       # Uncle Sam: tall white top hat, red stripes, navy star band
        d.rrect(cx - R + 56, 8, cx + R - 56, cy - R + 96, 16, fill=WT, outline=LINE, width=14)
        [d.rect(xx, 16, xx + 26, cy - R + 44, (220, 40, 50, 255)) for xx in range(int(cx - R + 80), int(cx + R - 80), 56)]
        d.rect(cx - R + 60, cy - R + 40, cx + R - 60, cy - R + 92, NAVY7); [star(d, cx + k * 62, cy - R + 66, 20, WT) for k in (-1, 0, 1)]
        d.ellipse(cx, cy - R + 100, R + 50, 30, fill=NAVY7, outline=LINE, width=12); d.rect(cx - R + 74, 26, cx - R + 92, cy - R + 30, (255, 255, 255, 110))
    elif x == 'shako':                                       # 1812 tall black shako, brass plate, white plume
        d.rrect(cx - R + 66, 46, cx + R - 66, cy - R + 96, 12, fill=(34, 34, 46, 255), outline=LINE, width=14); d.chord(cx + 20, cy - R + 96, R - 30, 44, 0, 180, fill=(20, 20, 28, 255), outline=LINE, width=10)
        star(d, cx, cy - R + 20, 40, YEL, LINE, 6); d.ellipse(cx, 70, 34, 26, fill=WT, outline=LINE, width=8); d.rect(cx - R + 70, cy - R + 70, cx + R - 70, cy - R + 84, (220, 40, 50, 255))
    elif x == 'watchcap':                                    # knit dock-worker stocking cap with a rolled band
        d.chord(cx, cy - R + 104, R + 6, R + 4, 180, 360, fill=hc, outline=LINE, width=14); [d.stroke([(cx + k * 34, cy - R + 20 + abs(k) * 6), (cx + k * 34, cy - R + 70)], dk(hc, 0.8), 8) for k in range(-4, 5)]
        d.rrect(cx - R - 10, cy - R + 64, cx + R + 10, cy - R + 124, 26, fill=dk(hc, 0.85), outline=LINE, width=12)
    elif x == 'kidcap':                                      # 1905 round school cap: two-colour panels, a button and a short visor
        d.chord(cx, cy - R + 100, R - 4, R - 20, 180, 360, fill=hc, outline=LINE, width=14); [d.stroke([(cx, cy - R - 10), (cx + k * 90, cy - R + 96)], dk(hc, 0.7), 8) for k in (-1, 0, 1)]
        d.dot(cx, cy - R - 6, 18, c.get('hat2', WT)); d.chord(cx + 70, cy - R + 100, 120, 34, 0, 180, fill=dk(hc, 0.75), outline=LINE, width=10)
    elif x == 'derby':                                       # round derby / bowler with a ribbon band
        d.chord(cx, cy - R + 96, R - 34, R - 6, 180, 360, fill=hc, outline=LINE, width=14); d.rect(cx - R + 40, cy - R + 60, cx + R - 40, cy - R + 88, dk(hc, 0.55))
        d.ellipse(cx, cy - R + 98, R + 46, 24, fill=hc, outline=LINE, width=12); d.ellipse(cx - 50, cy - R + 10, 30, 14, fill=(255, 255, 255, 80))
    elif x == 'party':                                       # cone party hat, dots, pom-pom, elastic
        p = [(cx - 100, cy - R + 76), (cx + 80, cy - R + 70), (cx + 10, cy - R - 190)]; d.poly(p, fill=hc, outline=LINE, width=12)
        [d.dot(cx + a, cy - R + b, 12, c.get('hat2', YEL)) for a, b in ((-40, 30), (30, 20), (0, -60), (-10, -130), (40, -40))]; d.dot(cx + 10, cy - R - 196, 34, c.get('hat2', YEL)); d.ellipse(cx + 10, cy - R - 196, 34, 34, outline=LINE, width=8)
    elif x == 'judgewig':                                    # white curly judge's wig: rows of curls over the top and down both sides
        d.chord(cx, cy - R + 110, R + 16, R + 10, 180, 360, fill=(246, 244, 236, 255), outline=LINE, width=12)
        for sg in (-1, 1):
            for k in range(4): d.ellipse(cx + sg * (R + 10), cy - 40 + k * 56, 40, 30, fill=(246, 244, 236, 255), outline=LINE, width=8)
        [d.arc(cx + k * 50, cy - R + 60, 22, 14, 200, 340, (200, 196, 190, 255), 6) for k in range(-3, 4)]
    im.alpha_composite(d.out()); return im


def body(char):
    c = LA.NEW[char]; bs = c['body']
    if bs not in NEWB7: return V37.body(char)
    LA.NEW['_tmp'] = dict(c, body='plain'); im = LA.body('_tmp'); d = Draw(im.width, im.height); x0, y0, x1, y1, r = 85, 458, 375, 800, 115
    mask = Draw(d.w, d.h); mask.rrect(x0, y0, x1, y1, r, fill=WHITE); t = Draw(d.w, d.h); base = c['suit']; ac = c.get('acc', RED)
    if bs == 'congress':                                     # 1776 delegate coat: lace jabot, dark lapels, gold buttons, a quill in the pocket
        for sg in (-1, 1): t.poly([(230 + sg * 36, 452), (230 + sg * 130, 470), (230 + sg * 60, 680)], fill=dk(base, 0.75))
        [t.poly([(200, 470 + k * 34), (260, 470 + k * 34), (230, 500 + k * 34)], fill=WT) for k in range(3)]; [t.dot(230, y, 9, YEL) for y in (600, 660, 720)]
        t.rect(270, 640, 340, 690, dk(base, 0.7)); t.stroke([(310, 650), (350, 520)], WT, 16); t.stroke([(310, 650), (350, 520)], (220, 220, 230, 255), 5)
    elif bs == 'butcher':                                    # meat packer: rolled-sleeve shirt, blue-striped apron, red neckerchief
        t.rect(85, 452, 375, 800, (250, 246, 236, 255)); t.rrect(120, 560, 340, 800, 20, fill=WT); [t.rect(xx, 560, xx + 16, 800, (70, 110, 190, 255)) for xx in range(136, 330, 40)]
        t.stroke([(130, 560), (180, 452)], WT, 18); t.stroke([(330, 560), (280, 452)], WT, 18); t.poly([(190, 452), (270, 452), (230, 520)], fill=ac)
    elif bs == 'unclesam':                                   # Uncle Sam: navy tailcoat, star lapels, red-white striped vest, red bow tie
        t.poly([(180, 452), (280, 452), (290, 800), (170, 800)], fill=WT); [t.rect(176, yy, 286, yy + 22, (220, 40, 50, 255)) for yy in range(540, 800, 44)]
        for sg in (-1, 1): t.poly([(230 + sg * 50, 452), (230 + sg * 130, 470), (230 + sg * 64, 640)], fill=dk(base, 0.8)); star(t, 230 + sg * 90, 510, 18, WT)
        t.poly([(196, 466), (230, 486), (196, 506)], fill=(220, 40, 50, 255)); t.poly([(264, 466), (230, 486), (264, 506)], fill=(220, 40, 50, 255))
    elif bs == 'coatee':                                     # 1812 soldier: blue coatee, white plastron, two rows of brass buttons, red collar
        t.rrect(170, 470, 290, 760, 30, fill=WT); [t.dot(xx, yy, 9, YEL) for xx in (190, 270) for yy in (510, 570, 630, 690)]; t.rect(85, 452, 375, 478, (220, 40, 50, 255)); t.stroke([(100, 470), (360, 790)], WT, 24)
    elif bs == 'knickers':                                   # 1905 kid: striped shirt, suspenders, a big floppy bow
        [t.rect(85, yy, 375, yy + 24, WT) for yy in range(470, 800, 48)]; [t.stroke([(xx, 452), (xx, 800)], ac, 20) for xx in (160, 300)]
        t.poly([(180, 456), (230, 486), (180, 516)], fill=c.get('bow', (220, 40, 60, 255))); t.poly([(280, 456), (230, 486), (280, 516)], fill=c.get('bow', (220, 40, 60, 255))); t.dot(230, 486, 14, dk(c.get('bow', (220, 40, 60, 255)), 0.7))
    elif bs == 'gibson':                                     # 1893 teacher: high lace collar, cameo brooch, puffed shoulders, belted skirt
        t.rect(196, 452, 264, 500, WT); [t.arc(230, 500, 40 + k * 4, 12, 0, 180, (220, 220, 230, 255), 4) for k in range(3)]; t.dot(230, 530, 18, ac); t.ellipse(230, 530, 18, 18, outline=YEL, width=5)
        for sg in (-1, 1): t.ellipse(230 + sg * 130, 480, 70, 50, fill=dk(base, 0.9))
        t.rect(85, 660, 375, 800, c.get('skirt', dk(base, 0.55))); t.rect(85, 650, 375, 672, LINE)
    elif bs == 'partytee':                                   # party tee: confetti dots and a gift-box badge
        r_ = np.random.RandomState(len(char)); [t.dot(r_.randint(100, 360), r_.randint(470, 790), 10, (YEL, WT, ac, (90, 200, 255, 255))[k % 4]) for k in range(26)]
        t.rect(180, 600, 280, 680, ac); t.rect(222, 600, 238, 680, YEL); t.rect(180, 630, 280, 646, YEL)
    elif bs == 'popvest':                                    # 1920s dad: white shirt, tan vest, buttons, a dotted bow tie
        t.rect(85, 452, 375, 800, (250, 248, 240, 255)); t.poly([(110, 470), (196, 470), (230, 560), (230, 800), (110, 800)], fill=base); t.poly([(350, 470), (264, 470), (230, 560), (230, 800), (350, 800)], fill=base)
        [t.dot(230 - 18, yy, 8, dk(base, 0.6)) for yy in (600, 660, 720)]; t.poly([(196, 466), (230, 486), (196, 506)], fill=ac); t.poly([(264, 466), (230, 486), (264, 506)], fill=ac)
    d.clip(t, mask); d.rrect(x0, y0, x1, y1, r, outline=LINE, width=H['lw']); im.alpha_composite(d.out()); return im


def build_cast7(names, faces=('happy', 'shocked')):
    for n in names:
        c = LA.NEW[n]
        if c.get('xhat') in HATS7: c['xhat7'] = c.pop('xhat')
        elif c.get('xhat') in V37.HATS6: c['xhat6'] = c.pop('xhat')
        elif c.get('xhat') in HATS5: c['xhat5'] = c.pop('xhat')
        elif c.get('xhat') in ('stovepipe', 'coonskin', 'kepi', 'straw', 'headphones', 'pilot', 'homburg', 'feather', 'hardhat', 'beret', 'fedora', 'newsboy'): c['xhat2'] = c.pop('xhat')
    B.human_head, B.human_body = head, body; items = []
    for ch in names: layers, fc = B.build_human(ch); items += [(ch + ' ' + e, fc[e]) for e in faces]
    return items


def mini(d, cx, cy, s, coat, hair=None, bald=False, arm=0, skin=(250, 244, 232, 255), face='happy'):   # tiny doodle extra: cream head, dot eyes, brows, bean body
    d.rrect(cx - 50 * s, cy + 50 * s, cx + 50 * s, cy + 190 * s, 40 * s, fill=coat, outline=LINE, width=int(8 * s) + 2)
    if arm: d.stroke([(cx + 40 * s, cy + 90 * s), (cx + 80 * s, cy - 20 * s * arm)], LINE, int(8 * s) + 2); d.dot(cx + 80 * s, cy - 20 * s * arm, 14 * s, (255, 236, 214, 255))
    d.dot(cx, cy, 66 * s, skin); d.ellipse(cx, cy, 66 * s, 66 * s, outline=LINE, width=int(8 * s) + 2)
    if hair and not bald: d.chord(cx, cy - 20 * s, 68 * s, 50 * s, 180, 360, fill=hair, outline=LINE, width=int(7 * s) + 2)
    if bald and hair: [d.dot(cx + sg * 60 * s, cy - 4 * s, 22 * s, hair) for sg in (-1, 1)]
    for sg in (-1, 1):
        d.dot(cx + sg * 22 * s, cy + 2 * s, 8 * s, LINE)
        if face == 'angry': d.stroke([(cx + sg * 10 * s, cy - 16 * s), (cx + sg * 36 * s, cy - 28 * s)], LINE, int(7 * s) + 1)
        else: d.stroke([(cx + sg * 12 * s, cy - 22 * s), (cx + sg * 34 * s, cy - 26 * s)], LINE, int(6 * s) + 1)
    if face == 'laugh': d.chord(cx, cy + 22 * s, 20 * s, 18 * s, 0, 180, fill=(150, 40, 50, 255), outline=LINE, width=int(4 * s) + 1)
    elif face == 'shocked': d.ellipse(cx, cy + 30 * s, 9 * s, 12 * s, fill=(150, 40, 50, 255), outline=LINE, width=int(4 * s) + 1)
    else: d.arc(cx, cy + 26 * s, 16 * s, 10 * s, 20, 160, LINE, int(5 * s) + 1)


def fburst(d, cx, cy, r, col, n=14, w=16):                   # burst rays with sparkle tips (fireworks, impacts)
    for a in np.linspace(0, 6.28, n, endpoint=False):
        d.stroke([(cx + r * 0.25 * math.cos(a), cy + r * 0.25 * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], col, w); d.dot(cx + r * 1.08 * math.cos(a), cy + r * 1.08 * math.sin(a), w * 0.9, (255, 250, 220, 255))


def bubble(d, cx, cy, txt, size, col, fill=(255, 255, 255, 255), tail=-1):   # comic speech bubble with a tail
    f = ImageFont.truetype(SFONT, size); w = f.getlength(txt) / 2 + size * 0.7; h = size * 0.95
    d.poly([(cx + tail * w * 0.3, cy + h * 0.6), (cx + tail * w * 0.75, cy + h * 1.6), (cx + tail * w * 0.05, cy + h * 0.7)], fill=fill, outline=LINE, width=8)
    d.ellipse(cx, cy, w, h, fill=fill, outline=LINE, width=10); d.text(cx, cy, txt, size, col, font=SFONT)
