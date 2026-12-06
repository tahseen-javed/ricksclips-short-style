#!/usr/bin/env python3
"""Generate short.json (and the word-cued music) for video 48: Happy Birthday was once a song you had to pay to sing on screen.
usage: build_short.py <project folder>
Seven sets 70 units apart: HK coral sunset rooftop party (hook + loop: the zipped, padlocked cake with a PAY TO SING tag; scratch-off StopperText),
LV maple-amber Louisville street, CL mint 1893 classroom, VT navy-brass record vault, PR crimson red-carpet premiere, PZ lemon pizza parlor, CT slate courtroom.
Shots 0.8-1.8 s, every neighbour a different move. Open loop: WHO CASHED IN? -> the music company, then the judge, then the cake sings free."""
import json, os, sys, subprocess, math
import scene_base as base
from scene_base import *

base.X.clear(); base.X.update(HK=0, LV=70, CL=140, VT=210, PR=280, PZ=350, CT=420)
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


yard("HK", "roof.png", "roofl.jpg"); box("HK", 0.0, 0.0, -3.0, [1.9, 0.42, 1.1], color="#8f5bff")
yard("LV", "street.png", "streetfl.jpg")
yard("CL", "mintroom.png", "mintfl.jpg")
yard("VT", "vault.png", "vaultfl.jpg")
yard("PR", "carpet.png", "carpetfl.jpg")
yard("PZ", "pizza.png", "pizzafl.jpg")
yard("CT", "marble.png", "marblefl.jpg")

# ================================================================== CHARACTERS (cards + background decor carry "_" in the id: not frame-checked; hero props are)
put("heroH", "hero", pos("HK", 0.0, 0.44, -3.0), 1.65); put("reelH", "reel", pos("HK", -4.2, 0.04, -2.9), 1.3); put("catH", "cat", pos("HK", 4.2, 0.04, -2.9), 1.4)
human("juneL", "june", pos("LV", -1.5, 0.04, -2.4), face="happy", h=1.5); human("mayL", "may", pos("LV", -0.3, 0.04, -2.4), face="happy", h=1.5)
put("lampL", "lamp", pos("LV", 3.0, 0.04, -2.9), 1.7); put("calL", "cal", pos("LV", -4.4, 0.04, -2.9), 1.3)
put("bellC", "bell", pos("CL", 0.0, 0.04, -3.0), 1.4)
human("vanceV", "vance", pos("VT", -0.9, 0.04, -2.4), face="happy", h=1.5); put("deedV", "deed", pos("VT", 2.8, 0.04, -2.9), 1.5); put("mbagV", "mbag", pos("VT", -4.0, 0.04, -2.9), 1.4)
put("tillP", "till", pos("PR", 0.0, 0.04, -3.0), 1.4); put("crowdP", "crowd", pos("PR", 4.2, 0.04, -3.0), 1.45)
put("bandZ", "band", pos("PZ", 0.0, 0.04, -3.0), 1.3); put("tvZ", "tv", pos("PZ", 3.8, 0.04, -2.9), 1.3); put("piggyZ", "piggy", pos("PZ", -3.8, 0.04, -2.9), 1.2)
human("roweT", "rowe", pos("CT", -0.9, 0.04, -2.4), face="happy", h=1.5); put("deedT", "deed", pos("CT", 2.8, 0.04, -2.9), 1.5)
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


HOOK = dict(anchor=(0.0, 1.2, -3.0), dist=6.0, yaw=-8, pitch=6)
CAPX = dict(wordsPer=1, accent="#8f5bff", accentFrom=say("Send"), holdLast=True, accentWords=["happy", "birthday", "pay", "sing", "screen", "sisters", "louisville", "kentucky", "1893", "classroom", "good",
            "morning", "company", "owned", "lyrics", "film", "fees", "sitcoms", "strange", "paying", "federal", "judge", "not", "valid", "14", "million", "friend", "worst", "free", "loud"])
def STOP(s, face, at=0.0, k=None, shake=None):                 # StopperText: a scratch-off ticket plate, re-placed in every hook shot, a gold coin scratches the new line free
    cid = T(s, "stop", at=at, dy=0.35, wf=0.62, hf=0.24); act(s, at, cid, face=face)
    if k: act(s, at, cid, pop=k)
    if shake: act(s, at, cid, shake=shake)
    return cid
def SCR(s, c, t0, pre):                                        # silver foil covers the plate, the coin scrapes it away in three passes, the clean line pops
    act(s, t0, c, face=pre + "0", shake=0.3); act(s, t0 + 0.1, c, face=pre + "1"); act(s, t0 + 0.2, c, face=pre + "2"); act(s, t0 + 0.32, c, face=pre, pop=1.15)
# ---- Happy Birthday was once a song you had to pay to sing on screen.
s = S("0", "HK", zoom=10, **HOOK); c = STOP(s, "default", 0.0, k=1.2, shake=0.2); act(s, 0.0, "heroH", shake=0.4)
s = S("once a", "HK", (0.0, 1.2, -3.0), 5.6, 12, pitch=6, yawTo=2, zoom=4, type="macro", dof=dict(focus="heroH", blur=0.4)); c = STOP(s, "default"); act(s, 0.05, "heroH", pop=1.15, shake=0.5); snap(s, 0.05, 10)
s = S("pay to sing", "HK", (0.15, 1.15, -3.0), 5.2, -10, pitch=4, zoom=12, type="macro", dof=dict(focus="heroH", blur=0.5)); c = STOP(s, "default"); SCR(s, c, 0.1, "b"); act(s, rel(s, "sing"), "heroH", shake=0.6)
s = S("on screen", "HK", (-4.2, 0.85, -2.9), 5.6, 8, pitch=6, yawTo=-2, zoom=8); c = STOP(s, "b"); act(s, 0.05, "reelH", pop=1.2, shake=0.5)
# ---- The tune came from two sisters in Louisville, Kentucky, back in 1893.
s = crane("The tune", "LV", (-0.9, 0.8, -2.4), 6.8, -18, 2, 34, 8); c = STOP(s, "b"); SCR(s, c, 0.25, "c"); ft(s, "juneL", ["happy", "shocked", "happy"]); ft(s, "mayL", ["shocked", "happy", "happy"])
s = S("two sisters", "LV", (-0.9, 0.85, -2.4), 5.8, 14, pitch=6, yawTo=4, zoom=6); T(s, "twoc", at=0.05, dy=0.37, wf=0.6); ft(s, "juneL", ["shocked", "happy"]); ft(s, "mayL", ["happy", "shocked"])
s = S("Louisville", "LV", (3.0, 1.0, -2.9), 5.8, -8, pitch=6, zoom=10, type="macro", dof=dict(focus="lampL", blur=0.5)); act(s, 0.05, "lampL", pop=1.2, shake=0.5)
s = S("back in", "LV", (-4.4, 0.85, -2.9), 5.4, 10, pitch=6, zoom=-10); act(s, rel(s, "1893"), "calL", face="slam", pop=1.25, shake=0.7); snap(s, rel(s, "1893"), 9)
# ---- It started as a classroom song called Good Morning to All.
s = S("It started", "CL", (0.0, 1.8, -2.4), 6.6, 0, zoom=8, pan=(-3, 0), type="cutaway", long=True, diagram=dict(kind="timeline", title="THE TUNE", items=["1893", "CLASSROOM SONG"]))
s = S("called Good", "CL", (0.0, 0.9, -3.0), 5.8, -12, pitch=6, yawTo=-2, zoom=10, dof=dict(focus="bellC", blur=0.4)); act(s, rel(s, "Good"), "bellC", face="write", pop=1.2, shake=0.5)
# ---- You see, a music company claimed it owned the birthday lyrics.
s = crane("You see", "VT", (-0.5, 0.8, -2.4), 6.6, 18, 0, 34, 8); ft(s, "vanceV", ["happy", "shocked", "happy"])
s = S("claimed", "VT", (2.8, 0.95, -2.9), 5.4, -10, pitch=6, zoom=12, type="macro", dof=dict(focus="deedV", blur=0.5)); act(s, rel(s, "owned"), "deedV", face="owned", pop=1.25, shake=0.6); snap(s, rel(s, "owned"), 9)
s = S("birthday lyrics", "VT", (2.8, 0.9, -2.9), 6.0, 12, pitch=8, zoom=-10); act(s, rel(s, "lyrics"), "deedV", shake=0.4)
# ---- Film studios paid fees to use them.
s = crane("Film studios", "PR", (0.0, 0.8, -3.0), 6.8, -18, 2, 34, 8); act(s, 0.0, "tillP", shake=0.3)
s = S("fees", "PR", (0.0, 0.95, -3.0), 5.4, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="tillP", blur=0.5)); act(s, 0.05, "tillP", face="paid", pop=1.25, shake=0.6)
# ---- Restaurants and sitcoms invented strange new birthday songs to avoid paying.
s = crane("Restaurants", "PZ", (0.0, 0.8, -3.0), 7.0, 18, 0, 34, 8); act(s, 0.0, "bandZ", shake=0.3)
s = S("invented", "PZ", (0.0, 0.9, -3.0), 5.6, -10, pitch=6, zoom=12, type="macro", dof=dict(focus="bandZ", blur=0.5)); act(s, rel(s, "strange"), "bandZ", face="sing", pop=1.2, shake=0.6); snap(s, rel(s, "strange"), 9); cfx(s, rel(s, "new"), "question", "bandZ", 0.6)
s = S("birthday songs", "PZ", (3.8, 0.85, -2.9), 5.8, 12, pitch=6, yawTo=4, zoom=8); act(s, 0.05, "tvZ", pop=1.2, shake=0.5)
s = S("to avoid", "PZ", (-3.8, 0.8, -2.9), 5.6, -12, pitch=6, zoom=-10); T(s, "avoidc", at=rel(s, "avoid"), dy=0.37, wf=0.66); act(s, rel(s, "paying"), "piggyZ", face="shut", pop=1.2, shake=0.5)
# ---- Then a federal judge ruled the claim was not valid.
s = crane("Then a", "CT", (-0.5, 0.8, -2.4), 6.6, -18, 2, 34, 8); T(s, "judgec", at=rel(s, "federal"), dy=0.37, wf=0.6); ft(s, "roweT", ["happy", "shocked", "shocked"])
s = S("ruled the", "CT", (2.8, 0.95, -2.9), 5.4, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="deedT", blur=0.5)); act(s, rel(s, "not"), "deedT", face="void", pop=1.25, shake=0.7); snap(s, rel(s, "not"), 9)
# ---- The company agreed to pay 14 million dollars.
s = S("The company agreed", "VT", (-0.9, 0.85, -2.4), 6.0, -12, pitch=6, yawTo=-4, zoom=6); act(s, 0.0, "vanceV", face="shocked"); act(s, rel(s, "agreed"), "vanceV", pop=1.1, shake=0.4); cfx(s, rel(s, "agreed"), "sweat", "vanceV", 0.6)
s = S("14 million", "VT", (-4.0, 0.6, -2.9), 5.4, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="mbagV", blur=0.5)); act(s, 0.05, "mbagV", pop=1.25, shake=0.6)
# ---- Send this to the friend who sings it worst.
s = S("Send this", "HK", (4.2, 0.85, -2.9), 5.8, -14, pitch=6, yawTo=-4, zoom=10, dof=dict(focus="catH", blur=0.4)); act(s, rel(s, "friend"), "catH", pop=1.2, shake=0.5)
s = S("who sings", "HK", (4.2, 0.95, -2.9), 5.2, 10, pitch=6, zoom=12, type="macro", dof=dict(focus="catH", blur=0.5)); act(s, rel(s, "worst"), "catH", face="worst", pop=1.2, shake=0.6); snap(s, rel(s, "worst"), 9); T(s, "worstc", at=rel(s, "sings"), dy=0.37, wf=0.66)
# ---- It is free now, so sing it loud, because Happy Birthday
s = S("It is free", "HK", (0.0, 1.15, -3.0), 5.8, -10, pitch=6, yawTo=2, zoom=10); act(s, rel(s, "free"), "heroH", face="free", pop=1.25, shake=0.6); T(s, "freec", at=rel(s, "free"), dy=0.3, wf=0.4)
s = crane("so sing", "PR", (4.2, 0.9, -3.0), 6.8, 18, 0, 30, 8); act(s, rel(s, "loud"), "crowdP", face="loud", pop=1.2, shake=0.5)
s = S("because Happy", "HK", HOOK["anchor"], round(HOOK["dist"] * 0.9, 3), HOOK["yaw"], pitch=HOOK["pitch"], zoom=-10, pan=(0, 0)); s.pop("out"); s.pop("outDur"); act(s, 0.0, "heroH", face="happy", shake=0.3); act(s, rel(s, "Happy"), "heroH", face="default", pop=1.1, shake=0.5)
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
ATM = dict(HK=dict(dust=D_(22), rays=dict(angle=14, intensity=0.7)), LV=dict(dust=D_(26), rays=dict(angle=22, intensity=0.8)), CL=dict(dust=D_(20), rays=dict(angle=18, intensity=0.6)), VT=dict(bokeh=BK(0.55), rays=dict(angle=20, intensity=0.5)),
           PR=dict(bokeh=BK(0.6), rays=dict(angle=12, intensity=0.6)), PZ=dict(dust=D_(18), rays=dict(angle=16, intensity=0.5)), CT=dict(dust=D_(20), rays=dict(angle=24, intensity=0.7)))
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
MOOD = dict(HK="roof", LV="street", CL="classroom", VT="vault", PR="premiere", PZ="pizza", CT="court")
light, cur = [{"t": 0, "mood": "roof"}], "roof"
for k, s in enumerate(shots):
    m = MOOD[LOC[id(s)]]
    if m != cur and s.get("type") != "cutaway": light.append({"t": round(max(0.0, starts[k] - 0.2), 3), "mood": m, "fade": 0.4}); cur = m
spec = {
    "fps": 30, "audio": {"voice": "audio/voice.mp3", "music": "audio/music.mp3", "musicDb": -11},
    "words": "audio/words.json", "captions": CAPX, "font": "fonts/Montserrat-ExtraBold.ttf", "contactShadow": 0.6, "seed": 22,
    "moods": {"roof": {"sun": {"azimuth": 200, "elevation": 26, "color": "#ffe0c8", "intensity": 2.5}, "sky": {"top": "#ff6e6e", "horizon": "#ffbe6e"}, "fill": {"sky": "#fff2ea", "ground": "#7a3448", "intensity": 2.0}},
              "street": {"sun": {"azimuth": 170, "elevation": 32, "color": "#fff0d0", "intensity": 2.5}, "sky": {"top": "#ff9a50", "horizon": "#ffe2aa"}, "fill": {"sky": "#fff6e6", "ground": "#6a4028", "intensity": 2.0}},
              "classroom": {"sun": {"azimuth": 150, "elevation": 40, "color": "#f6fff6", "intensity": 2.3}, "sky": {"top": "#3aa888", "horizon": "#c8f0dc"}, "fill": {"sky": "#f4fff8", "ground": "#2a6a54", "intensity": 1.9}},
              "vault": {"sun": {"azimuth": 180, "elevation": 38, "color": "#fff0d8", "intensity": 2.6}, "sky": {"top": "#28327a", "horizon": "#6a6ec0"}, "fill": {"sky": "#f2f0ff", "ground": "#2a2a64", "intensity": 2.5}},
              "premiere": {"sun": {"azimuth": 160, "elevation": 36, "color": "#fff0e0", "intensity": 2.6}, "sky": {"top": "#8a1438", "horizon": "#e05a6a"}, "fill": {"sky": "#fff0f0", "ground": "#5a1428", "intensity": 2.4}},
              "pizza": {"sun": {"azimuth": 150, "elevation": 40, "color": "#fffaf0", "intensity": 2.2}, "sky": {"top": "#e8b830", "horizon": "#fff0b0"}, "fill": {"sky": "#fffaf0", "ground": "#8a5a20", "intensity": 1.7}},
              "court": {"sun": {"azimuth": 170, "elevation": 38, "color": "#f4f6ff", "intensity": 2.5}, "sky": {"top": "#3c5082", "horizon": "#a0b4dc"}, "fill": {"sky": "#f4f6ff", "ground": "#2a3460", "intensity": 2.2}}},
    "lighting": light, "ground": {"texture": TEX + "pave.jpg", "repeat": [175, 175], "size": 1400},
    "backdrop": {"image": "bg/sky.jpg", "blur": 4}, "ink": {"set": 4},
    "fxLook": {"ink": "#271925", "accent": "#8f5bff", "paper": ["#b8a0f0", "#a48ae0"], "dofPx": 8, "particle": "#fff6ee", "bokehColor": "#c8a0ff", "ray": "#fff4e8", "raySide": -1},
    "fx": FX, "characters": chars, "props": props, "shots": shots, "end": DURATION,
}

# ---- music + effects synthesised to the word timings: full energy from frame 1
CUE = dict(yousee="You see", then="Then a", send="Send", pay="pay#1", screen="screen", tune="tune", sisters="sisters", louisville="Louisville", y1893="1893", classroom="classroom", good="Good", owned="owned", fees="fees",
           sitcoms="sitcoms", strange="strange", paying="paying", federal="federal", notv="not", n14="14", friend="friend", worst="worst", free="free", loud="loud")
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
