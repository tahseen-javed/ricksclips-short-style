"""Shared helpers for videos 37-40 (sliced-bread ban, cotton candy dentist, Alaska purchase, Paul Revere): new hats (baker toque,
1940s polka kerchief, garrison cap, straw boater, dentist head mirror, fur ushanka, prospector slouch hat, colonial tricorn), new bodies
(baker jacket + apron, polka dress, 1943 official uniform, dentist tunic, candy-stripe vest, fur parka, flannel + suspenders, colonial coat,
toy-soldier regular) and new StopperText animations: words falling + stacking, typewriter + bang, scratch-off, RGB glitch split."""
import os, math
import numpy as np
from v33_assets import *
import v33_assets as V33
from PIL import ImageFont, Image

HATS6 = ('toque', 'kerchief', 'garrison', 'boater', 'headmirror', 'ushanka', 'prospector', 'tricorn')
NEWB6 = ('baker', 'polka', 'official', 'dentist', 'candy', 'furcoat', 'flannel', 'colonial', 'regular', 'frock')


def head(char, expr):
    c = LA.NEW[char]; x = c.get('xhat6'); im = V33.head(char, expr)
    if not x: return im
    d = Draw(im.width, im.height); cx, cy, R = H['cx'], H['hcy'], H['R']; hc = c.get('hatc', (200, 60, 60, 255))
    if x == 'toque':                                         # tall pleated baker's toque: three puffs on a pleated band
        for k in (-1, 0, 1): d.ellipse(cx + k * 78, cy - R + 6 - (14 if k == 0 else 0), 74, 70, fill=WT, outline=LINE, width=12)
        for k in (-1, 0, 1): d.dot(cx + k * 78, cy - R + 14 - (14 if k == 0 else 0), 58, WT)
        d.rrect(cx - R + 34, cy - R + 50, cx + R - 34, cy - R + 124, 18, fill=WT, outline=LINE, width=12); [d.stroke([(cx + k * 46, cy - R + 62), (cx + k * 46, cy - R + 112)], (220, 220, 228, 255), 6) for k in range(-3, 4)]
    elif x == 'kerchief':                                    # 1940s polka-dot head kerchief with a top knot
        d.chord(cx, cy - R + 112, R + 14, R + 4, 180, 360, fill=hc, outline=LINE, width=14); [d.dot(cx + a, cy - R + b, 12, WT) for a, b in ((-110, 70), (-40, 40), (40, 30), (110, 64), (-80, 100), (70, 96), (0, 80))]
        for sg in (-1, 1): d.ellipse(cx + sg * 46, cy - R - 6, 48, 28, fill=hc, outline=LINE, width=10)
        d.dot(cx, cy - R - 4, 22, dk(hc, 0.8))
    elif x == 'garrison':                                    # flat 1940s garrison cap with a gold badge
        d.poly([(cx - R + 10, cy - R + 92), (cx - R + 50, cy - R + 24), (cx + R - 50, cy - R + 34), (cx + R - 10, cy - R + 92)], fill=hc, outline=LINE, width=12)
        d.stroke([(cx - R + 30, cy - R + 78), (cx + R - 30, cy - R + 78)], dk(hc, 0.75), 8); d.dot(cx - 80, cy - R + 60, 16, YEL)
    elif x == 'boater':                                      # flat straw boater with a striped ribbon
        d.ellipse(cx, cy - R + 92, R + 70, 28, fill=(240, 210, 130, 255), outline=LINE, width=12); d.rrect(cx - R + 40, cy - R + 10, cx + R - 40, cy - R + 92, 14, fill=(240, 210, 130, 255), outline=LINE, width=12)
        d.rect(cx - R + 46, cy - R + 50, cx + R - 46, cy - R + 80, hc); [d.rect(x_, cy - R + 50, x_ + 16, cy - R + 80, WT) for x_ in range(int(cx - R + 60), int(cx + R - 60), 44)]
    elif x == 'headmirror':                                  # dentist's head mirror on a band, a big shiny disc
        d.stroke([(cx - R + 14, cy - R + 104), (cx, cy - R + 82), (cx + R - 14, cy - R + 104)], (70, 70, 84, 255), 20)
        d.dot(cx, cy - R + 50, 60, (226, 236, 246, 255)); d.ellipse(cx, cy - R + 50, 60, 60, outline=LINE, width=10); d.dot(cx, cy - R + 50, 16, (60, 60, 70, 255)); d.ellipse(cx - 22, cy - R + 30, 18, 10, fill=(255, 255, 255, 230))
    elif x == 'ushanka':                                     # round fur hat with a fluffy band and ear flaps
        for sg in (-1, 1): d.rrect(cx + sg * (R - 6) - 46, cy - 50, cx + sg * (R - 6) + 46, cy + 80, 36, fill=c.get('fur', (240, 236, 226, 255)), outline=LINE, width=10)
        d.chord(cx, cy - R + 110, R + 10, R + 10, 180, 360, fill=hc, outline=LINE, width=14); d.rrect(cx - R - 16, cy - R + 70, cx + R + 16, cy - R + 132, 30, fill=c.get('fur', (240, 236, 226, 255)), outline=LINE, width=12)
        d.dot(cx, cy - R + 30, 20, YEL); d.ellipse(cx, cy - R + 30, 20, 20, outline=LINE, width=6)
    elif x == 'prospector':                                  # dented floppy prospector hat with a band and a feather tip
        d.ellipse(cx, cy - R + 96, R + 80, 34, fill=hc, outline=LINE, width=12); d.chord(cx, cy - R + 96, R - 26, R - 10, 180, 360, fill=hc, outline=LINE, width=12)
        d.stroke([(cx - 30, cy - R + 20), (cx, cy - R + 44), (cx + 30, cy - R + 20)], dk(hc, 0.7), 8); d.rect(cx - R + 32, cy - R + 64, cx + R - 32, cy - R + 86, dk(hc, 0.6))
    elif x == 'tricorn':                                     # colonial tricorn with gold trim
        pts = [(cx - R - 54, cy - R + 26), (cx - R + 20, cy - R + 84), (cx, cy - R + 128), (cx + R - 20, cy - R + 84), (cx + R + 54, cy - R + 26), (cx, cy - R + 54)]
        d.chord(cx, cy - R + 96, R - 24, R - 20, 180, 360, fill=hc, outline=LINE, width=12); d.poly(pts, fill=hc, outline=LINE, width=12); d.stroke(pts[:5], YEL, 8); d.dot(cx, cy - R + 100, 14, (250, 250, 250, 255))
    im.alpha_composite(d.out()); return im


def body(char):
    c = LA.NEW[char]; bs = c['body']
    if bs not in NEWB6: return V33.body(char)
    LA.NEW['_tmp'] = dict(c, body='plain'); im = LA.body('_tmp'); d = Draw(im.width, im.height); x0, y0, x1, y1, r = 85, 458, 375, 800, 115
    mask = Draw(d.w, d.h); mask.rrect(x0, y0, x1, y1, r, fill=WHITE); t = Draw(d.w, d.h); base = c['suit']; ac = c.get('acc', RED)
    if bs == 'baker':                                        # white double-breasted baker jacket, flour-dusted apron, rolling-pin pocket
        t.rect(85, 452, 375, 800, WT); [t.dot(x, y, 9, (200, 200, 210, 255)) for x in (190, 270) for y in (510, 570)]; t.rrect(130, 620, 330, 800, 20, fill=ac); [t.dot(x, y, 7, (255, 255, 255, 200)) for x, y in ((170, 680), (260, 650), (300, 720), (200, 760))]
        t.rrect(150, 700, 250, 730, 14, fill=(210, 160, 100, 255))
    elif bs == 'polka':                                      # 1940s polka-dot dress, white collar, belt
        [t.dot(x, y, 12, WT) for x in range(110, 380, 50) for y in range(500 + (x // 50 % 2) * 25, 800, 50)]; t.poly([(170, 452), (290, 452), (230, 510)], fill=WT); t.rect(85, 640, 375, 668, dk(base, 0.6))
    elif bs == 'official':                                   # 1943 official uniform: tie, pocket flaps, brass buttons, a clipboard
        t.poly([(206, 452), (254, 452), (244, 600), (230, 616), (216, 600)], fill=ac); [t.rrect(x, 540, x + 70, 580, 8, fill=dk(base, 0.8)) for x in (110, 280)]; [t.dot(230, y, 9, YEL) for y in (650, 710)]
        t.rrect(290, 620, 370, 740, 8, fill=(230, 200, 150, 255)); t.rect(305, 640, 355, 700, WT)
    elif bs == 'dentist':                                    # white dentist tunic: side buttons, a tooth badge
        t.rect(85, 452, 375, 800, WT); [t.dot(300, y, 9, (160, 200, 230, 255)) for y in (520, 580, 640, 700)]; t.dot(150, 560, 30, ac); t.ellipse(150, 560, 30, 30, outline=LINE, width=5)
        t.poly([(136, 548), (164, 548), (160, 574), (150, 566), (140, 574)], fill=WT)
    elif bs == 'candy':                                      # candy-striped vest with a big bow tie
        [t.rect(x, 452, x + 26, 800, WT if (x // 26) % 2 else ac) for x in range(85, 375, 26)]; t.poly([(196, 466), (230, 486), (196, 506)], fill=c.get('bow', (60, 160, 230, 255))); t.poly([(264, 466), (230, 486), (264, 506)], fill=c.get('bow', (60, 160, 230, 255)))
    elif bs == 'furcoat':                                    # fur-trimmed parka, toggles
        t.rrect(85, 452, 375, 520, 30, fill=(245, 240, 230, 255)); t.rect(214, 452, 246, 800, (245, 240, 230, 255)); [t.rrect(180, y, 280, y + 16, 8, fill=(120, 80, 50, 255)) for y in (580, 660, 740)]
    elif bs == 'flannel':                                    # plaid flannel shirt + suspenders
        [t.stroke([(x, 452), (x, 800)], dk(base, 0.7), 12) for x in range(110, 380, 60)]; [t.stroke([(85, y), (375, y)], dk(base, 0.7), 12) for y in range(480, 800, 60)]
        for x in (160, 300): t.stroke([(x, 452), (x, 800)], ac, 22)
    elif bs == 'colonial':                                   # colonial coat: wide lapels, cream waistcoat, white cravat, gold buttons
        t.poly([(170, 452), (290, 452), (300, 800), (160, 800)], fill=(246, 236, 210, 255)); t.poly([(196, 452), (264, 452), (230, 540)], fill=WT); [t.dot(230, y, 9, YEL) for y in (580, 640, 700, 760)]
        for sg in (-1, 1): t.poly([(230 + sg * 40, 452), (230 + sg * 120, 470), (230 + sg * 70, 620)], fill=dk(base, 0.8))
    elif bs == 'frock':                                      # 1860s statesman frock coat: big cream cravat, waistcoat, gold watch chain
        t.poly([(176, 452), (284, 452), (294, 780), (166, 780)], fill=dk(base, 0.7)); t.ellipse(230, 490, 60, 40, fill=(250, 244, 226, 255)); t.poly([(200, 500), (260, 500), (230, 590)], fill=(250, 244, 226, 255)); t.arc(230, 680, 54, 30, 0, 180, YEL, 6)
    elif bs == 'regular':                                    # toy-soldier regular: red coat, white cross belts, gold buttons
        t.stroke([(100, 470), (360, 790)], WT, 30); t.stroke([(360, 470), (100, 790)], WT, 30); t.dot(230, 630, 22, YEL); [t.dot(x, y, 9, YEL) for x in (150, 310) for y in (540, 720)]
    d.clip(t, mask); d.rrect(x0, y0, x1, y1, r, outline=LINE, width=H['lw']); im.alpha_composite(d.out()); return im


def build_cast6(names, faces=('happy', 'shocked')):
    for n in names:
        c = LA.NEW[n]
        if c.get('xhat') in HATS6: c['xhat6'] = c.pop('xhat')
        elif c.get('xhat') in HATS5: c['xhat5'] = c.pop('xhat')
        elif c.get('xhat') in ('stovepipe', 'coonskin', 'kepi', 'straw', 'headphones', 'pilot', 'homburg', 'feather', 'hardhat', 'beret', 'fedora', 'newsboy'): c['xhat2'] = c.pop('xhat')
    B.human_head, B.human_body = head, body; items = []
    for ch in names: layers, fc = B.build_human(ch); items += [(ch + ' ' + e, fc[e]) for e in faces]
    return items


# ------------------------------------------------------------------ StopperText animations (frames = faces of the 'stop' card)
def _plate(w, h, plate, rim):
    d = Draw(w, h); d.rrect(14, 24, w - 14, h - 6, 52, fill=dk(plate, 0.6)); d.rrect(10, 10, w - 10, h - 22, 52, fill=plate, outline=LINE, width=16)
    d.rrect(36, 36, w - 36, h - 48, 36, outline=rim, width=8); d.ellipse(w * 0.3, 46, w * 0.22, 12, fill=(255, 255, 255, 70)); return d


def stopper_units(lines, n, face, side, plate, rim, w=1000, h=None, unit='word', drop=0, cursor=False, extra=None):
    """glossy 3D stopper with only the first n words (or chars) drawn; the newest one hangs `drop` px higher (falling in); cursor = typewriter bar"""
    h = h or (300 if len(lines) == 1 else 470); d = _plate(w, h, plate, rim); k0, last = 0, None
    for k, ln in enumerate(lines):
        sz = fitf(ln, 190 if len(lines) == 1 else 140, w - 130); cy = (h - 22) * (0.5 if len(lines) == 1 else (0.3, 0.7)[k]); f = ImageFont.truetype(SFONT, sz); L = f.getlength(ln); x0 = w / 2 - L / 2
        parts, i = [], 0
        for tok in (ln.split(' ') if unit == 'word' else list(ln)):
            parts.append((i, tok)); i += len(tok) + (1 if unit == 'word' else 0)
        for j, (i, tok) in enumerate(parts):
            idx = k0 + j
            if idx >= n or tok.strip() == '': continue
            cx = x0 + f.getlength(ln[:i]) + f.getlength(tok) / 2; word3d(d, cx, cy - (drop if idx == n - 1 else 0), tok, sz, face, side); last = (x0 + f.getlength(ln[:i + len(tok)]), cy, sz)
        k0 += len(parts)
    if cursor and last: d.rrect(last[0] + 10, last[1] - last[2] * 0.4, last[0] + 26, last[1] + last[2] * 0.4, 6, fill=face, outline=LINE, width=5)
    if extra: extra(d, w, h)
    return d.out()


def nunits(lines, unit='word'): return sum(len(l.split(' ')) if unit == 'word' else len(l) for l in lines)


def burst(col):                                              # comic BANG burst lines around the plate (for the typewriter ending)
    def ex(d, w, h):
        for a in np.linspace(0, 6.28, 16, endpoint=False):
            r0, r1 = 0.5 * min(w, h) * 0.9, 0.5 * min(w, h) * 1.15; d.stroke([(w / 2 + r0 * math.cos(a) * w / h * 0.9, h / 2 + r0 * math.sin(a)), (w / 2 + r1 * math.cos(a) * w / h * 0.9, h / 2 + r1 * math.sin(a))], col, 10)
    return ex


def scratch(im, frac, coin=(255, 200, 40, 255), seed=4):
    """silver scratch-off coating over a stopper; frac = share already scratched away (left to right), a coin rides the edge"""
    im = im.copy(); w, h = im.size
    if frac >= 1: return im
    d = Draw(w, h); r = np.random.RandomState(seed); xe = 50 + (w - 100) * frac
    edge = [(xe + r.randint(-26, 27), y) for y in range(46, h - 56, 34)]
    d.poly([(xe, 40)] + edge + [(xe, h - 60), (w - 34, h - 60), (w - 34, 40)], fill=(188, 194, 208, 255), outline=LINE, width=8)
    for _ in range(36): x, y = r.randint(int(xe) + 20, w - 50), r.randint(60, h - 80); d.stroke([(x, y), (x + 26, y + 10)], (232, 236, 244, 255), 5)
    if frac == 0: d.text(w / 2, h / 2 - 10, 'SCRATCH!', 96, (120, 124, 140, 255), stroke=5, stroke_fill=LINE)
    if frac > 0: d.dot(xe, h / 2 + 40, 64, coin); d.ellipse(xe, h / 2 + 40, 64, 64, outline=LINE, width=8); d.text(xe, h / 2 + 40, '$', 80, dk(coin, 0.6))
    im.alpha_composite(d.out()); return im


def glitch(im, k, seed=1):
    """RGB glitch split: magenta + cyan ghosts shifted sideways, a few displaced slices; k = strength (0 = clean)"""
    if k <= 0: return im
    w, h = im.size; a = im.split()[3]; out = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dx = int(26 * k)
    for col, off in (((255, 40, 120), -dx), ((40, 230, 255), dx)):
        g = Image.new('RGBA', (w, h), col + (255,)); g.putalpha(a.point(lambda v: int(v * 0.8))); out.paste(g, (off, 0), g)
    base = im.copy(); r = np.random.RandomState(seed)
    for _ in range(int(3 + 4 * k)):
        y = r.randint(0, h - 60); hh = r.randint(16, 56); band = im.crop((0, y, w, y + hh)); base.paste((0, 0, 0, 0), (0, y, w, y + hh)); base.paste(band, (int(r.randint(-60, 61) * k), y), band)
    out.paste(base, (0, 0), base); return out
