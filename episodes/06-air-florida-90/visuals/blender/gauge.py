"""The engine gauge. One round dial, drawn plain. Shots: rise (o15, c03: the needle swings up and stops on 2.04),
truth (g03: the same needle, then a pale one falls out of it to 1.70, the real thrust setting; S1 pp.27, 47, 80). all (g04: pull back to four smaller dials beside it, all reading low; which dial is which is not shown). Numbers shown: 2.04 and 1.70 are added in Remotion.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"rise": 3.8, "truth": 10.4, "all": 6.0}
a = args(SHOTS); secs = SHOTS[a.shot]; reset()
PANEL = mat("panel", (.055, .068, .072), .55, .2, bump=.15, bump_scale=30); FACE = mat("face", (.006, .007, .009), .6); RIM = mat("rim", (.10, .11, .12), .25, .8); INK = mat("ink", (.92, .94, .90), .6, emit=.55)
NEED = mat("needle", (1, .50, .14), .5, emit=2.2); TRUE = mat("true", (.55, .82, 1), .4, emit=1.8, alpha=.8); BUG = mat("bug", (1, .62, .10), .5, emit=.8); GL = mat("glass", (1, 1, 1), .02, alpha=.05)
ang = lambda v: math.radians(215 - (v - 1.0) / 1.5 * 250)   # 1.0 to 2.5 over 250 degrees, clockwise

prim("cube", PANEL, (4, 4, .2), size=1, location=(0, 0, -.16)); prim("cylinder", FACE, radius=1, depth=.04, vertices=96, location=(0, 0, 0)); prim("torus", RIM, major_radius=1.05, minor_radius=.09, major_segments=96, location=(0, 0, .05))
for sx in (-1.32, 1.32):
    for sy in (-1.32, 1.32): prim("cylinder", RIM, radius=.09, depth=.06, location=(sx, sy, -.04)); prim("cube", FACE, (.13, .022, .02), (0, 0, sx + sy), size=1, location=(sx, sy, -.005))
for k in range(31):
    v = 1 + k * .05; t = ang(v); big = k % 4 == 0; r = .86 if big else .90; prim("cube", INK, (.15 if big else .07, .018 if big else .010, .006), (0, 0, t), size=1, location=(r * math.cos(t), r * math.sin(t), .025))
    if big:
        c = bpy.data.curves.new("n", "FONT"); c.body = f"{v:.1f}"; c.size = .17; c.align_x = "CENTER"; c.align_y = "CENTER"; c.materials.append(INK); o = link(bpy.data.objects.new("n", c)); o.location = (.66 * math.cos(t), .66 * math.sin(t), .026)
t = ang(2.04); obj("bug", [(1.0 * math.cos(t), 1.0 * math.sin(t), .04), (.90 * math.cos(t + .001), .90 * math.sin(t), .04), (1.0 * math.cos(t + .06), 1.0 * math.sin(t + .06), .04), (1.0 * math.cos(t - .06), 1.0 * math.sin(t - .06), .04)], [(1, 2, 0), (1, 0, 3)], BUG)

def needle(m, z):
    e = empty("needle"); e.location = (0, 0, z); obj("n", [(-.16, -.022, 0), (-.16, .022, 0), (.74, .009, 0), (.80, 0, 0), (.74, -.009, 0)], [(0, 4, 3, 2, 1)], m, parent=e).modifiers.new("s", "SOLIDIFY").thickness = .012; return e
nd = needle(NEED, .075); prim("cylinder", RIM, radius=.085, depth=.05, location=(0, 0, .09))
jit = lambda t: .0016 * math.sin(t * 47) + .0012 * math.sin(t * 71)
def rise(t):
    u = min(1, max(0, (t - .35) / 1.15)); s = 1 - math.exp(-9.5 * u) * math.cos(9 * u); return (0, 0, ang(1.05 + (2.04 - 1.05) * (s if u < 1 else 1)) + jit(t))
if a.shot == "all":
    prim("cube", PANEL, (14, 9, .2), size=1, location=(1, 0, -.161))
    for i in range(4):
        cx, cy = 1.95 + .95 * (i % 2), .48 - .95 * (i // 2); prim("cylinder", FACE, radius=.38, depth=.04, vertices=64, location=(cx, cy, 0)); prim("torus", RIM, major_radius=.40, minor_radius=.035, major_segments=64, location=(cx, cy, .03))
        for k in range(16): t = math.radians(215 - k / 15 * 250); prim("cube", INK, (.055, .010, .006), (0, 0, t), size=1, location=(cx + .33 * math.cos(t), cy + .33 * math.sin(t), .025))
        for k in range(12, 16): t = math.radians(215 - k / 15 * 250); prim("cube", BUG, (.03, .07, .006), (0, 0, t), size=1, location=(cx + .365 * math.cos(t), cy + .365 * math.sin(t), .026))   # where take-off power belongs
        n2 = needle(TRUE, .06); n2.location = (cx, cy, .06); n2.scale = (.36,) * 3; move(n2, secs, lambda t, i=i: (0, 0, math.radians(215 - 250 * (.60 + .03 * (i % 3))) + jit(t + i)), "rotation_euler")
if a.shot == "rise": move(nd, secs, rise, "rotation_euler")
else:
    move(nd, secs, lambda t: (0, 0, ang(2.04) + jit(t)), "rotation_euler"); gh = needle(TRUE, .060)
    move(gh, secs, lambda t: (0, 0, ang(2.04 - .34 * ease(min(1, max(0, (t - 1.4) / 1.8)))) + jit(t)), "rotation_euler")
prim("cylinder", GL, radius=1, depth=.01, location=(0, 0, .15))
light("AREA", (-2.2, 2.6, 2.6), 60, (.72, .84, 1), size=1.2); aim(S.objects["AREA"] if False else bpy.data.objects["AREA"], (0, 0, 0)); light("POINT", (1.4, -1.6, 1.0), 9, (1, .6, .3))
world((.05, .07, .10), .35)
if a.shot == "rise": camera(secs, lambda t: (-.55 + .25 * t, -2.7 + .32 * t, 2.35 - .22 * t), lambda t: (0, .08, 0), 48, 2.0)
elif a.shot == "all": camera(secs, lambda t: Vector((0, -1.6, 2.6)).lerp(Vector((1.05, -2.1, 5.6)), step(t, .2, 3.2)), lambda t: Vector((0, .05, 0)).lerp(Vector((1.1, 0, 0)), step(t, .2, 3.2)), 42, 0)
else: camera(secs, lambda t: (.25 - .05 * t, -1.9 + .06 * t, 2.35), lambda t: (0, .05, 0), 46, 2.8)
finish(a, secs, exposure=.6, blur=True)
