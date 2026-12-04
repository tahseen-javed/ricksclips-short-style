#!/usr/bin/env python3
"""Generate short.json (and the word-cued music) for video 39: America bought Alaska for about two cents an acre.
usage: build_short.py <project folder>
Nine arctic-aurora + treasure-gold sets 70 units apart: HK teal-violet aurora glacier with Alaska (hook + loop: a 2-cent price tag;
StopperText scratched off like a lottery ticket), DL emerald-gold treaty room, NP lavender-rose dusk street, IC frosty ice house, WS dawn
wasteland, TX parchment map table, GD golden gold-rush canyon, OL teal night oil field, TR pink-gold sunrise. Shots 0.7-1.9 s, every
neighbour a different move. Open loop: GENIUS OR FOLLY? -> treasure chest, largest state."""
import json, os, sys, subprocess, math
import scene_base as base
from scene_base import *

base.X.clear(); base.X.update(HK=0, DL=70, NP=140, IC=210, WS=280, TX=350, GD=420, OL=490, TR=560)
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


yard("HK", "aurora.png", "snowfl.jpg")
yard("DL", "treaty.png", "treatyfl.jpg"); box("DL", 3.6, 0.04, -2.8, [1.7, 0.3, 0.9], color="#1a6a50")
yard("NP", "newsdusk.png", "cobfl.jpg")
yard("IC", "icehouse.png", "icefl.jpg")
yard("WS", "tundra.png", "tundrafl.jpg")
yard("TX", "maptable.png", "mapfl.jpg")
yard("GD", "canyon.png", "canfl.jpg")
yard("OL", "oilfield.png", "oilfl.jpg")
yard("TR", "sunrise.png", "sunfl.jpg")

# ================================================================== CHARACTERS (cards + background decor carry "_" in the id: not frame-checked; hero props are)
put("alaskaH", "alaska", pos("HK", 0.0, 0.04, -3.0), 1.2)
human("sewD", "seward", pos("DL", -0.6, 0.04, -2.4), face="happy", h=1.5); human("envD", "envoy", pos("DL", 0.6, 0.04, -2.4), face="happy", h=1.5); put("checkD", "check", pos("DL", 3.6, 0.34, -2.8), 0.9)
put("paperN", "paper", pos("NP", 0.0, 0.04, -2.9), 1.5)
put("iceI", "icebox", pos("IC", 0.0, 0.04, -2.9), 1.5)
human("critW", "critic", pos("WS", -3.0, 0.04, -2.4), face="happy", h=1.5); put("bearsW", "bears", pos("WS", 0.8, 0.04, -2.8), 1.1)
put("cmpT", "compare", pos("TX", 0.0, 0.04, -2.9), 1.3)
human("minG", "miner", pos("GD", -1.4, 0.04, -2.4), face="happy", h=1.5); put("panG", "pan", pos("GD", 1.2, 0.04, -2.8), 0.9)
put("derO", "derrick", pos("OL", 0.0, 0.04, -2.9), 1.8)
put("podT", "podium", pos("TR", 0.0, 0.04, -2.9), 1.3); put("scaleT", "scale", pos("TR", 4.0, 0.04, -2.9), 1.4)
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


HOOK = dict(anchor=(0.0, 0.85, -3.0), dist=5.6, yaw=8, pitch=6)
CAPX = dict(wordsPer=1, accent="#ffb800", accentFrom=say("Send"), holdLast=True, accentWords=["two", "cents", "1867", "7.2", "million", "folly", "icebox", "twice", "gold", "oil", "treasure", "largest"])
def STOP(s, face, at=0.0, k=None, shake=None):                 # StopperText: a scratch-off ticket, re-placed in every hook shot, escalates by face
    cid = T(s, "stop", at=at, dy=0.31, wf=0.62, hf=0.24); act(s, at, cid, face=face)
    if k: act(s, at, cid, pop=k)
    if shake: act(s, at, cid, shake=shake)
    return cid
# ---- America bought Alaska for about two cents an acre. In 1867, the United States paid Russia 7.2 million dollars for the whole territory.
s = S("0", "HK", zoom=10, **HOOK); c = STOP(s, "s0", 0.0, k=1.3, shake=0.2)
for t_, f_ in ((0.12, "s1"), (0.24, "s2"), (0.36, "default")): act(s, t_, c, face=f_)
act(s, 0.36, c, pop=1.2); act(s, 0.0, "alaskaH", face="default", shake=0.4)
s = S("about two", "HK", (0.0, 0.85, -3.0), 4.8, -6, pitch=14, pitchTo=4); c = STOP(s, "default"); act(s, rel(s, "two"), c, pop=1.3, shake=0.5); act(s, rel(s, "two"), "alaskaH", shake=0.6); snap(s, rel(s, "two"), 9)
s = crane("In 1867", "DL", (0.0, 1.0, -2.4), 6.4, 22, 2, 36, 8); c = STOP(s, "default"); act(s, rel(s, "1867"), c, face="esc", pop=1.3, shake=0.4); ft(s, "sewD", ["happy", "smug"]); ft(s, "envD", ["shocked", "happy"])
s = S("the United", "DL", (0.0, 1.0, -2.4), 4.8, -8, pitch=6, zoom=12, dof=dict(focus="sewD", blur=0.4)); STOP(s, "esc"); ft(s, "sewD", ["smug", "happy"]); ft(s, "envD", ["happy", "smug"])
s = S("Russia", "DL", (3.6, 0.8, -2.8), 4.2, 10, pitch=6, zoom=-10, pan=(4, 0), dof=dict(focus="checkD", blur=0.4)); c = STOP(s, "wait", 0.05, k=1.3, shake=0.4); act(s, rel(s, "72"), "checkD", shake=0.6)
s = crane("for the whole", "HK", (0.0, 0.7, -3.0), 6.0, -24, 4, 34, 8); act(s, 0.1, "alaskaH", shake=0.3)
# ---- Newspapers mocked the deal as Seward's Folly and Seward's Icebox. Critics called it a frozen wasteland fit only for polar bears.
s = S("Newspapers mocked", "NP", (0.0, 0.85, -2.9), 5.0, 8, pitch=6, zoom=-10, pan=(-4, 0)); act(s, 0.1, "paperN", shake=0.3)
s = S("Seward's Folly", "NP", (0.0, 0.85, -2.9), 4.2, -6, pitch=6, zoom=12, type="macro", dof=dict(focus="paperN", blur=0.5)); act(s, 0.0, "paperN", pop=1.2, shake=0.8); snap(s, 0.05, 10)
s = crane("and Seward's", "IC", (0.0, 0.85, -2.9), 6.0, 22, 2, 38, 8); act(s, rel(s, "Icebox"), "iceI", face="open", shake=0.6)
s = S("Critics called", "WS", (-3.0, 1.0, -2.4), 4.6, 8, pitch=14, pitchTo=4); ft(s, "critW", ["smug", "happy"]); T(s, "waste", at=rel(s, "wasteland"), dy=0.38, wf=0.6)
s = S("fit only", "WS", (0.8, 0.6, -2.8), 6.0, -8, pitch=6, zoom=12); act(s, rel(s, "polar"), "bearsW", hop=0.15, shake=0.4)
# ---- You see, the land was more than twice the size of Texas. Then prospectors found gold in the frozen ground. Later, oil turned up too.
s = crane("You see", "TX", (0.0, 0.7, -2.9), 6.8, -22, 2, 56, 12)
s = S("twice the", "TX", (0.0, 1.8, -2.4), 6.6, 0, zoom=13, pan=(-6, 0), type="cutaway", long=True, diagram=dict(kind="counter", title="MORE THAN TWICE", items=["2X TEXAS"])); snap(s, 0.05, 8)
s = S("of Texas", "TX", (0.0, 0.75, -2.9), 5.2, 10, pitch=6, zoom=12); act(s, 0.05, "cmpT", pop=1.2, shake=0.5)
s = S("Then prospectors", "GD", (-1.4, 1.0, -2.4), 4.6, 8, pitch=6, zoom=-10, pan=(-6, 0)); ft(s, "minG", ["shocked", "happy"])
s = S("gold in", "GD", (1.2, 0.55, -2.8), 4.4, -10, pitch=8, zoom=12, type="macro", dof=dict(focus="panG", blur=0.5)); act(s, 0.05, "panG", shake=0.6); T(s, "goldc", at=0.1, dy=0.38, wf=0.62); cfx(s, 0.5, "glint", "panG", 0.5)
s = crane("Later oil", "OL", (0.0, 1.0, -2.9), 6.6, 22, 2, 36, 8); act(s, rel(s, "oil"), "derO", face="gush", shake=0.7); snap(s, rel(s, "oil"), 9)
# ---- The icebox everyone laughed at became a treasure chest. Today it is the largest state in the country.
s = S("The icebox", "IC", (0.0, 0.85, -2.9), 5.0, -6, pitch=-2, pitchTo=10); act(s, 0.0, "iceI", face="default", shake=0.3)
s = S("became a", "IC", (0.0, 0.85, -2.9), 4.4, 8, pitch=6, zoom=12, type="macro", dof=dict(focus="iceI", blur=0.5)); act(s, rel(s, "treasure"), "iceI", face="treasure", pop=1.2, shake=0.7); T(s, "treas", at=rel(s, "treasure"), dy=0.38, wf=0.5)
s = crane("it is the", "TR", (0.0, 0.75, -2.9), 6.6, -22, 2, 40, 8); act(s, rel(s, "largest"), "podT", shake=0.6); snap(s, rel(s, "largest"), 9)
# ---- Send this to anyone who thinks a bad deal stays bad. Remember, the critics laughed because
s = S("Send this", "DL", (-0.6, 1.05, -2.4), 4.2, 10, pitch=6, zoom=12, dof=dict(focus="sewD", blur=0.4)); ft(s, "sewD", ["smug", "happy"]); cfx(s, 0.3, "glint", "sewD", 0.5)
s = S("who thinks", "TR", (4.0, 0.75, -2.9), 5.6, 12, pitch=6, yawTo=-4); act(s, rel(s, "stays"), "scaleT", face="tip", shake=0.6)
s = S("Remember", "HK", HOOK["anchor"], round(HOOK["dist"] * 0.9, 3), HOOK["yaw"], pitch=HOOK["pitch"], zoom=-10, pan=(0, 0)); s.pop("out"); s.pop("outDur"); act(s, 0.0, "alaskaH", face="laugh", shake=0.4); act(s, rel(s, "because"), "alaskaH", face="default", shake=0.5)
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
ATM = dict(HK=dict(bokeh=BK(0.5)), DL=dict(dust=D_(20), rays=dict(angle=22, intensity=0.6)), NP=dict(bokeh=BK(0.5)), IC=dict(dust=D_(24), rays=dict(angle=26, intensity=0.6)), WS=dict(dust=D_(30), rays=dict(angle=12, intensity=0.7)),
           TX=dict(dust=D_(22), rays=dict(angle=20, intensity=0.6)), GD=dict(dust=D_(26), rays=dict(angle=16, intensity=0.8)), OL=dict(bokeh=BK(0.55)), TR=dict(dust=D_(28), rays=dict(angle=10, intensity=0.9)))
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
MOOD = dict(HK="aurora", DL="treaty", NP="dusk", IC="icehouse", WS="tundra", TX="maptable", GD="canyon", OL="oilnight", TR="sunrise")
light, cur = [{"t": 0, "mood": "aurora"}], "aurora"
for k, s in enumerate(shots):
    m = MOOD[LOC[id(s)]]
    if m != cur and s.get("type") != "cutaway": light.append({"t": round(max(0.0, starts[k] - 0.2), 3), "mood": m, "fade": 0.4}); cur = m
spec = {
    "fps": 30, "audio": {"voice": "audio/voice.mp3", "music": "audio/music.mp3", "musicDb": -11},
    "words": "audio/words.json", "captions": CAPX, "font": "fonts/Montserrat-ExtraBold.ttf", "contactShadow": 0.6, "seed": 22,
    "moods": {"aurora": {"sun": {"azimuth": 160, "elevation": 36, "color": "#eefcff", "intensity": 2.7}, "sky": {"top": "#283c8c", "horizon": "#5ac8c8"}, "fill": {"sky": "#e6f4ff", "ground": "#4a5a7a", "intensity": 2.2}},
              "treaty": {"sun": {"azimuth": 150, "elevation": 36, "color": "#fff6e4", "intensity": 2.6}, "sky": {"top": "#146e5a", "horizon": "#5ab496"}, "fill": {"sky": "#f6fff8", "ground": "#5a3a30", "intensity": 2.2}},
              "dusk": {"sun": {"azimuth": 240, "elevation": 22, "color": "#ffe4e8", "intensity": 2.6}, "sky": {"top": "#966ec8", "horizon": "#ffaab4"}, "fill": {"sky": "#fff4f8", "ground": "#6a5a6a", "intensity": 2.0}},
              "icehouse": {"sun": {"azimuth": 80, "elevation": 40, "color": "#f4fcff", "intensity": 2.5}, "sky": {"top": "#78d2f0", "horizon": "#dcf5ff"}, "fill": {"sky": "#f8fdff", "ground": "#6a6a6a", "intensity": 1.7}},
              "tundra": {"sun": {"azimuth": 250, "elevation": 14, "color": "#ffe8ec", "intensity": 2.5}, "sky": {"top": "#96c8f5", "horizon": "#ffc8d2"}, "fill": {"sky": "#fbfcff", "ground": "#8a8aa0", "intensity": 1.6}},
              "maptable": {"sun": {"azimuth": 210, "elevation": 30, "color": "#ffecd0", "intensity": 2.6}, "sky": {"top": "#ffaa5a", "horizon": "#ffe6b4"}, "fill": {"sky": "#fff6ec", "ground": "#7a5a3a", "intensity": 1.8}},
              "canyon": {"sun": {"azimuth": 230, "elevation": 18, "color": "#ffdcb0", "intensity": 2.7}, "sky": {"top": "#ffaa50", "horizon": "#ffe696"}, "fill": {"sky": "#fff4e6", "ground": "#7a5a40", "intensity": 1.9}},
              "oilnight": {"sun": {"azimuth": 170, "elevation": 34, "color": "#fff0e0", "intensity": 2.7}, "sky": {"top": "#1e5a6e", "horizon": "#50aaaa"}, "fill": {"sky": "#f2fbfb", "ground": "#3a5050", "intensity": 2.5}},
              "sunrise": {"sun": {"azimuth": 180, "elevation": 20, "color": "#fff0d8", "intensity": 2.7}, "sky": {"top": "#ff96b4", "horizon": "#ffdc82"}, "fill": {"sky": "#fff6f0", "ground": "#8a5a5a", "intensity": 1.8}}},
    "lighting": light, "ground": {"texture": TEX + "pave.jpg", "repeat": [175, 175], "size": 1400},
    "backdrop": {"image": "bg/sky.jpg", "blur": 4}, "ink": {"set": 4},
    "fxLook": {"ink": "#271925", "accent": "#ffb800", "paper": ["#8cd2f0", "#6ebedc"], "dofPx": 8, "particle": "#f4fcff", "bokehColor": "#a0ffdc", "ray": "#fff6e6", "raySide": -1},
    "fx": FX, "characters": chars, "props": props, "shots": shots, "end": DURATION,
}

# ---- music + effects synthesised to the word timings: full energy from frame 1
CUE = dict(yousee="You see", today="Today", two="two", y1867="1867", russia="Russia", n72="72", whole="whole", newspapers="Newspapers", folly="Folly", icebox="Icebox", critics="Critics", wasteland="wasteland",
           bears="bears", twice="twice", texas="Texas", prospectors="prospectors", gold="gold", oil="oil", treasure="treasure", largest="largest", send="Send", stays="stays", laughed2="laughed#2", because="because")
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
