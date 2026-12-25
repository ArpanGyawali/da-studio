"""The take-off run as a model: plain jet, white runway, and two ideas drawn in light.
Glass jet = where it should be. Green line = where they could still stop. Tag: "Model, not to scale" (the runway is shortened).
Shots: roll (c01), slow (c03), ghost (c04), stop80 (c07), stop120 (c10), stopoff (c12), lift (c12).
Facts: S1 p.65 (could have stopped, even at 120 knots), p.81 (slow acceleration). Text and speed numbers are added in Remotion.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"roll": 4.2, "slow": 3.2, "ghost": 3.6, "stop80": 4.0, "stop120": 7.8, "stopoff": 5.0, "lift": 5.2}
a = args(SHOTS); secs = SHOTS[a.shot]; reset()
SNOW = mat("snow", (.86, .90, .95), .9, bump=.6, bump_scale=.25); TAR = mat("slush", (.13, .15, .18), .32, bump=.35, bump_scale=.7); MARK = mat("mark", (.62, .66, .70), .7)
SKIN = mat("skin", (.80, .82, .84), .35, .1); METAL = mat("metal", (.42, .46, .50), .3, .7); DARK = mat("dark", (.012, .014, .018), .35)
EDGE = mat("edge", (1, .80, .52), emit=26); RED = mat("red", (1, .06, .03), emit=26); GREEN = mat("green", (.10, 1, .42), emit=7); FLAKE = mat("flake", (.9, .95, 1), .9, emit=.35)
GLASS = mat("ghost", (.35, .78, 1), .15, emit=.9, alpha=.16)
END = 620.   # end of the model runway

obj("field", [(-600, -300, -.06), (600, -300, -.06), (600, 1500, -.06), (-600, 1500, -.06)], [(0, 1, 2, 3)], SNOW); obj("rwy", [(-23, -200, 0), (23, -200, 0), (23, END, 0), (-23, END, 0)], [(0, 1, 2, 3)], TAR)
for k in range(20): prim("cube", MARK, (.9, 22, .012), size=1, location=(0, -180 + k * 42, .006))
for k in range(30):
    for s in (1, -1): prim("uv_sphere", EDGE, radius=.2, segments=12, ring_count=8, location=(24.2 * s, -190 + k * 28, .5))
for k in range(17): prim("uv_sphere", RED, radius=.26, segments=12, ring_count=8, location=(-24 + 3 * k, END + 1, .5))

START, V0, ACC = {"roll": (0, 2, 5), "slow": (30, 2.0, .9), "ghost": (70, 20, 2.2), "stop80": (180, 30, 2.5), "stop120": (120, 42, 2.5), "stopoff": (300, 48, 2.5), "lift": (520, 54, 2.0)}[a.shot]
y = lambda t: START + V0 * t + ACC * t * t / 2
jet = airliner(SKIN, METAL, DARK)
up = (lambda t: max(0, t - .7) ** 2 * .9) if a.shot == "lift" else (lambda t: 0)
move(jet, secs, lambda t: (0, y(t), up(t)))
if a.shot == "lift":
    def tilt(t): return (min(.30, max(0, t - .3) * .22), .035 * math.sin(t * 3.1), 0)
    move(jet, secs, tilt, "rotation_euler")
light("SPOT", (0, 12, 2.2), 30000, (1, .95, .85), jet, spot_size=.5, spot_blend=.6).rotation_euler = (math.radians(86), 0, 0)
light("POINT", (0, -15.5, 5), 90, (1, .9, .8), jet)

# spray behind the wheels: a loose cloud of small grains that travels with the jet
import random
SV, SF = [], []
for _ in range(6500):
    u = random.random() ** 1.5; s = random.choice((1, -1)); p = Vector((s * 2.6 + random.gauss(0, .3 + 1.6 * u), -2 - 17 * u, abs(random.gauss(0, .25 + 1.3 * u * (1 - .4 * u))) + .05)); r = random.uniform(.008, .034); k = len(SV)
    SV += [p + Vector((r, 0, 0)), p + Vector((-r, r, 0)), p + Vector((-r, -r, 0)), p + Vector((0, 0, r * 1.6))]; SF += [(k, k + 1, k + 2), (k, k + 3, k + 1), (k + 1, k + 3, k + 2), (k + 2, k + 3, k)]
if a.shot != "lift": obj("spray", SV, SF, FLAKE, parent=jet)

if a.shot == "ghost":
    g = airliner(GLASS, GLASS, GLASS, windows=False); move(g, secs, lambda t: (0, y(t) + (0 if t < .5 else 15 * (t - .5) ** 1.7), .02))

STOP = {"stop80": 380., "stop120": 588., "stopoff": 760.}.get(a.shot)
if STOP:   # the green line: from the nose to where they would come to rest; it grows out of the jet in the first half second
    bar = obj("line", [(-1.3, 0, .05), (1.3, 0, .05), (1.3, 1, .05), (-1.3, 1, .05)], [(0, 1, 2, 3)], GREEN); gate = prim("cube", GREEN, (34, .8, .06), size=1, location=(0, STOP, .06))
    if a.shot == "stopoff":   # it slides past the end lights and goes dark
        node = GREEN.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f, v in ((0, 7), (int(2.6 * FPS), 7), (int(3.4 * FPS), 0)): node.default_value = v; node.keyframe_insert("default_value", frame=f)
        move(gate, secs, lambda t: (0, 600 + 130 * min(1, t / 3.0), .06)); far = lambda t: 600 + 130 * min(1, t / 3.0)
    elif a.shot == "stop120":   # the stopping point runs ahead of them, and still ends before the edge
        far = lambda t: 470 + 134 * min(1, t / 7.0); move(gate, secs, lambda t: (0, far(t), .06))
    else: far = lambda t: STOP
    for f in range(int(secs * FPS) + 2):
        t = f / FPS; y0 = y(t) + 16; bar.location = (0, y0, 0); bar.scale = (1, max(.01, (far(t) - y0) * ease(min(1, t / .55))), 1); bar.keyframe_insert("location", frame=f); bar.keyframe_insert("scale", frame=f)
        gate.scale = (34 * ease(min(1, max(0, (t - .4) / .3))) + .001, .8, .06); gate.keyframe_insert("scale", frame=f)

lo, hi = y(0) - 60, y(secs) + 190
snow(FLAKE, ((-45, 45), (lo, hi), (.2, 30)), int(15000 * (hi - lo) / 250), secs, avoid=())
world((.30, .38, .48), .62, .0050, ((0, 350, 28), (420, 1300, 60)))
su = light("SUN", (0, 0, 50), 1.1, (.80, .88, 1), angle=.5); su.rotation_euler = (.7, .25, 0)
CAM = {   # offsets from the jet: (camera), (target), lens
    "roll": (lambda t: (-9 + 2 * t, y(t) - 34 + 2.2 * t, 4.2 + 1.2 * t), lambda t: (0, y(t) + 12, 3.2), 30), "slow": (lambda t: (15, y(t) + 9 - .3 * t, 1.1), lambda t: (0, y(t) + 1.5, 2.6), 24), "ghost": (lambda t: (27 - 2 * t, y(t) - 22 + 5 * t, 6.5 + t), lambda t: (0, y(t) + 9 + 4 * t, 2.6), 28),
    "stop80": (lambda t: (-12, y(t) - 40, 12 + 2.5 * t), lambda t: (0, y(t) + 48, 0), 28), "stop120": (lambda t: (12, y(t) - 40, 13 + 1.5 * t), lambda t: (0, y(t) + 52, 0), 28),
    "stopoff": (lambda t: (0, y(t) - 34, 15), lambda t: (0, y(t) + 60, 0), 30), "lift": (lambda t: (-5, y(0) - 30 + 38 * t, 2.2), lambda t: (0, y(t) + 4, 4 + up(t) * .9), 40)}[a.shot]
camera(secs, CAM[0], CAM[1], CAM[2], 0, None, .10)
finish(a, secs, exposure=.1)
