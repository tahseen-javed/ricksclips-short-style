#!/usr/bin/env python3
"""Generate short.json (and the word-cued music) for video 41: the Fourth of July is the wrong birthday for America.
usage: build_short.py <project folder>
Seven sets 70 units apart: HK firework-night toy town (hook + loop: the JULY 4 birthday cake; split-flap StopperText), HL sage-gold
Assembly Room, ST teal-indigo candle study, PD sky-blue parade street, PA amber parchment desk, JK plum joke stage, SN rose-lilac dusk hill.
Shots 0.9-1.9 s, every neighbour a different move. Open loop: WHY THE 4TH? -> we celebrate the paperwork."""
import json, os, sys, subprocess, math
import scene_base as base
from scene_base import *

base.X.clear(); base.X.update(HK=0, HL=70, ST=140, PD=210, PA=280, JK=350, SN=420)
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


yard("HK", "fwnight.png", "fwfl.jpg"); box("HK", 0.0, 0.0, -3.0, [1.9, 0.42, 1.1], color="#3c2e78")
yard("HL", "hall.png", "hallfl.jpg")
yard("ST", "study.png", "studyfl.jpg"); box("ST", 1.6, 0.04, -3.3, [2.2, 0.06, 0.8], color="#5a3a28")
yard("PD", "parade.png", "pavefl.jpg")
yard("PA", "desk.png", "deskfl.jpg")
yard("JK", "stage.png", "stagefl.jpg")
yard("SN", "dusk.png", "duskfl.jpg")

# ================================================================== CHARACTERS (cards + background decor carry "_" in the id: not frame-checked; hero props are)
put("cakeH", "cake", pos("HK", 0.0, 0.44, -3.0), 1.75); put("crowdH", "crowd", pos("HK", 4.2, 0.04, -2.9), 1.0); put("clockH", "clock", pos("HK", -4.2, 0.04, -2.9), 1.3)
put("dele", "dele", pos("HL", 0.0, 0.04, -2.9), 1.1); put("calH", "bigcal", pos("HL", 4.0, 0.04, -2.8), 1.3)
human("adamsS", "adams", pos("ST", -1.0, 0.04, -2.4), face="happy", h=1.5); put("letS", "letter", pos("ST", 1.6, 0.04, -2.9), 1.2)
human("adamsP", "adams", pos("PD", -0.6, 0.04, -2.4), face="happy", h=1.5); put("predP", "predict", pos("PD", 0.5, 1.5, -3.0), 1.2, face="b1")
put("declA", "decl", pos("PA", 0.0, 0.04, -2.9), 1.4); put("ballotA", "ballot", pos("PA", 4.2, 0.04, -2.9), 1.2); put("declF", "decl", pos("PA", -4.2, 0.04, -2.9), 1.5, face="fw")
put("jackJ", "jack", pos("JK", 0.6, 0.04, -2.9), 1.4); human("adamsJ", "adams", pos("JK", -1.1, 0.04, -2.4), face="happy", h=1.5)
put("portS", "portraits", pos("SN", 0.0, 0.04, -2.9), 1.4)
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


HOOK = dict(anchor=(0.0, 1.32, -3.0), dist=6.0, yaw=8, pitch=6)
CAPX = dict(wordsPer=1, accent="#ff7a1a", accentFrom=say("Send"), holdLast=True, accentWords=["wrong", "2", "1776", "forever", "bonfires", "bells", "parades", "only", "approved", "declaration", "already", "joke", "fifty", "jefferson", "same", "paperwork"])
def STOP(s, face, at=0.0, k=None, shake=None):                 # StopperText: a split-flap board, re-placed in every hook shot, letters flip by face
    cid = T(s, "stop", at=at, dy=0.35, wf=0.62, hf=0.24); act(s, at, cid, face=face)
    if k: act(s, at, cid, pop=k)
    if shake: act(s, at, cid, shake=shake)
    return cid
def FLIP(s, c, t, a, b, fin):                                  # three flap frames 0.12 s apart, the last one slams
    act(s, t, c, face=a); act(s, t + 0.12, c, face=b); act(s, t + 0.24, c, face=fin, pop=1.15, shake=0.3)
# ---- The Fourth of July is the wrong birthday for America.
s = S("0", "HK", zoom=10, **HOOK); c = STOP(s, "default", 0.0, k=1.2, shake=0.2)
act(s, 0.0, "cakeH", shake=0.4); act(s, rel(s, "wrong"), "cakeH", face="x", pop=1.2, shake=0.7); snap(s, rel(s, "wrong"), 10)
s = S("birthday for", "HK", (4.2, 0.6, -2.9), 6.6, 14, pitch=10, yawTo=-4); c = STOP(s, "default"); act(s, rel(s, "America"), "crowdH", face="cheer", hop=0.15, shake=0.3); FLIP(s, c, rel(s, "America"), "e0", "e1", "esc")
# ---- Congress voted for independence on July 2, 1776.
s = crane("Congress voted", "HL", (0.0, 0.6, -2.9), 6.6, -22, 2, 38, 8); STOP(s, "esc"); act(s, rel(s, "voted"), "dele", face="vote", pop=1.1, shake=0.4)
s = S("on July", "HL", (4.0, 0.85, -2.8), 5.0, 6, pitch=6, zoom=12, type="macro", dof=dict(focus="calH", blur=0.5)); c = STOP(s, "w0"); FLIP(s, c, 0.0, "w0", "w1", "wait")
act(s, rel(s, "2"), "calH", face="slam", pop=1.25, shake=0.7); snap(s, rel(s, "2"), 10)
s = S("1776", "HL", (4.0, 0.75, -2.8), 5.2, -10, pitch=6, zoom=-10); act(s, 0.0, "calH", face="slam", shake=0.4); T(s, "vote", at=0.1, dy=0.37, wf=0.66)
# ---- The next day, John Adams wrote home that this date would be celebrated forever. He even predicted bonfires, bells and parades.
s = S("The next day", "ST", (-1.0, 0.8, -2.4), 4.4, 12, pitch=6, zoom=4, yawTo=-2, dof=dict(focus="adamsS", blur=0.4)); ft(s, "adamsS", ["happy", "smug", "shocked"])
s = S("wrote home", "ST", (1.6, 0.65, -2.9), 4.6, 8, pitch=8, zoom=12, yawTo=-4, type="macro", dof=dict(focus="letS", blur=0.5)); act(s, 0.0, "letS", pop=1.1, shake=0.4)
s = S("be celebrated", "ST", (1.6, 0.65, -2.9), 5.2, 8, pitch=14, pitchTo=4, zoom=4); act(s, rel(s, "celebrated"), "letS", face="glow", pop=1.15, shake=0.5); T(s, "forever", at=rel(s, "forever"), dy=0.38, wf=0.62); snap(s, rel(s, "celebrated"), 9)
s = S("He even", "PD", (0.1, 1.35, -2.7), 6.6, -12, pitch=6, yawTo=6, zoom=4); act(s, rel(s, "predicted"), "predP", pop=1.1, shake=0.3); act(s, rel(s, "bonfires"), "predP", face="b1", shake=0.4); ft(s, "adamsP", ["smug", "happy"])
s = S("bells and", "PD", (0.1, 1.35, -2.7), 6.6, 4, pitch=6, zoom=4, pan=(4, 0)); act(s, 0.0, "predP", face="b2", pop=1.15, shake=0.4); act(s, rel(s, "parades"), "predP", face="b3", pop=1.15, shake=0.4); ft(s, "adamsP", ["happy", "shocked"])
# ---- You see, the Fourth was only the day Congress approved the written Declaration. The vote had already happened.
s = crane("You see", "PA", (0.0, 0.65, -2.9), 6.4, 20, 2, 38, 8); T(s, "only", at=rel(s, "only"), dy=0.38, wf=0.56)
s = S("Congress approved", "PA", (0.0, 0.75, -2.9), 4.8, -6, pitch=6, zoom=12, type="macro", dof=dict(focus="declA", blur=0.5)); act(s, rel(s, "approved"), "declA", face="approved", pop=1.2, shake=0.6); snap(s, rel(s, "approved"), 9)
s = S("the written", "PA", (0.0, 0.75, -2.9), 5.6, 10, pitch=8, zoom=-10); act(s, 0.0, "declA", face="approved", shake=0.3)
s = S("The vote had", "PA", (4.2, 0.65, -2.9), 5.4, -8, pitch=6, zoom=4, pan=(-4, 0)); act(s, rel(s, "already"), "ballotA", face="done", pop=1.2, shake=0.5); T(s, "already", at=rel(s, "happened"), dy=0.38, wf=0.62)
# ---- Then history played a joke on Adams. Fifty years later, he died on the Fourth of July. Thomas Jefferson died that very same day.
s = S("Then history", "JK", (-0.2, 0.85, -2.7), 7.4, 0, pitch=16, pitchTo=4, zoom=4); act(s, rel(s, "played"), "jackJ", shake=0.4); ft(s, "adamsJ", ["smug", "happy"])
s = S("joke on", "JK", (0.6, 0.8, -2.9), 4.8, 8, pitch=6, zoom=12, type="macro", dof=dict(focus="jackJ", blur=0.5)); act(s, 0.0, "jackJ", face="pop", pop=1.3, shake=0.7); snap(s, 0.05, 9)
s = S("Fifty years", "SN", (0.0, 1.8, -2.4), 6.6, 0, zoom=8, pan=(-3, 0), type="cutaway", long=True, diagram=dict(kind="counter", title="FIFTY YEARS LATER", items=["50 YEARS"]))
s = S("he died on", "SN", (0.0, 0.75, -2.9), 5.8, -8, pitch=6, zoom=10, dof=dict(focus="portS", blur=0.4)); act(s, 0.0, "portS", pop=1.1, shake=0.2)
s = S("Thomas Jefferson", "SN", (0.0, 0.75, -2.9), 6.2, 10, pitch=8, yawTo=-2); act(s, rel(s, "Jefferson"), "portS", face="two", pop=1.15, shake=0.3)
s = crane("that very same", "SN", (0.0, 0.8, -2.9), 7.0, -18, 2, 34, 8); act(s, 0.0, "portS", face="two"); T(s, "same", at=rel(s, "same"), dy=0.38, wf=0.62); snap(s, rel(s, "same"), 8)
# ---- Send this to anyone who thinks the fireworks are on time. We celebrate the paperwork, and that is why the Fourth of July
s = S("Send this", "HK", (-4.2, 0.7, -2.9), 6.0, 10, pitch=6, zoom=-10); act(s, rel(s, "anyone"), "clockH", shake=0.4)
s = S("the fireworks", "HK", (-4.2, 0.7, -2.9), 5.6, -10, pitch=6, yawTo=4, zoom=4); act(s, rel(s, "fireworks"), "clockH", face="late", pop=1.2, shake=0.6); cfx(s, rel(s, "fireworks"), "bang", "clockH", 0.5)
s = S("We celebrate", "PA", (-4.2, 0.8, -2.9), 6.0, 6, pitch=-2, pitchTo=10, zoom=4); act(s, 0.0, "declF", pop=1.2, shake=0.6); T(s, "paper", at=rel(s, "paperwork"), dy=0.31, wf=0.62); snap(s, rel(s, "paperwork"), 9)
s = S("that is why", "HK", HOOK["anchor"], round(HOOK["dist"] * 0.9, 3), HOOK["yaw"], pitch=HOOK["pitch"], zoom=-10, pan=(0, 0)); s.pop("out"); s.pop("outDur"); act(s, 0.0, "cakeH", face="boom", shake=0.3); act(s, rel(s, "Fourth"), "cakeH", face="default", pop=1.1, shake=0.5)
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
ATM = dict(HK=dict(bokeh=BK(0.55)), HL=dict(dust=D_(24), rays=dict(angle=20, intensity=0.6)), ST=dict(bokeh=BK(0.5)), PD=dict(dust=D_(22), rays=dict(angle=16, intensity=0.6)),
           PA=dict(dust=D_(26), rays=dict(angle=24, intensity=0.7)), JK=dict(bokeh=BK(0.55)), SN=dict(dust=D_(20), rays=dict(angle=12, intensity=0.8)))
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
MOOD = dict(HK="fwnight", HL="hall", ST="study", PD="parade", PA="desk", JK="stage", SN="dusk")
light, cur = [{"t": 0, "mood": "fwnight"}], "fwnight"
for k, s in enumerate(shots):
    m = MOOD[LOC[id(s)]]
    if m != cur and s.get("type") != "cutaway": light.append({"t": round(max(0.0, starts[k] - 0.2), 3), "mood": m, "fade": 0.4}); cur = m
spec = {
    "fps": 30, "audio": {"voice": "audio/voice.mp3", "music": "audio/music.mp3", "musicDb": -11},
    "words": "audio/words.json", "captions": CAPX, "font": "fonts/Montserrat-ExtraBold.ttf", "contactShadow": 0.6, "seed": 22,
    "moods": {"fwnight": {"sun": {"azimuth": 160, "elevation": 34, "color": "#f2ecff", "intensity": 2.7}, "sky": {"top": "#1e2460", "horizon": "#6e3ca0"}, "fill": {"sky": "#f4eeff", "ground": "#3a3060", "intensity": 2.5}},
              "hall": {"sun": {"azimuth": 150, "elevation": 38, "color": "#fff0d0", "intensity": 2.5}, "sky": {"top": "#96aa8c", "horizon": "#e6d8a8"}, "fill": {"sky": "#fff8ea", "ground": "#6a5a40", "intensity": 1.9}},
              "study": {"sun": {"azimuth": 200, "elevation": 30, "color": "#ffd8a0", "intensity": 2.7}, "sky": {"top": "#14324a", "horizon": "#2e6e72"}, "fill": {"sky": "#fff0dc", "ground": "#2a3a4a", "intensity": 2.4}},
              "parade": {"sun": {"azimuth": 150, "elevation": 40, "color": "#fffaec", "intensity": 2.4}, "sky": {"top": "#6ebeff", "horizon": "#dcf0ff"}, "fill": {"sky": "#f6fbff", "ground": "#5a6a7a", "intensity": 1.7}},
              "desk": {"sun": {"azimuth": 170, "elevation": 36, "color": "#ffe2b0", "intensity": 2.5}, "sky": {"top": "#8a5020", "horizon": "#e6a85a"}, "fill": {"sky": "#fff2e0", "ground": "#5a3a20", "intensity": 1.9}},
              "stage": {"sun": {"azimuth": 180, "elevation": 40, "color": "#ffe6f0", "intensity": 2.7}, "sky": {"top": "#3c1446", "horizon": "#8c3270"}, "fill": {"sky": "#fff0f6", "ground": "#4a2040", "intensity": 2.4}},
              "dusk": {"sun": {"azimuth": 220, "elevation": 20, "color": "#ffd0b4", "intensity": 2.6}, "sky": {"top": "#5a468c", "horizon": "#f0a096"}, "fill": {"sky": "#fff0f0", "ground": "#5a4060", "intensity": 2.1}}},
    "lighting": light, "ground": {"texture": TEX + "pave.jpg", "repeat": [175, 175], "size": 1400},
    "backdrop": {"image": "bg/sky.jpg", "blur": 4}, "ink": {"set": 4},
    "fxLook": {"ink": "#271925", "accent": "#ff7a1a", "paper": ["#e8b890", "#d8a070"], "dofPx": 8, "particle": "#fff4e6", "bokehColor": "#ffc070", "ray": "#fff2e0", "raySide": -1},
    "fx": FX, "characters": chars, "props": props, "shots": shots, "end": DURATION,
}

# ---- music + effects synthesised to the word timings: full energy from frame 1
CUE = dict(yousee="You see", then="Then history", send="Send", wrong="wrong", america="America", voted="voted", onjuly="on July", two="2", y1776="1776", adams="Adams", forever="forever", bonfires="bonfires",
           bells="bells", parades="parades", only="only", approved="approved", already="already", joke="joke", fifty="Fifty", died="died", jefferson="Jefferson", same="same", fireworks="fireworks", paperwork="paperwork")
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
