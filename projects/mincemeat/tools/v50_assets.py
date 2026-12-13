"""Shared helpers for videos 49-51 (Emu War, Boston molasses flood, Operation Mincemeat; batch 2026-12-13):
three NEW StopperText animations (frames = faces of the 'stop' card): balloon inflate, syrup drip, torn-paper rip."""
import math
import numpy as np
from PIL import Image
from b41_assets import *
from assets_base import bez
import b41_assets as B41
from b41_assets import _word, _paste, _plate
from v41_assets import _layout


def _h(lines, h): return h or (300 if len(lines) == 1 else 470)


def inflate(lines, k, face, side, plate, rim, w=1000, h=None, puff=(255, 255, 255, 255)):
    """balloon inflate: k=0 small, squeezed letters (55 %), k=1 overshoot (stretched 112 % tall) with puff lines, k=2 settled (100 %) with balloon shines"""
    h = _h(lines, h); d = _plate(w, h, plate, rim); sc = (0.55, 1.0, 1.0)[k]
    for kk, j, tok, sz, cx, cy in _layout(lines, w, h):
        im = _word(tok, max(24, int(sz * sc)), face, side)
        if k == 1: im = im.resize((im.width, int(im.height * 1.12)))
        _paste(d, im, cx, cy)
        if k == 2:
            f = sz / 140.0; d.ellipse(cx - 26 * f * len(tok) / 2, cy - 34 * f, 12 * f, 7 * f, fill=(255, 255, 255, 190))
    if k == 1:
        for a in np.linspace(0, 6.28, 14, endpoint=False): d.stroke([(w / 2 + (w / 2 - 40) * math.cos(a), h / 2 + (h / 2 - 30) * math.sin(a)), (w / 2 + (w / 2 - 6) * math.cos(a), h / 2 + (h / 2 - 4) * math.sin(a))], puff, 10)
    return d.out()


def drip(lines, k, face, side, plate, rim, syrup, w=1000, h=None, seed=3):
    """syrup drip: k=0 a glossy syrup band pours over the top edge (words not there yet), k=1 words land with long drips, k=2 settled, drips shorter with drops"""
    h = _h(lines, h); d = _plate(w, h, plate, rim); r = np.random.RandomState(seed); hi = tuple(min(255, int(c * 1.5)) for c in syrup[:3]) + (200,)
    if k == 0:
        pts = [(24, 24), (w - 24, 24)] + [(x, 70 + 60 * abs(math.sin(x * 0.013 + 1))) for x in range(w - 30, 20, -30)]
        d.poly(pts, fill=syrup, outline=LINE, width=10); [d.ellipse(x, 120 + 40 * r.rand(), 18, 40, fill=syrup) for x in range(80, w - 60, 150)]; d.ellipse(w * 0.3, 52, w * 0.18, 10, fill=hi)
        return d.out()
    for kk, j, tok, sz, cx, cy in _layout(lines, w, h):
        _paste(d, _word(tok, sz, face, side), cx, cy)
        f = ImageFont.truetype(SFONT, sz); L = f.getlength(tok)
        for q in range(max(1, len(tok) // 3)):
            x = cx - L / 2 + L * (q + 0.5) / max(1, len(tok) // 3) + r.randint(-12, 12); y0 = cy + sz * 0.38; ln = sz * (0.55 if k == 1 else 0.36) * (0.6 + 0.6 * r.rand())
            d.rrect(x - 9, y0 - 6, x + 9, y0 + ln, 9, fill=syrup, outline=LINE, width=5); d.ellipse(x, y0 + ln + 4, 15, 18, fill=syrup, outline=LINE, width=5); d.ellipse(x - 4, y0 + ln, 4, 6, fill=hi)
            if k == 2 and q % 2 == 0: d.ellipse(x + 3, y0 + ln + 40, 9, 11, fill=syrup, outline=LINE, width=4)
    return d.out()


def _edge(x0, h, seed, amp=26):
    r = np.random.RandomState(seed); return [(x0 + r.randint(-amp, amp) + (y - h / 2) * 0.18, y) for y in range(-10, h + 30, 34)]


def rip(lines, k, face, side, plate, rim, paper, stampc, w=1000, h=None, label='SECRET', seed=7):
    """torn-paper rip: k=0 a manila folder sheet with a red stamp covers the plate, k=1 torn halfway (jagged edge + curled lip), k=2 text revealed, scraps left at the corners"""
    h = _h(lines, h); d = _plate(w, h, plate, rim)
    if k >= 1:
        for kk, j, tok, sz, cx, cy in _layout(lines, w, h): _paste(d, _word(tok, sz, face, side), cx, cy)
    if k == 0:
        d.rrect(20, 20, w - 20, h - 30, 40, fill=paper, outline=LINE, width=12); [d.stroke([(70, y), (w - 70, y)], dk(paper, 0.88), 5) for y in range(90, h - 60, 56)]
        stampon_ = stamp(label, int(w * 0.66), stampc, 130, -8); d.im.alpha_composite(stampon_.resize((stampon_.width * 3, stampon_.height * 3)), (int((w - stampon_.width) * 1.5), int((h - stampon_.height) * 1.5 - 30)))
    elif k == 1:
        e = _edge(w * 0.5, h, seed); d.poly(e + [(w + 20, h + 30), (w + 20, -10)], fill=paper, outline=LINE, width=12)
        d.poly(e + [(x + 46, y) for x, y in reversed(e)], fill=dk(paper, 0.8), outline=LINE, width=8)
        [d.stroke([(x, y), (x + 10, y + 16)], (255, 255, 255, 120), 4) for x, y in e[::2]]
    else:
        for cx_, cy_, s_ in ((40, 40, 1), (w - 40, h - 50, -1)): d.poly([(cx_, cy_), (cx_ + s_ * 120, cy_ + s_ * 10), (cx_ + s_ * 70, cy_ + s_ * 46), (cx_ + s_ * 20, cy_ + s_ * 110)], fill=paper, outline=LINE, width=8)
    return d.out()


def stops(fn, L1, L2, L3, **kw):
    """faces of the 'stop' card: default = L1 finished (frame 0 readable), b0..b2 / c0..c2 = the escalations"""
    st = {'default': fn(L1, 2, **kw)}
    for k in range(3): st['b%d' % k] = fn(L2, k, **kw); st['c%d' % k] = fn(L3, k, **kw)
    return st


def emu(d, cx, cy, s, face='happy', run=0, col=(120, 100, 86, 255), neck=(130, 160, 200, 255)):
    """cute emu: shaggy round body, long blue neck, small round head with big dot eyes, three-toed stick legs (run: legs mid-stride)"""
    lc = (70, 60, 52, 255); W8 = int(12 * s) + 2
    for a, b in ((-1, run), (1, -run)):
        x0 = cx + a * 60 * s; d.stroke([(x0, cy + 150 * s), (x0 + b * 70 * s, cy + 330 * s), (x0 + b * 40 * s, cy + 440 * s)], lc, int(16 * s) + 2)
        fx_ = x0 + b * 40 * s; [d.stroke([(fx_, cy + 440 * s), (fx_ + dx * s, cy + 470 * s)], lc, int(12 * s) + 2) for dx in (-40, 0, 40)]
    d.ellipse(cx, cy, 250 * s, 190 * s, fill=col, outline=LINE, width=W8)
    for k in range(9): a = math.radians(200 + k * 17); d.arc(cx + 150 * s * math.cos(a), cy + 120 * s * math.sin(a) + 30 * s, 70 * s, 50 * s, 20, 160, dk(col, 0.75), int(8 * s) + 2)
    d.ellipse(cx - 70 * s, cy - 80 * s, 90 * s, 36 * s, fill=(255, 255, 255, 60))
    nx = cx + 150 * s; d.stroke(bez((cx + 120 * s, cy - 60 * s), (nx + 40 * s, cy - 150 * s), (nx - 10 * s, cy - 260 * s), (nx + 30 * s, cy - 360 * s)), LINE, int(64 * s) + 4)
    d.stroke(bez((cx + 120 * s, cy - 60 * s), (nx + 40 * s, cy - 150 * s), (nx - 10 * s, cy - 260 * s), (nx + 30 * s, cy - 360 * s)), neck, int(46 * s) + 2)
    hx, hy = nx + 40 * s, cy - 400 * s; d.ellipse(hx, hy, 105 * s, 95 * s, fill=neck, outline=LINE, width=W8); d.arc(hx - 20 * s, hy - 70 * s, 50 * s, 40 * s, 200, 340, dk(col, 0.7), int(14 * s) + 2)
    d.poly([(hx + 80 * s, hy - 10 * s), (hx + 170 * s, hy + 18 * s), (hx + 80 * s, hy + 40 * s)], fill=(250, 190, 90, 255), outline=LINE, width=int(8 * s) + 2)
    from pd_assets import eyes as pe
    pe(d, hx + 5 * s, hy - 10 * s, 0.55 * s, face)


def ghost(d, cx, cy, s, face='happy', cap=(30, 40, 80, 255), halo=(255, 220, 90, 255)):
    """cute ghost of the fake major: round sheet body with a wavy hem, a navy officer cap, a golden halo"""
    d.ellipse(cx, cy - 520 * s, 170 * s, 40 * s, outline=halo, width=int(22 * s) + 2)
    pts = [(cx - 260 * s, cy + 280 * s)] + [(cx - 260 * s + k * 65 * s, cy + (280 + (40 if k % 2 else 0)) * s) for k in range(9)] + [(cx + 260 * s, cy - 60 * s)]
    d.poly(pts + [(cx + 230 * s, cy - 250 * s), (cx, cy - 360 * s), (cx - 230 * s, cy - 250 * s), (cx - 260 * s, cy - 60 * s)], fill=(250, 250, 255, 255), outline=LINE, width=int(14 * s) + 2)
    d.ellipse(cx, cy - 120 * s, 260 * s, 250 * s, fill=(250, 250, 255, 255)); d.arc(cx, cy - 120 * s, 260 * s, 250 * s, 190, 350, LINE, int(14 * s) + 2)
    d.ellipse(cx + 120 * s, cy - 40 * s, 60 * s, 160 * s, fill=(220, 226, 240, 255))
    d.rrect(cx - 200 * s, cy - 400 * s, cx + 200 * s, cy - 300 * s, 30 * s, fill=cap, outline=LINE, width=int(12 * s) + 2); d.chord(cx, cy - 300 * s, 230 * s, 50 * s, 0, 180, fill=(20, 24, 40, 255), outline=LINE, width=int(10 * s) + 2)
    d.dot(cx, cy - 350 * s, 26 * s, (230, 190, 60, 255))
    from pd_assets import eyes as pe
    pe(d, cx, cy - 130 * s, 0.9 * s, face); d.ellipse(cx - 150 * s, cy - 40 * s, 44 * s, 24 * s, fill=(255, 170, 190, 120)); d.ellipse(cx + 150 * s, cy - 40 * s, 44 * s, 24 * s, fill=(255, 170, 190, 120))
