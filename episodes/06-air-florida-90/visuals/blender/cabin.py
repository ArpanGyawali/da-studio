"""The cabin of lights: 79 people on board as 79 small lights, six of them near the tail a little warmer.
Which seat is lit is a sketch, not the real seating plan. Shots: pull (o14, starts on one light, match cut from river.py lastlight),
aisle (o15, flies to the cockpit door), goout (f06, all but six go out), oneleft (g06-g07: starts with the 74 who died on board, one stays lit), one (n03, that light alone).
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"pull": 3.2, "aisle": 2.6, "goout": 7.2, "oneleft": 17.6, "one": 8.4}
a = args(SHOTS); secs = SHOTS[a.shot]; reset()
import kit
SEAT = mat("seat", (.035, .05, .085), .85); WALL = mat("wall", (.055, .07, .095), .7); BIN = mat("bin", (.07, .085, .11), .55); FLOOR = mat("floor", (.03, .035, .05), .9)
WIN = mat("window", (.30, .46, .70), emit=.55); WARM = mat("warm", (1, .42, .10), emit=9); PALE = mat("pale", (1, .70, .42), emit=5); DOOR = mat("door", (.35, .75, .62), emit=.5)
ROWS, PITCH = 24, .82; X = [-1.42, -.94, -.46, .46, .94, 1.42]   # tail at y = 0, cockpit at +y
END = ROWS * PITCH + 2.0

# tube, floor, bins, windows
n = 28; V, F = [], []
for y in (-2.2, END):
    V += [(1.86 * math.cos(math.radians(-32 + 244 * q / n)), y, 1.12 + 1.50 * math.sin(math.radians(-32 + 244 * q / n))) for q in range(n + 1)]
obj("tube", V, [(q, q + 1, n + 2 + q, n + 1 + q) for q in range(n)], WALL, True); obj("floor", [(-1.8, -2.2, 0), (1.8, -2.2, 0), (1.8, END, 0), (-1.8, END, 0)], [(0, 1, 2, 3)], FLOOR)
for s in (1, -1):
    b = prim("cube", BIN, (.55, END + 2, .36), size=1, location=(1.18 * s, END / 2 - 1, 1.98)); m = b.modifiers.new("b", "BEVEL"); m.width = .12; m.segments = 4
    for k in range(ROWS + 1): w = prim("cube", WIN, (.02, .23, .33), size=1, location=(1.80 * s, .35 + k * PITCH, 1.24)); w.rotation_euler = (0, -.08 * s, 0)
prim("cube", WALL, (3.7, .06, 2.9), size=1, location=(0, END, 1.3)); prim("cube", WALL, (3.7, .06, 2.9), size=1, location=(0, -2.15, 1.3)); prim("cube", DOOR, (.62, .02, 1.75), size=1, location=(0, END - .05, .95))

# one seat, copied
def seat_mesh():
    parts = [((.44, .11, .66), (0, -.22, .78)), ((.44, .46, .15), (0, .03, .42)), ((.30, .10, .17), (0, -.25, 1.16)), ((.05, .42, .06), (.235, .02, .60)), ((.05, .42, .06), (-.235, .02, .60))]; V, F = [], []
    for (sx, sy, sz), (x, y, z) in parts:
        k = len(V); V += [(x + sx * i / 2, y + sy * j / 2, z + sz * l / 2) for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]
        F += [tuple(k + q for q in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    return V, F
sv, sf = seat_mesh(); first = obj("seat", sv, sf, SEAT); first.location = (X[0], .35, 0); md = first.modifiers.new("b", "BEVEL"); md.width = .04; md.segments = 3
seats = [(r, c) for r in range(ROWS) for c in range(6)]
for r, c in seats[1:]:
    o = bpy.data.objects.new("seat", first.data); link(o); o.location = (X[c], .35 + r * PITCH, 0); q = o.modifiers.new("b", "BEVEL"); q.width = .04; q.segments = 2

# 79 lights: 74 in seats, 5 crew (two in front of the door, one forward, two aft)
six = [(1, 3), (0, 1), (2, 4), (3, 2), (2, 0), (1, 5)]; pool = [s for s in seats if s not in six and s[0] > 3]; random.shuffle(pool); take = six[1:] + pool[:69 - 0]
at = lambda r, c: Vector((X[c], .35 + r * PITCH - .02, 1.36))
crew = [Vector((-.35, END + .7, 1.36)), Vector((.35, END + .7, 1.36)), Vector((.95, END - .9, 1.36)), Vector((-.8, -1.2, 1.36)), at(*six[0])]
lives = [(at(r, c), (r, c) in six) for r, c in take] + [(p, k == 4) for k, p in enumerate(crew)]
assert len(lives) == 79 and sum(w for _, w in lives) == 6, len(lives)
hero = at(*six[0]); E = []
for p, w in lives: E.append((person(p, WARM if w else PALE, r=.042 if w else .032, energy=3.4 if w else 1.5), p, w))

def fade(e, t0, dur, to=0.):
    """A light goes out like breath on glass: it shrinks and its lamp dims."""
    lamp = next(c for c in e.children if c.type == "LIGHT"); en = lamp.data.energy; f0, f1 = int(t0 * FPS), int((t0 + dur) * FPS)
    e.scale = (1, 1, 1); e.keyframe_insert("scale", frame=f0); e.scale = (max(to, .001),) * 3; e.keyframe_insert("scale", frame=f1)
    lamp.data.energy = en; lamp.data.keyframe_insert("energy", frame=f0); lamp.data.energy = en * to; lamp.data.keyframe_insert("energy", frame=f1)

if a.shot == "goout":
    for e, p, w in E:
        if not w: fade(e, 1.0 + 3.4 * (1 - p.y / (END + 1)) + random.uniform(-.25, .25), .55)
if a.shot == "oneleft":
    k = 0
    for e, p, w in sorted(E, key=lambda q: -q[1].y):
        if (p - hero).length < .01: continue
        if w: e.scale = (.001,) * 3; next(c for c in e.children if c.type == "LIGHT").data.energy = 0   # the five who lived are not among these 74
        else: fade(e, 3.0 + 6.2 * k / 72, 1.0); k += 1
if a.shot == "one":
    for e, p, w in E:
        if (p - hero).length > .01: e.scale = (.001,) * 3; next(c for c in e.children if c.type == "LIGHT").data.energy = 0

world((.05, .08, .13), .35, .035, ((0, END / 2 - 1, 1.3), (3.6, END + 3, 2.6)))
if a.shot == "pull":      # frame 0 = the light alone, dead centre, then back along the aisle and up
    L = [(0, hero + Vector((-.02, -.62, .03))), (1.0, (.18, -.55, 1.48)), (3.2, (0, -1.95, 1.80))]; T = [(0, hero), (1.0, hero + Vector((-.1, .6, .02))), (3.2, (0, 9, 1.10))]
    camera(secs, lambda t: path(L, t), lambda t: path(T, t), 28, 1.4, lambda t: path([(0, hero), (3.2, hero + Vector((0, 2.2, 0)))], t), .012)
elif a.shot == "aisle":   # accelerates to the door
    camera(secs, lambda t: (0, -1.6 + (END + .9) * (t / secs) ** 2.2, 1.55), lambda t: (0, END + 6, 1.30), 22, 0, None, .02)
elif a.shot == "goout":
    camera(secs, lambda t: (0, END - 1.2 - .25 * t, 1.78), lambda t: (0, 0, 1.12), 26, 0)
elif a.shot == "one":
    camera(secs, lambda t: hero + Vector((-.42 + .02 * t, 1.5 - .06 * t, .16)), lambda t: hero, 35, 1.8)
else:
    L = [(0, (0, END - 1.0, 1.85)), (9.4, (0, END - 2.8, 1.8)), (15.5, hero + Vector((-.2, 1.1, .16)))]; T = [(0, (0, 0, .8)), (9.4, (0, 0, .95)), (15.5, hero)]
    camera(secs, lambda t: path(L, t), lambda t: path(T, t), 28, 0)
finish(a, secs, exposure=1.0, blur=a.shot == "aisle")
