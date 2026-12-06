"""Shared helpers for videos 41-44 (Frisbee pie tin, Wisconsin margarine, Franklin turkey, Mr. Potato Head):
new StopperText animations (frames = faces of the 'stop' card): knocked-over words, breaking-news ticker, stamp press, split-flap board."""
import math
import numpy as np
from PIL import ImageFont, Image
from v37_assets import *


def _word(tok, sz, face, side):                              # one glossy 3D word on its own transparent canvas (3x supersampled image)
    f = ImageFont.truetype(SFONT, sz); L = int(f.getlength(tok)) + 70; d = Draw(L, int(sz * 1.7)); word3d(d, L / 2, sz * 0.85, tok, sz, face, side); return d.im


def _paste(d, im, cx, cy):                                   # paste a 3x image centred on logical (cx, cy), clipping allowed
    lay = Image.new('RGBA', d.im.size, (0, 0, 0, 0)); lay.paste(im, (int(cx * 3 - im.width / 2), int(cy * 3 - im.height / 2)), im); d.im.alpha_composite(lay)


def _layout(lines, w, h):
    for k, ln in enumerate(lines):
        sz = fitf(ln, 190 if len(lines) == 1 else 140, w - 130); cy = (h - 22) * (0.5 if len(lines) == 1 else (0.3, 0.7)[k]); f = ImageFont.truetype(SFONT, sz)
        x = w / 2 - f.getlength(ln) / 2
        for j, tok in enumerate(ln.split(' ')):
            yield k, j, tok, sz, x + f.getlength(tok) / 2, cy
            x += f.getlength(tok + ' ')


def knock(lines, ang, face, side, plate, rim, w=1000, h=None, extra=None):
    """knocked-over words: every word tipped by ang degrees (alternating sides) and sagging; ang 0 = upright"""
    h = h or (300 if len(lines) == 1 else 470); d = _plate(w, h, plate, rim)
    for k, j, tok, sz, cx, cy in _layout(lines, w, h):
        a = ang * (1 if (j + k) % 2 else -0.75); im = _word(tok, sz, face, side)
        if a: im = im.rotate(a, resample=Image.BICUBIC, expand=True)
        _paste(d, im, cx + a * 0.6, cy + abs(a) * 0.55)
    if extra: extra(d, w, h)
    return d.out()


def ticker(lines, band, off, face, side, plate, rim, w=1000, h=None, label='BREAKING NEWS', lab=(230, 30, 50, 255), slide=0):
    """breaking-news stopper: red label tab, glossy headline (slides in from the right by `slide` px), scrolling ticker band (offset `off`)"""
    h = h or 560; d = _plate(w, h, plate, rim); d.rrect(40, -4, 470, 86, 22, fill=lab, outline=LINE, width=10); d.text(255, 42, label, 52, WHITE, font=SFONT, stroke=4, stroke_fill=LINE)
    for k, ln in enumerate(lines):
        sz = fitf(ln, 150, w - 130); cy = 175 + k * 150; word3d(d, w / 2 + slide, cy, ln, sz, face, side)
    d.rrect(30, h - 150, w - 30, h - 56, 18, fill=(250, 246, 236, 255), outline=LINE, width=8)
    f = ImageFont.truetype(SFONT, 56); unit = band + '   *   '; L = f.getlength(unit); x = 60 - (off % L)
    while x < w - 40:
        d.text(x + L / 2, h - 103, unit, 56, (30, 34, 60, 255), font=SFONT); x += L
    d.rect(0, h - 154, 34, h - 50, plate); d.rect(w - 34, h - 154, w, h - 50, plate); return d.out()


def press(lines, k, ink, face, side, plate, rim, w=1000, h=None, handle=(120, 70, 40, 255)):
    """stamp press: k=0 the rubber stamp hovers (plate empty), k=1 slammed down (squashed handle, ink splats), k=2 text stamped, stamp gone"""
    h = h or (300 if len(lines) == 1 else 470); d = _plate(w, h, plate, rim)
    if k >= 1:
        for kk, j, tok, sz, cx, cy in _layout(lines, w, h): _paste(d, _word(tok, sz, face, side).rotate(-4, resample=Image.BICUBIC, expand=True), cx, cy)
        r = np.random.RandomState(5); [d.dot(r.randint(60, w - 60), r.choice([r.randint(40, 90), r.randint(h - 120, h - 60)]), r.randint(6, 16), ink) for _ in range(14)]
    if k in (0, 1):
        y0 = -120 if k == 0 else 40; sq = 1.0 if k == 0 else 0.7
        d.rrect(w * 0.18, y0 + 150 * sq, w * 0.82, y0 + 230 * sq, 24, fill=dk(handle, 0.8), outline=LINE, width=12); d.rrect(w * 0.42, y0, w * 0.58, y0 + 160 * sq, 30, fill=handle, outline=LINE, width=12)
        d.ellipse(w * 0.5, y0, 110, 60 * sq, fill=handle, outline=LINE, width=12); d.ellipse(w * 0.46, y0 - 14, 40, 14, fill=(255, 255, 255, 90))
        if k == 1: [d.stroke([(w * 0.5 + 520 * math.cos(a), 250 + 220 * math.sin(a)), (w * 0.5 + 600 * math.cos(a), 250 + 260 * math.sin(a))], ink, 12) for a in np.linspace(0, 6.28, 12, endpoint=False)]
    return d.out()


def flap(lines, n, face, plate, rim, w=1000, h=None, tile=(34, 36, 48, 255), seed=1):
    """split-flap board: every character on a dark flap tile; the first n characters show their final glyph, the rest a random one (mid-flip)"""
    h = h or (300 if len(lines) == 1 else 470); d = _plate(w, h, plate, rim); r = np.random.RandomState(seed); i = 0; AL = 'ABCDEFGHJKLMNPRSTUVWXYZ0123456789'
    for k, ln in enumerate(lines):
        cw = min(110, (w - 120) / max(1, len(ln))); cy = (h - 22) * (0.5 if len(lines) == 1 else (0.3, 0.7)[k]); x0 = w / 2 - cw * len(ln) / 2; sz = int(cw * 1.25)
        for j, ch in enumerate(ln):
            x = x0 + j * cw
            if ch != ' ':
                d.rrect(x + 4, cy - cw * 0.78, x + cw - 4, cy + cw * 0.78, 12, fill=tile, outline=LINE, width=6); g = ch if i < n else AL[r.randint(len(AL))]
                d.text(x + cw / 2, cy + 4, g, sz, face if i < n else (150, 150, 170, 255), font=SFONT); d.stroke([(x + 6, cy), (x + cw - 6, cy)], (10, 10, 16, 255), 5)
            i += 1
    return d.out()
