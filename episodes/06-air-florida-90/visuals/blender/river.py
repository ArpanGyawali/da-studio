"""The river: one 3D model scene for episode 06. Six warm lights are the six people; a gold light on the bank is a person who got out.
A drawn model, never shown as real footage. Positions are a sketch: no source records an exact layout (tag "Model, not to scale").
Shots: up (o02), fall (o11: the rope drops at the lens, stops, swings), reveal (o03), top (o07), lastlight (o13, cuts to cabin.py pull), hero, gone (r02), rescue (r04, the whole rescue in 5 s).
In "rescue" the order is the one in our accounts (S10, S12). See kit.py for the command line. Units are metres.
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"up": 3.2, "fall": 4.4, "reveal": 4.6, "top": 5.0, "lastlight": 2.4, "hero": 4.0, "gone": 5.0, "rescue": 5.0}
a = args(SHOTS); secs = SHOTS[a.shot]; reset()

from riverset import *
Z = build(a.shot == "gone"); ICE = Z.ICE; EDGE = Z.EDGE; WATER = Z.WATER; HULL = Z.HULL; DARK = Z.DARK; BODY = Z.BODY; CONC = Z.CONC; WARM = Z.WARM; ROPE = Z.ROPE; RING = Z.RING; FLAKE = Z.FLAKE; LAMP = Z.LAMP; BLUR = Z.BLUR

# six people as six lights: the first is the man in the wreckage. They ride the water.
spots = SPOTS
bank = [(-36.5, 2 + 2.4 * k, 3.0) for k in range(5)]
ways = {}
if a.shot == "rescue":   # sources disagree on who went first (Hamilton or the flight attendant), so those two leave almost together; then Stiley; then the two women
    for k, (t0, t1) in {3: (.25, .95), 1: (.45, 1.15), 2: (1.5, 2.1), 4: (2.5, 3.1), 5: (3.2, 3.8)}.items(): ways[k] = (t0, t1)
def where(k):
    def f(t):
        p = Vector(spots[k]) + bob(k, t)
        return p.lerp(Vector(bank[k - 1]), ease(min(1, max(0, (t - ways[k][0]) / (ways[k][1] - ways[k][0]))))) if k in ways else p
    return f
for k in range(6):
    if a.shot == "lastlight" and k: continue
    if a.shot == "gone" or (k == 2 and a.shot in ("up", "fall")): continue   # in "up" and "fall" you are light 2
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
ringp = Vector((-.2, -.1, 1.3)); low = a.shot in ("up", "fall")
if not low: line("rope", [tuple(H + Vector((.2, .9, -.7))), (H.x + .4, H.y + .9, 9.5), (-1.4, .9, 5), tuple(ringp + Vector((0, 0, .45)))], .035, ROPE, rig)
if not low: prim("torus", RING, rot=(1.0, .3, 0), parent=rig, major_radius=.40, minor_radius=.10, location=ringp)
sway = lambda t: Vector((.22 * math.sin(1.3 * t), .18 * math.sin(1.7 * t + 1), .16 * math.sin(2.2 * t)))
over = Vector((-29, 5, 1))
def fly(t):
    if a.shot == "top": return over * ease(min(1, max(0, (t - .4) / 1.7))) * (1 - ease(min(1, max(0, (t - 2.7) / 1.9)))) + sway(t)
    if a.shot == "rescue": return over * max([0] + [math.sin(math.pi * min(1, max(0, (t - w0 + .1) / (w1 - w0 + .6)))) for w0, w1 in set(ways.values())]) + sway(t)
    if a.shot == "lastlight": return Vector((-60, 0, 20))
    return sway(t)
move(rig, secs, fly)
if low:   # a real pendulum: the ring swings over your head ("up"), or drops out of the white and stops short of the lens ("fall")
    def ring(t):
        if a.shot == "up": g = 1.5 * math.sin(2.0 * t - 1.0); return Vector((-1.6 + g, -2.2 + .5 * math.cos(1.6 * t), 1.75 + .10 * g * g))
        d = step(t, 0, .9); s = max(0, t - .9); g = math.exp(-.35 * s) * math.sin(2.3 * s); return Vector((-1.55 + 1.0 * g, -2.9 + .35 * math.sin(1.7 * s), 10 - 8.75 * d + .35 * math.exp(-3 * s) * math.sin(9 * s) * (s > 0)))
    rg = prim("torus", RING, rot=(1.0, .3, 0), major_radius=.40, minor_radius=.10); move(rg, secs, ring); move(rg, secs, lambda t: (-.72 + .22 * math.sin(2 * t), .28 * math.cos(1.7 * t), .2 * math.sin(.9 * t)), "rotation_euler")
    stretch(ROPE, .03, secs, lambda t: H + fly(t) + Vector((.2, .9, -.7)), lambda t: ring(t) + Vector((0, -.27, .31)))

snow(FLAKE, ((-45, 45), (-38, 60), (.5, 26)), 5200 if a.shot not in ("top", "rescue") else 9000, secs, avoid=((HERO[0], 8), ((-2, -6, 1), 3), ((-1.7, -.8, 1), 2.6)))
air()

if low:                       # your eyes, floating: the swell lifts you, drops you, rolls you
    eye = lambda t: Vector((-1.3 + .22 * math.sin(1.3 * t), -4.4 + .15 * math.sin(1.1 * t), .30 + .19 * math.sin(2.7 * t)))
    look = (lambda t: Vector((-1.7 + .3 * math.sin(2 * t - 1.0), -.9, 3.2 + 2.6 * step(t, 0, 2.2)))) if a.shot == "up" else (lambda t: Vector((-1.6, -1.6, 4.6 - 2.5 * step(t, .1, 1.2))))
    camera(secs, eye, look, 20, 0, None, .09, lambda t: .13 * math.sin(1.9 * t))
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
