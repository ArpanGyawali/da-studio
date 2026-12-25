"""The river: one 3D model scene for episode 06. Six warm lights are the six people; a gold light on the bank is a person who got out.
A drawn model, never shown as real footage. Positions are a sketch: no source records an exact layout (tag "Model, not to scale").
Shots: up (o02), reveal (o03), top (o07), lastlight (o13, cuts to cabin.py pull), hero, gone (r02), rescue (r04, the whole rescue in 5 s).
In "rescue" the order is the one in our accounts (S10, S12). See kit.py for the command line. Units are metres.
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"up": 3.0, "reveal": 4.6, "top": 5.0, "lastlight": 2.4, "hero": 4.0, "gone": 5.0, "rescue": 5.0}
a = args(SHOTS); secs = SHOTS[a.shot]; reset()

ICE = mat("ice", (.80, .88, .95), .55, bump=.5, bump_scale=.9); EDGE = mat("snow", (.9, .93, .97), .9, bump=.7, bump_scale=.35)
WATER = mat("water", (.004, .012, .022), .08, bump=.14, bump_scale=.8, flow=.55); HULL = mat("hull", (.42, .46, .50), .38, .55, bump=.08, bump_scale=3)
DARK = mat("dark", (.02, .025, .03), .5); BODY = mat("heli", (.10, .13, .17), .3, .3); CONC = mat("concrete", (.30, .32, .34), .9, bump=.3)
WARM = mat("warm", (1, .42, .10), emit=11); ROPE = mat("rope", (.95, .80, .55), .8, emit=.6); RING = mat("ring", (1, .28, .05), .6, emit=1.2)
FLAKE = mat("flake", (.9, .95, 1), .9, emit=.35); LAMP = mat("lamp", (1, .75, .45), emit=18); BLUR = mat("rotor", (.03, .035, .04), .5, alpha=.16)

# water, then broken ice: a honeycomb with shared jittered corners, each plate shrunk, tipped and given thickness
obj("water", [(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)], [(0, 1, 2, 3)], WATER)
R = 2.7
jit = {}
def corner(x, y):
    k = (round(x * 20), round(y * 20))
    if k not in jit: jit[k] = (x + random.uniform(-.95, .95), y + random.uniform(-.95, .95))
    return jit[k]
V, F = [], []
for i in range(-36, 37):
    for j in range(-26, 48):
        cx, cy = i * 1.5 * R, (j + (i % 2) / 2) * math.sqrt(3) * R
        d = math.hypot(cx * 0.75, cy * 1.1) + 5.5 * noise.noise(Vector((cx * .09, cy * .09, 3)))
        if d < 8.5 or (d < 19 and random.random() < .45) or random.random() < .06: continue
        shrink = random.uniform(.80, .97) if d > 24 else random.uniform(.55, .85)
        tilt = Vector((random.gauss(0, .035), random.gauss(0, .035))); th = random.uniform(.18, .5); top = random.uniform(.05, .28); n0 = len(V)
        ring = [corner(cx + R * math.cos(math.pi / 3 * q), cy + R * math.sin(math.pi / 3 * q)) for q in range(6)]
        for z in (top, top - th):
            for x, y in ring:
                X, Y = cx + (x - cx) * shrink, cy + (y - cy) * shrink; V.append((X, Y, z + tilt.x * (X - cx) + tilt.y * (Y - cy)))
        F.append(tuple(range(n0, n0 + 6))); F += [(n0 + q, n0 + 6 + q, n0 + 6 + (q + 1) % 6, n0 + (q + 1) % 6) for q in range(6)]
ice = obj("ice", V, F, ICE); bv = ice.modifiers.new("b", "BEVEL"); bv.width = .07; bv.segments = 2

# the bank (left) and the far bridge
n = 70; bv_, bf = [], []
for i in range(n):
    for j in range(n):
        x = -34 - i * 1.1; y = -70 + j * 3.2; h = min(1, i / 9) * 4.2 + 1.5 * noise.noise(Vector((x * .06, y * .06, 0))) + (.25 if i else -1.5); bv_.append((x + 3 * noise.noise(Vector((y * .05, 1, 0))), y, h))
for i in range(n - 1):
    for j in range(n - 1): bf.append((i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j))
obj("bank", bv_, bf, EDGE, True)
for k in range(9):
    prim("cube", CONC, size=1, location=(-70 + k * 22, 78, 4)).scale = (3, 9, 10)
    prim("uv_sphere", LAMP, radius=.32, location=(-60 + k * 22, 73, 16.5)); prim("cylinder", CONC, radius=.12, depth=6, location=(-60 + k * 22, 73, 13.4))
prim("cube", CONC, size=1, location=(18, 78, 9.6)).scale = (230, 13, 1.6)
prim("cube", EDGE, size=1, location=(18, 71.8, 10.9)).scale = (230, .5, 1.0)

# the wreck: a torn tube and one fin, low in the water, no markings
seg, ln = 40, 16; wv, wf = [], []
for i in range(ln + 1):
    r = 1.85 * (1 - .55 * (i / ln) ** 1.6)
    for q in range(seg):
        t = 2 * math.pi * q / seg; x = i * .62
        if i == 0: x += 2.6 * noise.noise(Vector((math.cos(t) * 2, math.sin(t) * 2, 7))) + random.uniform(-.55, .55)
        wv.append((x, r * math.cos(t), r * math.sin(t) + .35 * (i / ln) * 1.85))
for i in range(ln):
    for q in range(seg): wf.append((i * seg + q, i * seg + (q + 1) % seg, (i + 1) * seg + (q + 1) % seg, (i + 1) * seg + q))
tube = obj("tube", wv, wf, HULL, True); tube.modifiers.new("s", "SOLIDIFY").thickness = .09
fin = obj("fin", [(5.2, 0, 1.6), (9.9, 0, 1.4), (12.3, 0, 7.0), (10.1, 0, 7.0)], [(0, 1, 2, 3)], HULL); fin.modifiers.new("s", "SOLIDIFY").thickness = .28
for sgn in (1, -1):
    st = obj("stab", [(7.2, .3 * sgn, 1.7), (9.7, .3 * sgn, 1.6), (11.4, 5.0 * sgn, 2.2), (10.0, 5.0 * sgn, 2.2)], [(0, 1, 2, 3)], HULL); st.modifiers.new("s", "SOLIDIFY").thickness = .18; st.parent = tube
fin.parent = tube
tube.location = (1.0, 1.5, -.35); tube.rotation_euler = (.42, -.13, .35)

if a.shot == "gone": tube.rotation_euler = (1.25, -.05, .12); tube.location = (2.6, 3.2, -1.25)   # the wreckage has moved

# six people as six lights: the first is the man in the wreckage. They ride the water.
spots = [(.3, .4, .75), (-3.4, -1.0, .28), (-1.6, -3.6, .28), (2.2, -3.0, .28), (5.6, -2.7, .28), (-5.6, 2.2, .28)]
bank = [(-36.5, 2 + 2.4 * k, 3.0) for k in range(5)]
bob = lambda k, t: Vector((.10 * math.sin(.9 * t + k), .08 * math.sin(.7 * t + 2 * k), .055 * math.sin(2.1 * t + 1.7 * k)))
ways = {}
if a.shot == "rescue":   # flight attendant; Stiley; another passenger; then the two women who fell back
    for k, (t0, t1) in {1: (.3, 1.0), 2: (1.2, 1.9), 3: (1.35, 2.05), 4: (2.4, 3.0), 5: (3.2, 3.8)}.items(): ways[k] = (t0, t1)
def where(k):
    def f(t):
        p = Vector(spots[k]) + bob(k, t)
        return p.lerp(Vector(bank[k - 1]), ease(min(1, max(0, (t - ways[k][0]) / (ways[k][1] - ways[k][0]))))) if k in ways else p
    return f
for k in range(6):
    if a.shot == "lastlight" and k: continue
    if a.shot == "gone": continue
    e = person(spots[k], WARM, r=.12); move(e, secs, where(k))
    if a.shot == "reveal" and k != 2:   # you are light 2; the others come up as the camera rises
        t0 = {1: .5, 0: .9, 3: 1.2, 4: 1.5, 5: 1.8}[k]; lamp = next(c for c in e.children if c.type == "LIGHT")
        for f, s in ((0, .001), (int(t0 * FPS), .001), (int((t0 + .5) * FPS), 1)): e.scale = (s,) * 3; e.keyframe_insert("scale", frame=f); lamp.data.energy = 60 * s; lamp.data.keyframe_insert("energy", frame=f)
    if a.shot == "rescue" and not k:    # it ends on black water
        lamp = next(c for c in e.children if c.type == "LIGHT")
        for f, s in ((int(4.2 * FPS), 1), (int(4.8 * FPS), .001)): e.scale = (s,) * 3; e.keyframe_insert("scale", frame=f); lamp.data.energy = 60 * s; lamp.data.keyframe_insert("energy", frame=f)

# helicopter, searchlight, rope and ring hang on one rig, so they move together
H = Vector((-3.6, -1.0, 12.6)); rig = empty("rig"); h = helicopter(BODY, DARK, BLUR, rig, secs); h.location = H; h.rotation_euler = (.06, .10, .5)
so = light("SPOT", H + Vector((.6, 0, -1.1)), 15000, (.86, .93, 1), rig, spot_size=.62, spot_blend=.5); aim(so, (.4, .6, 0))
ringp = Vector((-.2, -.1, 1.3)); line("rope", [tuple(H + Vector((.2, .9, -.7))), (H.x + .4, H.y + .9, 9.5), (-1.4, .9, 5), tuple(ringp + Vector((0, 0, .45)))], .035, ROPE, rig)
prim("torus", RING, rot=(1.0, .3, 0), parent=rig, major_radius=.40, minor_radius=.10, location=ringp)
sway = lambda t: Vector((.22 * math.sin(1.3 * t), .18 * math.sin(1.7 * t + 1), .16 * math.sin(2.2 * t)))
over = Vector((-29, 5, 1))
def fly(t):
    if a.shot == "top": return over * ease(min(1, max(0, (t - .4) / 1.7))) * (1 - ease(min(1, max(0, (t - 2.7) / 1.9)))) + sway(t)
    if a.shot == "rescue": return over * max([0] + [math.sin(math.pi * min(1, max(0, (t - w0 + .1) / (w1 - w0 + .6)))) for w0, w1 in set(ways.values())]) + sway(t)
    if a.shot == "lastlight": return Vector((-60, 0, 20))
    return sway(t)
move(rig, secs, fly)

HERO = (Vector((8.5, -24, 3.0)), Vector((.2, 2, 6.0)))
snow(FLAKE, ((-45, 45), (-38, 60), (.5, 26)), 5200 if a.shot not in ("top", "rescue") else 9000, secs, avoid=((HERO[0], 8), ((-2, -6, 1), 3), ((-1.7, -.8, 1), 2.6)))
world((.075, .13, .22), .75, .0075, ((0, 20, 24), (260, 240, 60)))
su = light("SUN", (0, 0, 50), .9, (.62, .76, 1), angle=.2); su.rotation_euler = (1.05, .15, -.7)

if a.shot == "up":            # your eyes, floating: up the rope to the helicopter
    camera(secs, lambda t: Vector((-1.3, -3.9, .34)) + bob(2, t) * 1.8, lambda t: Vector((-1.9, -.6, 5.2 + 1.6 * ease(min(1, t / 2.4)))) + fly(t) * .8, 20, 0, None, .05, lambda t: .05 * math.sin(1.4 * t))
elif a.shot == "reveal":      # off your own light, up and back to the hero frame
    L = [(0, (-2.2, -5.0, .55)), (1.6, (-.5, -9.5, 1.6)), (4.4, HERO[0])]; T = [(0, spots[2]), (1.6, (-.2, -.8, 1.4)), (4.4, HERO[1])]
    camera(secs, lambda t: path(L, t), lambda t: path(T, t), 28, 2.8, lambda t: path([(0, spots[2]), (4.4, spots[0])], t), .05)
elif a.shot in ("top", "rescue"):
    camera(secs, lambda t: (-15, -6 + .4 * t, 60 - 1.2 * t), lambda t: (-15, 2, 0), 30, 0)
elif a.shot == "lastlight":   # ends with the light dead centre: cabin.py "pull" starts on the same frame
    p = lambda t: where(0)(t)
    camera(secs, lambda t: p(t) + path([(0, (-6.6, -4.6, 1.3)), (2.3, (-1.68, -.60, .10))], t), p, 28, 1.4)
else:
    camera(secs, lambda t: HERO[0] + Vector((-.35 * t, .5 * t, 0)), lambda t: HERO[1], 28, 2.8, lambda t: spots[0], .05)
finish(a, secs)
