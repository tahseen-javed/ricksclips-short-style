#!/usr/bin/env python3
"""Generate short.json (and the word-cued music) for video 47: Kinder Surprise eggs are illegal in America.
usage: build_short.py <project folder>
Seven sets 70 units apart: HK deep-teal customs hall (hook + loop: the foil egg under an ILLEGAL stamp; stamp-press StopperText), LW 1938 law library,
NR lilac toy nursery, BD desert border checkpoint, WH indigo seizure warehouse, AP periwinkle airport terminal, ST lime-teal store aisle.
Shots 0.7-1.9 s, every neighbour a different move. Open loop: WHY THE TOY? -> the 1938 law, then the egg cracks open."""
import json, os, sys, subprocess, math
import scene_base as base
from scene_base import *

base.X.clear(); base.X.update(HK=0, LW=70, NR=140, BD=210, WH=280, AP=350, ST=420)
DURATION = round(WORDS["words"][-1]["t1"] + 0.25, 2)       # the video ends 0.25 s after the last spoken word (loop)
HERE = os.path.dirname(os.path.abspath(__file__)); PARK = base.PARK
ASP = json.load(open(os.path.join(P, "aspect.json")))


def put(cid, name, at, h, face="default", **kw):
    chars.append(dict(id=cid, puppet="puppets/" + name, pos=at, height=h, face=face, **kw))


def rel(s, phrase):                                          # the first match at or after the shot start (repeated words!)
    t0 = 0.0 if s["start"] == 0 else say(s["_phrase"]); k = 1
    while True:
        t = say("%s#%d" % (phrase, k))
        if t >= t0 - 0.01: return round(t - t0, 3)
        k += 1


def room(loc, wallc, img, floor, rep=(4, 4), sidec=None):
    box(loc, 0, 0, -1, [12, 0.06, 10], texture=floor, repeat=list(rep)); box(loc, 0, 0, -5, [12, 6.2, 0.3], color=wallc)
    for sg in (-1, 1): box(loc, sg * 5.85, 0, -1, [0.3, 6.2, 10], color=sidec or wallc)
    plane(loc, img, 0, 0.06, -4.82, 11, 5.04)


SIGNS = []


def sign(nm, loc, plane_, rect, W=2400, Hh=1100):
    (x, y, z, pw, ph), (a, b, c, d) = plane_, rect; X0 = base.X[loc] + x
    SIGNS.append((nm, [[X0 + (u / W - 0.5) * pw, y + ph * (1 - v / Hh), z + 0.02] for u in (a, c) for v in (b, d)]))


# ================================================================== SETS
def yard(loc, img, floor, w=16, rep=(8, 8)):
    plane(loc, img, 0, -0.2, -6.5, w, round(w * 1100 / 2400, 3)); box(loc, 0, 0, -1, [w, 0.04, 12], texture=floor, repeat=list(rep))


yard("HK", "counter.png", "ctrfl.jpg"); box("HK", 0.0, 0.0, -3.0, [1.9, 0.42, 1.1], color="#e8742a")
yard("LW", "library.png", "libfl.jpg")
yard("NR", "nursery.png", "nurfl.jpg")
yard("BD", "border.png", "borderfl.jpg")
yard("WH", "warehouse.png", "whfl.jpg")
yard("AP", "terminal.png", "termfl.jpg")
yard("ST", "store.png", "storefl.jpg")

# ================================================================== CHARACTERS (cards + background decor carry "_" in the id: not frame-checked; hero props are)
put("heroH", "hero", pos("HK", 0.0, 0.44, -3.0), 1.3); put("chocoH", "choco", pos("HK", 4.2, 0.04, -2.9), 1.2); put("toyH", "toy", pos("HK", -4.2, 0.04, -2.9), 1.3)
put("lawL", "law", pos("LW", 0.0, 0.04, -3.0), 1.4); put("xrayL", "xray", pos("LW", 3.6, 0.04, -2.9), 1.4); put("secretL", "secret", pos("LW", -3.6, 0.04, -2.9), 1.4)
human("ottN", "ott", pos("NR", -0.9, 0.04, -2.4), face="happy", h=1.5); put("warnN", "warn", pos("NR", 2.6, 0.04, -2.9), 1.4)
human("pipB", "pip", pos("BD", -0.9, 0.04, -2.4), face="happy", h=1.5); put("scanB", "scan", pos("BD", 2.8, 0.04, -3.0), 1.3)
put("pileW", "pile", pos("WH", 0.0, 0.04, -3.0), 1.4)
human("tiaA", "tia", pos("AP", -0.9, 0.04, -2.4), face="happy", h=1.5); put("ticketA", "ticket", pos("AP", 2.8, 0.04, -2.9), 1.3); put("bagA", "bag", pos("AP", -3.8, 0.04, -2.9), 1.2)
put("shelfS", "shelf", pos("ST", 0.0, 0.04, -3.0), 1.4); put("joyS", "joy", pos("ST", 3.4, 0.04, -2.9), 1.3)
# ================================================================== SHOTS
SH = {c["id"]: c["height"] for c in chars}
N_ = [0]; REQ = []; SNAPC = []; FXC = []; LOC = {}


def ease(s, tl): u = min(1.0, max(0.0, tl / s["_dur"])); return 1 - (1 - u) ** 2      # stage.js arc easing
def yaw_at(s, tl): return s["yaw"] + (s.get("yawTo", s["yaw"]) - s["yaw"]) * ease(s, tl)
def pitch_at(s, tl): return s["pitch"] + (s.get("pitchTo", s["pitch"]) - s["pitch"]) * ease(s, tl)


def card(s, at, who, dy=0.25, dx=0.0, dz=0.3):
    (ax, ay, az), d = s["anchor"], s["distance"]; y = math.radians(yaw_at(s, at)); w = dx * 0.41 * d
    p_ = [round(ax + w * math.cos(y) + dz * math.sin(y), 3), round(ay + dy * 0.728 * d - SH[who] / 2, 3), round(az - w * math.sin(y) + dz * math.cos(y), 3)]
    if at <= 0.001 and s is shots[0]: next(c for c in chars if c["id"] == who)["pos"] = p_    # HOOK LAW: the hook sign is already up at frame 0
    show(s, at, who, p_, hop=0 if (at <= 0.001 and s is shots[0]) else 0.12)
    if not who.startswith("stop"): act(s, at, who, pop=1.25 if (at <= 0.001 and s is shots[0]) else 1)     # every card pops in with an ease-out-back overshoot


def tag(s, at, name, dy=0.25, dx=0.0, dz=0.3, wf=0.24, hf=0.17, tilt=0):
    N_[0] += 1; cid = "%s_%d" % (name, N_[0]); c = dict(id=cid, puppet="puppets/" + name, pos=PARK, height=0.1, face="default")
    if tilt: c["pose"] = dict(head=tilt)
    chars.append(c); s["_tags"].append(cid); REQ.append((s, at, cid, name, dy, dx, dz, wf, hf, c)); return cid


def S(start, loc, anchor, dist, yaw, pitch=4, zoom=8, pan=(0, 0), **kw):
    s = shot(start, anchor=pos(loc, *anchor), dist=dist, yaw=yaw, pitch=pitch, zoom=zoom, pan=pan)
    s["_tags"] = []; s["pan"] = [v * 5 for v in s["pan"]]; s["out"] = "dissolve"; s["outDur"] = 0.4; s["glide"] = "dolly"; s.update(kw); LOC[id(s)] = loc; return s


def crane(start, loc, anchor, dist, yaw0, yaw1, p0=30, p1=6, **kw):        # 3D crane: from high above, swinging round and down to eye level
    return S(start, loc, anchor, dist, yaw0, pitch=p0, zoom=8, yawTo=yaw1, pitchTo=p1, **kw)


def ft(s, who, seq): s.setdefault("_ft", []).append((who, seq))
def snap(s, t, z=25): SNAPC.append((s, t, z))
def cfx(s, t, typ, on, dur=0.9): FXC.append((s, t, typ, on, dur))


def T(s, name, at=0.05, dy=0.31, wf=0.56, **kw): return tag(s, at, name, dy, wf=wf, **kw)
def swap(s, old, t, name, **kw): hide(s, t - 0.02, old); return T(s, name, t, **kw)
def blink(s, who, t0, t1, step=0.3):
    t, k = t0, 0
    while t < t1: act(s, round(t, 3), who, face="b" if k % 2 == 0 else "default"); t += step; k += 1


HOOK = dict(anchor=(0.0, 1.1, -3.0), dist=6.0, yaw=-8, pitch=6)
CAPX = dict(wordsPer=1, accent="#ff2e4d", accentFrom=say("Send"), holdLast=True, accentWords=["kinder", "surprise", "illegal", "america", "chocolate", "fine", "toy", "crime", "law", "1938", "bans", "hidden", "small",
            "parts", "border", "agents", "contraband", "seized", "traveler", "dollars", "egg", "joy", "separately", "secret", "abroad"])
def STOP(s, face, at=0.0, k=None, shake=None):                 # StopperText: a stamp-press plate, re-placed in every hook shot, stamped by face
    cid = T(s, "stop", at=at, dy=0.35, wf=0.62, hf=0.24); act(s, at, cid, face=face)
    if k: act(s, at, cid, pop=k)
    if shake: act(s, at, cid, shake=shake)
    return cid
def PRESS(s, c, t0, pre):                                      # the rubber stamp hovers, slams down (shake), lifts away leaving the new line
    act(s, t0, c, face=pre + "0"); act(s, t0 + 0.1, c, face=pre + "1", shake=0.5); act(s, t0 + 0.22, c, face=pre + "2", pop=1.15)
# ---- Kinder Surprise eggs are illegal in America.
s = S("0", "HK", zoom=10, **HOOK); c = STOP(s, "default", 0.0, k=1.2, shake=0.2); act(s, 0.0, "heroH", shake=0.4)
s = S("illegal in", "HK", (0.0, 1.1, -3.0), 5.8, 12, pitch=6, yawTo=2, zoom=4, type="macro", dof=dict(focus="heroH", blur=0.4)); c = STOP(s, "default"); act(s, 0.05, "heroH", pop=1.15, shake=0.5); snap(s, 0.05, 10)
# ---- The chocolate is fine. The toy is the crime.
s = S("The chocolate", "HK", (4.2, 0.8, -2.9), 5.6, -10, pitch=6, yawTo=0, zoom=4); c = STOP(s, "default"); PRESS(s, c, 0.0, "b"); act(s, rel(s, "fine"), "chocoH", pop=1.15, shake=0.5)
s = S("The toy is", "HK", (-4.2, 0.85, -2.9), 5.2, 8, pitch=6, zoom=12, type="macro", dof=dict(focus="toyH", blur=0.5)); c = STOP(s, "b2"); PRESS(s, c, rel(s, "crime") - 0.3, "c"); act(s, rel(s, "crime"), "toyH", pop=1.2, shake=0.6)
# ---- A law from 1938 bans candy with a non-food object hidden inside.
s = crane("A law from", "LW", (0.0, 0.8, -3.0), 6.8, -20, 4, 36, 8); c = STOP(s, "c2"); hide(s, 0.25, c); act(s, rel(s, "1938"), "lawL", face="slam", pop=1.25, shake=0.7); snap(s, rel(s, "1938"), 9); T(s, "y1938", at=rel(s, "1938"), dy=0.37, wf=0.5)
s = S("bans candy", "LW", (3.6, 0.85, -2.9), 5.2, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="xrayL", blur=0.5)); act(s, 0.0, "xrayL", pop=1.15, shake=0.5)
s = S("nonfood object", "LW", (3.6, 0.9, -2.9), 6.0, -12, pitch=8, zoom=-10); act(s, rel(s, "hidden"), "xrayL", face="ban", pop=1.2, shake=0.6)
# ---- Officials say the small parts can choke young children.
s = S("Officials", "NR", (-0.6, 0.8, -2.4), 6.4, 14, pitch=6, yawTo=4, zoom=4); T(s, "offc", at=0.1, dy=0.37, wf=0.6); ft(s, "ottN", ["happy", "shocked", "shocked"])
s = S("can choke", "NR", (2.6, 0.85, -2.9), 5.4, -8, pitch=6, zoom=12, type="macro", dof=dict(focus="warnN", blur=0.5)); act(s, rel(s, "choke"), "warnN", pop=1.2, shake=0.5)
# ---- You see, border agents treat these eggs like contraband.
s = crane("You see", "BD", (-0.5, 0.8, -2.4), 6.6, 18, 0, 34, 8); T(s, "agentc", at=rel(s, "border"), dy=0.37, wf=0.6); ft(s, "pipB", ["happy", "shocked", "shocked"])
s = S("treat these", "BD", (2.8, 0.9, -3.0), 5.8, -8, pitch=6, zoom=12, type="macro", dof=dict(focus="scanB", blur=0.5)); act(s, rel(s, "contraband"), "scanB", face="alarm", pop=1.2, shake=0.6); snap(s, rel(s, "contraband"), 9)
# ---- In one year, officers seized more than 60,000 of them.
s = crane("In one year", "WH", (0.0, 0.8, -3.0), 7.0, -18, 2, 36, 8); T(s, "yearc", at=0.1, dy=0.37, wf=0.56); act(s, rel(s, "officers"), "pileW", shake=0.3)
s = S("seized more", "WH", (0.0, 0.9, -3.0), 5.8, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="pileW", blur=0.5)); act(s, 0.05, "pileW", pop=1.2, shake=0.5)
s = S("60000", "WH", (0.0, 1.8, -2.4), 6.6, 0, zoom=8, pan=(-3, 0), type="cutaway", long=True, diagram=dict(kind="counter", title="SEIZED IN ONE YEAR", items=["60,000"]))
# ---- One traveler was warned of a fine of 2,500 dollars per egg.
s = S("One traveler", "AP", (-0.5, 0.8, -2.4), 6.4, -14, pitch=6, yawTo=-4, zoom=4); T(s, "travc", at=0.1, dy=0.37, wf=0.6); ft(s, "tiaA", ["happy", "shocked", "shocked"])
s = S("of a fine", "AP", (2.8, 0.8, -2.9), 5.2, 8, pitch=6, zoom=12, type="macro", dof=dict(focus="ticketA", blur=0.5)); act(s, rel(s, "2500"), "ticketA", face="slam", pop=1.25, shake=0.7); snap(s, rel(s, "2500"), 9)
s = S("dollars per", "AP", (2.8, 0.85, -2.9), 6.0, -10, pitch=8, zoom=-10); act(s, rel(s, "egg"), "ticketA", shake=0.5); cfx(s, rel(s, "egg"), "sweat", "ticketA", 0.5)
# ---- That is why American stores sell Kinder Joy, with the toy sealed separately.
s = crane("That is why", "ST", (0.0, 0.8, -3.0), 6.8, 18, 0, 34, 8); T(s, "storec", at=rel(s, "American"), dy=0.37, wf=0.66); act(s, 0.0, "shelfS", shake=0.3)
s = S("sell Kinder", "ST", (3.4, 0.85, -2.9), 5.4, -10, pitch=6, zoom=12, type="macro", dof=dict(focus="joyS", blur=0.5)); act(s, rel(s, "Joy"), "joyS", pop=1.2, shake=0.5)
s = S("with the toy", "ST", (3.4, 0.9, -2.9), 6.0, 12, pitch=8, zoom=-10); act(s, rel(s, "separately"), "joyS", face="split", pop=1.2, shake=0.6); snap(s, rel(s, "separately"), 9)
# ---- Subscribe for the next everyday treat that breaks a secret law.
s = crane("Subscribe", "LW", (-3.6, 0.8, -2.9), 6.4, -18, 2, 34, 8); act(s, 0.0, "secretL", shake=0.3)
s = S("everyday treat", "LW", (-3.6, 0.9, -2.9), 5.2, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="secretL", blur=0.5)); act(s, rel(s, "treat"), "secretL", pop=1.2, shake=0.5); cfx(s, rel(s, "treat"), "question", "secretL", 0.6)
s = S("breaks a", "HK", (0.0, 1.1, -3.0), 6.2, 10, pitch=6, yawTo=2, zoom=8); act(s, rel(s, "secret"), "heroH", face="open", pop=1.2, shake=0.6); snap(s, rel(s, "secret"), 9)
# ---- Send this to anyone heading abroad, because Kinder Surprise eggs
s = S("Send this", "AP", (-3.8, 0.8, -2.9), 5.8, 14, pitch=6, yawTo=-2, zoom=10, dof=dict(focus="bagA", blur=0.4)); act(s, rel(s, "heading"), "bagA", pop=1.2, shake=0.5); T(s, "abroadc", at=rel(s, "abroad"), dy=0.37, wf=0.6)
s = S("because Kinder", "HK", HOOK["anchor"], round(HOOK["dist"] * 0.9, 3), HOOK["yaw"], pitch=HOOK["pitch"], zoom=-10, pan=(0, 0)); s.pop("out"); s.pop("outDur"); act(s, 0.0, "heroH", face="happy", shake=0.3); act(s, rel(s, "Kinder"), "heroH", face="default", pop=1.1, shake=0.5)
for s in shots: s.setdefault("frameY", 0.0)

starts = [0.0 if s["start"] == 0 else say(s["_phrase"]) for s in shots]
for k, s in enumerate(shots): s["_dur"] = (starts[k + 1] if k + 1 < len(shots) else DURATION) - starts[k]; s["start"] = round(starts[k], 3)
for k, s in enumerate(shots[:-1]):                          # same set: the camera flies (dolly glide) into the next shot; new set: dissolve
    if LOC[id(s)] == LOC[id(shots[k + 1])] and s.get("type") != "cutaway" and shots[k + 1].get("type") != "cutaway" and not shots[k + 1].get("_dis") and math.dist(s["anchor"], shots[k + 1]["anchor"]) < 1.2: s["out"] = "glide"; s["outDur"] = 0.5   # far jumps dissolve: no half-seen props mid-glide
for s in shots:                                              # short shots: enough pan that the move is clearly visible (>= 3.6 % of the width)
    if abs(s["zoom"]) * s["_dur"] < 8.5 and abs(s["pan"][0]) * s["_dur"] < 39: s["pan"][0] = round(math.copysign(39 / s["_dur"], s["pan"][0] or 1), 1)


def drift_t(dur, tl):                                        # stage.js driftTable: the camera arrives fast, then settles
    n = max(2, int(round(dur * 30))); acc = 0.0; f = tl * 30
    for i in range(1, n):
        if i > f: break
        u = (i + 0.5) / n; ss = min(1, max(0, (u - 0.15) / 0.25)); ss = ss * ss * (3 - 2 * ss); acc += (1 + 0.7 * (1 - ss)) / 30
    return acc


# ---- the last shot pulls out and lands exactly on the hook frame
L = shots[-1]; L["distance"] = round(HOOK["dist"] * math.exp(math.log1p(L["zoom"] / 100) * drift_t(L["_dur"], L["_dur"])), 3)

# ---- snap-ins: 3-9 s apart, the first one inside 0.8-2.5 s, none in the last shot
last = -9.0
for s, t, z in SNAPC:
    T = starts[shots.index(s)] + t
    if T - last >= 3.0 and s is not L: s["snap"] = dict(t=round(t, 3), zoom=z, dur=0.28); last = T
SN = [x for x in shots if x.get("snap")]; T_ = lambda x: starts[shots.index(x)] + x["snap"]["t"]
while len(SN) > max(1, round(12 * DURATION / 60)):            # at most 12 per 60 s: drop the snap whose neighbours stay closest (gap <= 9 s)
    best = min(range(1, len(SN) - 1), key=lambda i: T_(SN[i + 1]) - T_(SN[i - 1])); SN.pop(best)["snap"] = None
for x in shots:
    if "snap" in x and not x["snap"]: x.pop("snap")
# ---- comic fx: one at a time, at least 3 s apart, none before 2 s
FX, last = [], -9.0
for s, t, typ, on, dur in FXC:
    T = starts[shots.index(s)] + t
    end_ = starts[shots.index(s)] + s["_dur"] - 0.1
    if T >= 2.0 and T - last >= 3.0 and end_ - T >= 0.4: FX.append(dict(type=typ, on=on, t=round(T, 3), dur=round(min(dur, end_ - T), 2))); last = T
# ---- face tracks: a new face every 0.55 s, never the same twice in a row
for s in shots:
    for who, seq in s.pop("_ft", []):
        n = max(1, int((s["_dur"] - 0.3) / 0.55) + 1)
        prev, j = None, 0
        for i in range(n):
            while seq[j % len(seq)] == prev: j += 1
            prev = seq[j % len(seq)]; j += 1; act(s, round(i * 0.55, 3), who, face=prev)
# ---- atmosphere by set: dust + rays by day, bokeh by night / dawn
D_ = lambda c=22: dict(count=c, size=1.0, drift=1.0); BK = lambda a=0.3: dict(count=12, size=1.0, alpha=a)
ATM = dict(HK=dict(bokeh=BK(0.55), rays=dict(angle=12, intensity=0.5)), LW=dict(dust=D_(24), rays=dict(angle=22, intensity=0.7)), NR=dict(dust=D_(20), rays=dict(angle=18, intensity=0.6)), BD=dict(dust=D_(26), rays=dict(angle=14, intensity=0.8)),
           WH=dict(bokeh=BK(0.5), rays=dict(angle=20, intensity=0.5)), AP=dict(dust=D_(18), rays=dict(angle=24, intensity=0.6)), ST=dict(dust=D_(20), rays=dict(angle=16, intensity=0.5)))
for s in shots:
    if s.get("type") != "cutaway": s["atmos"] = ATM[LOC[id(s)]]

# ---- every card / temporary character leaves one frame before the next shot
for k, s in enumerate(shots):
    if k + 1 < len(shots):
        for cid in s["_tags"]: hide(s, round(starts[k + 1] - starts[k] - 0.04, 3), cid)
    s.pop("_tags")

# ---- camera maths (engine): drift + snap punch
W_, H_, T0, ASPH = 1080, 1920, math.tan(math.radians(20)), 0.46
def snapf(s, tl):
    v = s.get("snap"); u = tl - v["t"] if v else -1
    if not v or not (0 < u < v["dur"]): return 1.0
    r = min(0.12, v["dur"] * 0.45); e = 1 - (1 - u / r) ** 3 if u < r else 0.5 * (1 + math.cos(math.pi * (u - r) / (v["dur"] - r)))
    return 1 + min(v["zoom"], 35) / 100 * e
def scale(s, tl): return math.exp(math.log1p(s["zoom"] / 100) * drift_t(s["_dur"], tl)) * snapf(s, tl)
def norm(v): l = math.sqrt(sum(c * c for c in v)); return [c / l for c in v]
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cam(s, tl):
    te = drift_t(s["_dur"], tl); y, p = math.radians(yaw_at(s, tl)), math.radians(pitch_at(s, tl)); dr = [math.sin(y) * math.cos(p), math.sin(p), math.cos(y) * math.cos(p)]
    fwd = [-c for c in dr]; right = norm(cross(fwd, [0, 1, 0])); up = cross(right, fwd)
    d = s["distance"] / scale(s, tl); wpp = 2 * d * T0 / H_; dx, dy = s["pan"][0] * te, s["pan"][1] * te
    look = [a - r * dx * wpp + u_ * dy * wpp for a, r, u_ in zip(s["anchor"], right, up)]
    return [l + c * d for l, c in zip(look, dr)], fwd, right, up
def proj(c, P_):
    pos_, f, r, u = c; v = [a - b for a, b in zip(P_, pos_)]; z = dot(v, f)
    if z <= 0.1: return None
    return 0.5 + dot(v, r) / (z * T0 * W_ / H_) / 2, 0.5 - dot(v, u) / (z * T0) / 2
def moments(s):
    m = [0.05, s["_dur"] * 0.25, s["_dur"] * 0.5, s["_dur"] * 0.75, s["_dur"] - 0.05]
    if s.get("snap"): m.append(s["snap"]["t"] + 0.12)
    return m
def partial(pts, lo=0.03, hi=0.97, bot=0.985):
    if any(q is None for q in pts): return False
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    return max(xs) > 0.01 and min(xs) < 0.99 and max(ys) > 0.01 and min(ys) < 0.99 and (min(xs) < lo or max(xs) > hi or min(ys) < lo or max(ys) > bot)
track = {c["id"]: [(-1.0, c["pos"])] for c in chars}
for k, s in enumerate(shots):
    for a_ in s["actions"]:
        if "to" in a_: track[a_["who"]].append((starts[k] + a_["at"] + a_.get("over", 0) * 0.5, a_["to"]))
for v in track.values(): v.sort(key=lambda e: e[0])
WID = {c["id"]: c["height"] * (ASP.get(c["puppet"].split("/")[1], ASPH)) for c in chars}
def shot_cuts(k, s, report=False):
    n = 0
    if s.get("type") == "cutaway": return 0
    for tl in moments(s):
        c = cam(s, tl); T = starts[k] + tl
        for cid, tr in track.items():
            if "_" in cid: continue                           # cards are fitted separately
            p0 = [e for e in tr if e[0] <= T][-1][1]
            if p0[1] < -50: continue
            h, w = SH[cid], WID[cid]; pts = [proj(c, [p0[0] + sx * w / 2, p0[1] + sy * h, p0[2]]) for sx in (-1, 1) for sy in (0, 1)]
            if partial(pts):
                n += 1
                if report: print("   CUT S%02d t=%.2f %-10s x %.2f..%.2f y %.2f..%.2f" % (k, tl, cid, min(q[0] for q in pts), max(q[0] for q in pts), min(q[1] for q in pts), max(q[1] for q in pts)))
        for nm, corners in SIGNS:
            pts = [proj(c, q) for q in corners]
            if partial(pts, 0.01, 0.99, 0.99):
                n += 1
                if report: print("   SIGNCUT S%02d t=%.2f %s" % (k, tl, nm))
    return n
# ---- camera auto-fit: widen a shot (x1.06 per step, at most x1.35) until nothing is cut
for k, s in enumerate(shots[:-1]):
    d0 = s["distance"]
    while os.environ.get("NOFIT") != "1" and shot_cuts(k, s) and s["distance"] < d0 * 1.35: s["distance"] = round(s["distance"] * 1.06, 3)
    if s["distance"] != d0: print("   autofit S%02d distance %.1f -> %.1f" % (k, d0, s["distance"]))

# ---- fit every card into the safe box (x 10-85 %, y 8-63 %) for its whole time on screen, drift + pan + snap peak included
RECT = {}
for (s, at, cid, name, dy, dx, dz, wf, hf, c) in REQ:
    d = s["distance"]; h = min(wf * d / ASP[name], hf * 0.728 * d); samples = [at + (s["_dur"] - at) * u for u in (0, 0.25, 0.5, 0.75, 1.0)]
    if s.get("snap") and s["snap"]["t"] + 0.12 > at: samples.append(s["snap"]["t"] + 0.12)
    for it in range(60):
        hfr, wfr, ok = h / (0.728 * d), h * ASP[name] / (0.41 * d), True
        for tl in samples:
            te = drift_t(s["_dur"], tl); sc = scale(s, tl); px, py = s["pan"][0] * te / 1080, s["pan"][1] * te / 1920
            xc, yc = 0.5 + dx * sc + px, 0.5 - dy * sc + py
            if xc - wfr * sc / 2 < 0.10 or xc + wfr * sc / 2 > 0.85 or yc - hfr * sc / 2 < 0.08 or yc + hfr * sc / 2 > 0.63: ok = False; break
        if ok: break
        dx *= 0.97; dy *= 0.97; h *= 0.97                  # shrink the whole card layout towards the centre: cards never slide onto each other
    c["height"] = round(h, 3); SH[cid] = c["height"]; card(s, at, cid, dy, dx, dz); RECT[cid] = (s, at, 0.5 + dx - wfr / 2, 0.5 - dy - hfr / 2, 0.5 + dx + wfr / 2, 0.5 - dy + hfr / 2)

# ================================================================== SPEC
MOOD = dict(HK="counter", LW="library", NR="nursery", BD="border", WH="warehouse", AP="terminal", ST="store")
light, cur = [{"t": 0, "mood": "counter"}], "counter"
for k, s in enumerate(shots):
    m = MOOD[LOC[id(s)]]
    if m != cur and s.get("type") != "cutaway": light.append({"t": round(max(0.0, starts[k] - 0.2), 3), "mood": m, "fade": 0.4}); cur = m
spec = {
    "fps": 30, "audio": {"voice": "audio/voice.mp3", "music": "audio/music.mp3", "musicDb": -11},
    "words": "audio/words.json", "captions": CAPX, "font": "fonts/Montserrat-ExtraBold.ttf", "contactShadow": 0.6, "seed": 22,
    "moods": {"counter": {"sun": {"azimuth": 160, "elevation": 34, "color": "#fff0e0", "intensity": 2.5}, "sky": {"top": "#005a68", "horizon": "#20aaa0"}, "fill": {"sky": "#eefaf8", "ground": "#0e4a50", "intensity": 2.3}},
              "library": {"sun": {"azimuth": 170, "elevation": 36, "color": "#fff0c8", "intensity": 2.5}, "sky": {"top": "#46582e", "horizon": "#96a064"}, "fill": {"sky": "#fff6e0", "ground": "#4a3a24", "intensity": 2.2}},
              "nursery": {"sun": {"azimuth": 150, "elevation": 40, "color": "#fff6ff", "intensity": 2.3}, "sky": {"top": "#a88ce6", "horizon": "#ece0ff"}, "fill": {"sky": "#fbf6ff", "ground": "#6a5090", "intensity": 1.8}},
              "border": {"sun": {"azimuth": 200, "elevation": 24, "color": "#ffd8a8", "intensity": 2.5}, "sky": {"top": "#c83c8c", "horizon": "#ffaa5a"}, "fill": {"sky": "#fff0e4", "ground": "#6a3040", "intensity": 2.0}},
              "warehouse": {"sun": {"azimuth": 180, "elevation": 38, "color": "#f0ecff", "intensity": 2.6}, "sky": {"top": "#28286e", "horizon": "#6e64be"}, "fill": {"sky": "#f0eeff", "ground": "#2a2a60", "intensity": 2.5}},
              "terminal": {"sun": {"azimuth": 160, "elevation": 38, "color": "#f4f6ff", "intensity": 2.4}, "sky": {"top": "#6e82e6", "horizon": "#d2dcff"}, "fill": {"sky": "#f6f8ff", "ground": "#4a5090", "intensity": 1.9}},
              "store": {"sun": {"azimuth": 150, "elevation": 40, "color": "#f6fff4", "intensity": 2.3}, "sky": {"top": "#28a096", "horizon": "#aae6aa"}, "fill": {"sky": "#f6fff8", "ground": "#2a6a5a", "intensity": 1.8}}},
    "lighting": light, "ground": {"texture": TEX + "pave.jpg", "repeat": [175, 175], "size": 1400},
    "backdrop": {"image": "bg/sky.jpg", "blur": 4}, "ink": {"set": 4},
    "fxLook": {"ink": "#271925", "accent": "#ff2e4d", "paper": ["#f08a9a", "#e07080"], "dofPx": 8, "particle": "#fff4f0", "bokehColor": "#ff9a6a", "ray": "#fff4e8", "raySide": 1},
    "fx": FX, "characters": chars, "props": props, "shots": shots, "end": DURATION,
}

# ---- music + effects synthesised to the word timings: full energy from frame 1
CUE = dict(yousee="You see", thatis="That is why", subscribe="Subscribe", send="Send", illegal="illegal", fine="fine#1", crime="crime", y1938="1938", bans="bans", hidden="hidden", officials="Officials", choke="choke",
           border="border", contraband="contraband", seized="seized", n60="60000", traveler="traveler", fine2="fine#2", n2500="2500", egg="egg", joy="Joy", separately="separately", secret="secret", abroad="abroad")
CUE.update({"s%02d" % k: x["_phrase"] for k, x in enumerate(shots) if x["_phrase"] != "0"})
cues = {k: say(v) for k, v in CUE.items()}; cues["end"] = DURATION
cp, wav = os.path.join(P, "audio", "cues.json"), os.path.join(P, "audio", "music.wav")
json.dump(cues, open(cp, "w"))
if os.environ.get("NO_MUSIC") != "1":
    subprocess.run([sys.executable, os.path.join(HERE, "make_music.py"), wav, "%.2f" % (DURATION + 0.4), cp], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-b:a", "192k", os.path.join(P, "audio", "music.mp3")], check=True)
    os.remove(wav)

# ---- report: shot timing, snaps, overruns, frame check
print("shot  start   dur  phrase")
for k, s in enumerate(shots):
    print("S%02d  %6.2f %5.2f  %-26s d %.1f%s" % (k, starts[k], s["_dur"], s["_phrase"], s["distance"], "  snap" if s.get("snap") else ""))
    if s["_dur"] < 0.7: print("   ! very short shot")
    for a in s["actions"]:
        if a["at"] > s["_dur"] + 0.25: print("   ! S%02d action at %.2f s runs past the shot (%.2f s): %s" % (k, a["at"], s["_dur"], a["who"]))
print("snaps %d, comic fx %d" % (sum(1 for s in shots if s.get("snap")), len(FX)))
flags = sum(shot_cuts(k, s, True) for k, s in enumerate(shots))
BOXES = []
for pr in props:
    if pr["type"] not in ("house", "box", "crate", "wall"): continue
    (x, y, z), sz = pr["pos"], pr["size"]; w, h, d = sz if isinstance(sz, list) else (sz, sz, sz)
    if pr["type"] == "house": r = max(w, d) * 0.78 * 1.4143; BOXES.append((pr, x - max(w / 2, r), y, z - max(d / 2, r), x + max(w / 2, r), y + h * 1.6, z + max(d / 2, r)))
    else: BOXES.append((pr, x - w / 2, y, z - d / 2, x + w / 2, y + h, z + d / 2))
for k, s in enumerate(shots):
    for tl in moments(s):
        cp_ = cam(s, tl)[0]
        for pr, x0, y0, z0, x1, y1, z1 in BOXES:
            if x0 - 0.12 <= cp_[0] <= x1 + 0.12 and y0 - 0.12 <= cp_[1] <= y1 + 0.12 and z0 - 0.12 <= cp_[2] <= z1 + 0.12:
                flags += 1; print("   INSIDE S%02d t=%.2f %s@%s" % (k, tl, pr["type"], pr["pos"]))
for a_, b_ in [(x, y) for x in RECT for y in RECT if x < y and RECT[x][0] is RECT[y][0]]:   # cards on screen together must not overlap
    s, A, B_ = RECT[a_][0], RECT[a_], RECT[b_]
    off = lambda cid, at: min([x["at"] for x in s["actions"] if x["who"] == cid and x.get("to") == PARK and x["at"] > at] + [99])
    if max(A[1], B_[1]) < min(off(a_, A[1]), off(b_, B_[1])) and A[2] < B_[4] and B_[2] < A[4] and A[3] < B_[5] and B_[3] < A[5]:
        flags += 1; print("   OVERLAP S%02d %s / %s" % (shots.index(s), a_, b_))
print("frame check: %d CUT flags" % flags)
for s in shots: s.pop("_phrase"); s.pop("_dur", None); s.pop("_dis", None)
json.dump(spec, open(os.path.join(P, "short.json"), "w"), indent=1)
print("wrote short.json: %d shots, %d characters, %d props, voice %.2f s" % (len(shots), len(chars), len(props), DURATION))
