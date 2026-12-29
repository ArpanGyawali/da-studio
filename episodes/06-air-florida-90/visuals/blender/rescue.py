"""The rescue, told with lights. Each light is a person: 0 the man in the wreckage, 1 flight attendant, 2 Stiley, 3 another passenger, 4 Tirado, 5 Felch.
Orange = in the water. Gold = on the bank. A drawn model, never shown as real footage; positions are a sketch (tag "Model, not to scale").
Sources disagree on who was taken out first, so no shot shows light 3 leaving. Shot -> script line is in SHOTS below. Freeze, replay and overlay (n08, n20) are made in the edit from pass1.
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"silence": 5.0, "rise": 5.0, "appear": 10.0, "stiley": 7.4, "crew": 11.4, "vest": 11.0, "gave": 7.0, "olian": 8.8, "inside": 8.4, "talk": 5.4, "flicker": 7.6, "arrive": 4.8,   # s01 s02 s03 s04 s06 s07 s10 s12 s13 s14 s15
         "boots": 7.6, "low": 5.8, "ropein": 7.0, "pass1": 9.8, "away1": 6.2, "bank1": 5.0, "pass2": 8.8, "three": 11.4, "snap": 4.2, "wide3": 4.2, "bank3": 8.0, "skids": 11.4, "bank5": 3.0,   # w05 w06 w08 w10 w11 w12 w13 w15 w17 w19 w18 w23 w26
         "search": 8.6, "pullup": 5.8, "descent": 8.4, "pass3": 10.2, "rekindle": 11.4, "ringrest": 14.0, "among": 10.2,   # r01 r05 f03 n10 n16 n21 (among: spare)
         "yourope": 5.0, "names": 6.4, "cold": 3.4, "askring": 5.0, "lowone": 5.8}   # the close: e01 e02 e03 e04
a = args(SHOTS); secs = SHOTS[a.shot]; s = a.shot; reset()
from riverset import *
Z = build(gone=s in ("search", "pullup", "rekindle"), wreck=s != "descent"); WARM = Z.WARM; RING = Z.RING; ROPE = Z.ROPE
GOLD = mat("gold", (1, .74, .22), emit=10); PALE = mat("pale", (.85, .92, 1), emit=7); VEST = mat("vest", (1, .74, .02), .55, emit=.35)
P = [Vector(p) for p in SPOTS]; K = lambda v: (lambda t: v)

def ground(x, y): ok, p, *_ = Z.bank.ray_cast(Vector((x, y, 50)), Vector((0, 0, -1))); return Vector((x, y, (p.z if ok else 0) + .30))
BANK = [ground(-41.0 - .6 * (k % 2), -1 + 3.3 * k) for k in range(5)]
low = [P[0] + Vector((-1.7, -.62, .1)), P[0]]

# what each light does: position, brightness, and how gold it is, as functions of seconds
pos = {k: (lambda t, k=k: P[k] + bob(k, t)) for k in range(6)}; amp = {k: K(1.) for k in range(6)}; gold = {}
off = lambda *ks: [amp.update({k: K(0)}) for k in ks]
def go(k, keys): pos[k] = lambda t: path(keys, t) + bob(k, t) * .5
def ashore(*ks):
    for i, k in enumerate(ks): pos[k] = K(BANK[i]); gold[k] = K(1)
breathe = lambda t, k=0: 1 + .13 * math.sin(1.9 * t + k)

heli = None      # heli(t): position of the helicopter; None = not in the shot
yaw = .5; ring = None; ringrot = lambda t: (1.0 + .2 * math.sin(1.3 * t), .3 + .15 * math.cos(1.1 * t), .4 * math.sin(.7 * t)); lines = []; vest = None; spot = None; gust = None; box = ((-45, 45), (-38, 60), (.5, 26)); flakes = 5200; lens = 28; fstop = 2.8; focus = None; shake = .04; roll = None
hover = lambda t: Vector((-3.6 + .22 * math.sin(1.3 * t), -1 + .18 * math.sin(1.7 * t + 1), 12.6 + .16 * math.sin(2.2 * t)))

if s == "silence":     # nobody yet: only the tail, the snow and the water
    off(*range(6)); cam = lambda t: HERO[0] + Vector((-.3 * t, .45 * t, -.12 * t)); tgt = lambda t: HERO[1] + Vector((0, 0, -2.4)); focus = lambda t: P[0]
elif s == "rise":
    off(0, 1, 3, 4, 5); pos[2] = lambda t: P[2] + bob(2, t) * 1.4 + Vector((0, 0, -1.3 * (1 - step(t, .7, 2.6)))); amp[2] = lambda t: 1.1 * breathe(t)
    cam = lambda t: (-3.3 + .1 * t, -8.6 + .28 * t, .36); tgt = lambda t: (-1.5, -3.2, .55); lens = 32
elif s == "appear":
    for k, t0 in zip((2, 1, 3, 4, 5, 0), (.5, 1.6, 2.6, 3.7, 4.8, 6.3)): amp[k] = lambda t, t0=t0, k=k: step(t, t0, t0 + .8) * breathe(t, k); pos[k] = lambda t, t0=t0, k=k: P[k] + bob(k, t) + Vector((0, 0, -.7 * (1 - step(t, t0 - .2, t0 + .8))))
    cam = lambda t: path([(0, (-7.5, -9.0, .8)), (9.8, (5.5, -17.0, 3.4))], t); tgt = lambda t: path([(0, (-1.6, -2.5, .4)), (9.8, (.4, .5, 1.8))], t)
elif s == "stiley":
    scrap = obj("scrap", [(-1.2, 0, 0), (1.1, -.3, .1), (1.4, .8, .35), (-.2, 1.2, .5), (-1.0, .7, .2)], [(0, 1, 2, 3, 4)], Z.HULL); scrap.modifiers.new("s", "SOLIDIFY").thickness = .06; move(scrap, secs, lambda t: P[2] + Vector((1.25, .35, -.32)) + bob(2, t))
    amp[2] = lambda t: 1.15 * breathe(t); cam = lambda t: path([(0, (-5.6, -8.2, .75)), (7.4, (-3.9, -6.6, .5))], t); tgt = lambda t: P[2] + Vector((.35, .1, .12)); lens = 35; focus = lambda t: P[2]; fstop = 1.8
elif s == "crew":
    amp[1] = lambda t: 1.15 * breathe(t); vest = lambda t: (path([(0, (-9.5, -1.4, .05)), (4.5, (-8.0, -1.5, .05)), (8.6, (-3.95, -1.35, .07))], t), .35)
    cam = lambda t: path([(0, (-7.6, -6.4, .8)), (11.2, (-5.6, -4.6, .55))], t); tgt = lambda t: P[1] + Vector((-.35, 0, .1)); lens = 35; focus = lambda t: P[1]; fstop = 2.0
elif s in ("vest", "gave"):
    side = P[5] + Vector((.55, -.5, -.2))
    if s == "vest":
        amp[1] = lambda t: 1.1 - .45 * step(t, 2.0, 6.0); amp[5] = lambda t: .55 + .65 * step(t, 5.5, 8.5); vest = lambda t: (path([(0, P[1] + Vector((-.5, .35, -.2))), (1.6, P[1] + Vector((-.5, .35, -.2))), (6.0, side)], t), .35 + .65 * step(t, 6.8, 8.4))
        cam = lambda t: path([(0, (-7.9, -3.7, 1.05)), (10.8, (-8.6, -1.9, .95))], t); tgt = lambda t: path([(1.0, P[1] + Vector((-.5, .6, 0))), (6.5, P[5] + Vector((.6, -.9, 0)))], t); focus = lambda t: path([(1.6, P[1]), (6.0, P[5])], t); fstop = 2.8
    else:
        amp[1] = lambda t: .62 * breathe(t); amp[5] = K(1.2); vest = lambda t: (side + bob(5, t) * .5, 1.); cam = lambda t: (-2.2 - .05 * t, -4.6 + .20 * t, .62); tgt = lambda t: P[1] + Vector((-.25, .4, .08)); focus = lambda t: P[1]; fstop = 1.4; lens = 35; off(2, 3, 4)
elif s == "olian":
    far = Vector((-8.8, 2.8, .4)); man = lambda t: path([(0, (-30, 5, .5)), (4.6, far)], t) + Vector((0, .5 * math.sin(2.2 * t) * (1 - step(t, 4, 5)), 0)); extra = [(man, PALE, K(1.15))]
    lines = [(lambda t: Vector((-40, 7, 2.2)), man, Z.LAMP, .035)]; amp[2] = lambda t: 1 + 2.4 * step(t, 5.4, 6.0) * (1 - .55 * step(t, 6.2, 7.6))
    cam = lambda t: path([(0, (-21, -2, 40)), (6.5, (-6.5, -2, 23))], t); tgt = lambda t: path([(0, (-20, 3, 0)), (6.5, (-5.8, 1.2, 0))], t); fstop = 0; lens = 30; flakes = 8000
elif s == "inside":
    go(1, [(0, (-7.5, -5.5, .28))]); off(5); th = lambda t: math.radians(-92 - 58 * step(t, 0, 6.6)); rr = lambda t: 8.2 - 4.6 * step(t, 0, 7.4)
    cam = lambda t: P[0] + Vector((rr(t) * math.cos(th(t)), rr(t) * math.sin(th(t)), .55 - .25 * step(t, 0, 7))); tgt = lambda t: P[0] + Vector((.7 * (1 - step(t, 2, 6)), .4 * (1 - step(t, 2, 6)), .1)); focus = lambda t: P[0]; fstop = 2.0
    go(2, [(0, (-7.0, 6.5, .28))]); go(3, [(0, (7, -9, .28))])
elif s == "talk":
    near = Vector((-2.1, -1.5, .28)); pos[2] = lambda t: near + bob(2, t); off(1, 3, 4, 5); amp[0] = lambda t: .8 + .35 * max(0, math.sin(2.1 * t)); amp[2] = lambda t: .8 + .35 * max(0, -math.sin(2.1 * t))
    cam = lambda t: (-5.2 + .12 * t, -4.6 + .1 * t, .85); tgt = lambda t: (-.95, -.4, .62); lens = 32; focus = K((-.9, -.5, .5)); fstop = 4
elif s == "flicker":
    off(1, 2, 3, 4, 5); amp[0] = lambda t: .82 + .30 * noise.noise(Vector((t * 3.1, 0, 0))) - .5 * max(0, noise.noise(Vector((t * 6.5, 4, 0))) - .15); cam = lambda t: P[0] + path([(0, (-3.6, -1.7, .30)), (7.4, (-1.75, -.72, .10))], t); tgt = lambda t: P[0]; fstop = 1.4
elif s == "arrive":
    heli = lambda t: Vector((34, 14, 22)).lerp(hover(t), step(t, 1.7, 4.8)); gust = lambda t: Vector((-7 * max(0, t - 1.1) ** 1.8, 0, 0)); box = ((-45, 95), (-38, 60), (.5, 26)); spot = (lambda t: step(t, 2.3, 3.0), lambda t: Vector((9, 3, 0)).lerp(Vector((0, .3, 0)), step(t, 2.4, 4.4)))
    st = [n for n in Z.WATER.node_tree.nodes if n.type == "BUMP"][0].inputs["Strength"]
    for f, v in ((0, .14), (int(1.1 * FPS), .14), (int(3 * FPS), .55)): st.default_value = v; st.keyframe_insert("default_value", frame=f)
    cam = lambda t: HERO[0]; tgt = lambda t: HERO[1]
elif s in ("ropein", "pass1", "pass2", "pass3", "away1", "ringrest"):
    top = Vector((.1, .1, .22)); heli = hover; here = lambda k, t: pos[k](t) + Vector((-.12, -.12, .12))
    if s == "ropein":
        ring = lambda t: path([(0, (-3.2, -1.2, 9.0)), (2.4, (-3.0, -1.4, 3.2)), (5.0, P[0] + Vector((-.45, -.3, .15)))], t) + Vector((.25 * math.sin(2 * t) * (1 - step(t, 4, 5)), 0, 0)); amp[0] = lambda t: 1 + .35 * step(t, 4.8, 5.4)
        cam = lambda t: path([(0, HERO[0]), (6.4, (-1.2, -9.5, 1.7))], t); tgt = lambda t: path([(0, HERO[1]), (4.6, (-.3, 0, 1.5))], t); focus = lambda t: P[0]
    elif s == "pass1":
        go(2, [(0, (4.5, -8, .28))]); vest = lambda t: (P[5] + Vector((.55, -.5, -.2)) + bob(5, t) * .5, 1.); off(3, 4); q = lambda t: step(t, 3.4, 6.6)
        ring = lambda t: here(0, t).lerp(here(1, t), q(t)) + Vector((0, 0, .35 * math.sin(math.pi * q(t)))); amp[0] = lambda t: 1.25 - .55 * q(t); amp[1] = lambda t: .62 + .68 * q(t)
        cam = lambda t: path([(0, (-2.6, -7.0, 1.05)), (9.6, (-3.4, -5.9, .85))], t); tgt = lambda t: path([(0, (-1.2, -.2, .75)), (9.6, (-1.9, -.4, .62))], t); focus = lambda t: ring(t); fstop = 2.8
    elif s == "pass2":
        off(1, 4, 5); pos[2] = lambda t: Vector((-2.4, -3.0, .28)) + bob(2, t); q = lambda t: step(t, 2.8, 5.8); ring = lambda t: here(0, t).lerp(here(2, t), q(t)) + Vector((0, 0, .3 * math.sin(math.pi * q(t)))); amp[0] = lambda t: .85 - .42 * q(t); amp[2] = lambda t: .62 + .68 * q(t)
        cam = lambda t: path([(0, (-1.0, 3.7, 1.35)), (8.6, (-.5, 3.0, 1.15))], t); tgt = lambda t: (-.9, -1.2, .55); focus = lambda t: path([(2.8, P[0]), (5.8, (-2.4, -3, .3))], t); fstop = 2.0; lens = 26
    elif s == "pass3":   # Stiley's version: he and the man push a line towards somebody else
        off(3, 4, 5); pos[2] = lambda t: Vector((-.9, -.75, .32)) + bob(2, t); pos[1] = lambda t: Vector((-4.7, -1.3, .28)) + bob(1, t); q = lambda t: step(t, 3.2, 7.4); mid = lambda t: (pos[0](t) + pos[2](t)) / 2 + Vector((-.25, 0, .05)); ring = lambda t: mid(t).lerp(here(1, t), q(t))
        amp[0] = lambda t: 1.05 - .15 * q(t); amp[2] = lambda t: 1.05 - .15 * q(t); amp[1] = lambda t: .55 + .75 * q(t); cam = lambda t: path([(0, (-2.6, -7.2, 1.25)), (10, (-3.0, -6.2, 1.0))], t); tgt = lambda t: (-2.0, -.6, .6); fstop = 4; focus = K((-2, -.7, .5))
    elif s == "away1":
        off(2, 3, 4, 5); pos[1] = lambda t: path([(.5, P[1]), (5.8, (-9.4, 2.4, 2.0))], t) + bob(1, t) * .5; ring = lambda t: here(1, t); heli = lambda t: hover(t) + path([(.2, (0, 0, 0)), (5.8, (-10, 0, 0))], t); amp[1] = K(1.3); amp[0] = lambda t: .7 * breathe(t)
        cam = lambda t: (-11.5, -7.6, 1.1); tgt = lambda t: path([(0, (-2.6, -.4, .6)), (5.8, (-4.0, .2, .9))], t); focus = lambda t: pos[1](t); fstop = 1.0; lens = 38
    else:                # ringrest: the ring rests against his light, then moves off and leaves the frame
        off(1, 2, 3, 4, 5); ring = lambda t: here(0, t) + Vector((-.10, -.22, -.02)) + path([(7.2, (0, 0, 0)), (11.6, (-3.6, 5.2, 1.4))], t); heli = lambda t: hover(t) + path([(7.0, (0, 0, 0)), (11.6, (-3.5, 5, 1))], t); amp[0] = lambda t: (1.1 - .35 * step(t, 7.2, 10.5)) * breathe(t)
        cam = lambda t: P[0] + path([(0, (-3.9, -2.9, .45)), (13.6, (-2.9, -2.1, .30))], t); tgt = lambda t: P[0] + Vector((0, 0, .02)); fstop = 2.0; lens = 32
elif s in ("bank1", "three", "snap", "wide3"):
    fstop = 0; flakes = 8000; lens = 30; hang = lambda t, d: heli(t) + Vector((*d, 0))
    if s == "bank1":
        c = lambda t: path([(.2, (0, 0, 0)), (2.6, (-36.5, 3, 1.5)), (3.0, (-36.5, 3, 1.5)), (5.0, (-12, 1, 0))], t); heli = lambda t: hover(t) + c(t); arr = 2.7
        pos[1] = lambda t: path([(.2, P[1]), (2.6, BANK[0])], t); gold[1] = lambda t: step(t, 2.3, 2.9); ring = lambda t: Vector(pos[1](t)).lerp(hang(t, (0, 0)) + Vector((0, 0, -9)), step(t, arr, arr + .5)); off(3); vest = lambda t: (P[5] + Vector((.55, -.5, -.2)), 1.)
        cam = lambda t: (-19, -4, 56); tgt = lambda t: (-19, 2.2, 0)
    elif s == "three":
        ashore(1, 3); dx = lambda t: path([(2.0, (0, 0, 0)), (10.8, (-19, 1.5, 0))], t); heli = lambda t: hover(t) + dx(t) + Vector((-7, 1, 0)) * step(t, 1.6, 4)
        for k, o0 in ((2, (-1.9, -3.2, .28)), (4, (-1.2, -3.9, .28)), (5, (-5.0, 1.7, .28))): pos[k] = lambda t, k=k, o0=o0: Vector(o0) + dx(t) + bob(k, t)
        lines = [(lambda t: heli(t) + Vector((0, 0, -1)), lambda t: pos[2](t), ROPE, .07), (lambda t: heli(t) + Vector((0, 0, -1)), lambda t: pos[5](t), ROPE, .07)]
        cam = lambda t: path([(0, (-7, -4, 34)), (11, (-21, -3, 40))], t); tgt = lambda t: path([(0, (-7, 0, 0)), (11, (-21, 2, 0))], t)
    elif s == "snap":
        ashore(1, 3); dx = lambda t: path([(0, (-19, 1.5, 0)), (.6, (-20, 1.5, 0)), (3.6, (-37, 3, 1.2))], t); heli = lambda t: hover(t) + dx(t) + Vector((-7, 1, 0)); pos[2] = lambda t: Vector((-1.9, -3.2, .28)) + dx(t)
        fell4, fell5 = Vector((-21.2, -2.6, .28)), Vector((-25.6, 3.4, .28)); pos[4] = lambda t: Vector((-1.2, -3.9, .28)) + dx(t) if t < .5 else fell4 + bob(4, t); pos[5] = lambda t: Vector((-5.0, 1.7, .28)) + dx(t) if t < .9 else fell5 + bob(5, t)
        pos[4] = lambda t: path([(0, Vector((-1.2, -3.9, .28)) + dx(0)), (.7, fell4)], t); pos[5] = lambda t: path([(0, Vector((-5.0, 1.7, .28)) + dx(0)), (1.2, fell5)], t); amp[4] = lambda t: 1.3 - .6 * step(t, .5, 1.4); amp[5] = lambda t: 1.3 - .6 * step(t, 1.0, 1.9)
        lines = [(lambda t: heli(t) + Vector((0, 0, -1)), lambda t: pos[2](t), ROPE, .07), (lambda t: heli(t) + Vector((0, 0, -1)), lambda t: pos[5](t).lerp(heli(t) + Vector((2.5, -.5, -9)), step(t, .95, 1.25)), ROPE, .07)]
        cam = lambda t: (-25 + .3 * t, -4, 31); tgt = lambda t: (-25 + .3 * t, .8, 0)
    else:
        ashore(1, 3, 2); pos[4] = K(Vector((-21.2, -2.6, .28))); pos[5] = K(Vector((-25.6, 3.4, .28))); cam = lambda t: (-18, -5, 70 + .5 * t); tgt = lambda t: (-18, 2, 0); amp = {k: K(1.2) for k in range(6)}
elif s in ("bank3", "bank5"):
    ashore(*((1, 3, 2) if s == "bank3" else (1, 3, 2, 4, 5))); gb = BANK[1]; box = ((-60, 40), (-38, 60), (1, 26))
    if s == "bank3": pos[4] = K(Vector((-21.2, -2.6, .28))); pos[5] = K(Vector((-25.6, 3.4, .28)))
    cam = lambda t: (gb.x - 8.5 + .1 * t, gb.y - 5.5 + .12 * t, max(ground(gb.x - 8.5, gb.y - 5.5).z, gb.z) + 2.0); tgt = lambda t: (gb.x + 6, gb.y + (1.4 if s == "bank3" else 3.2), gb.z - .35); lens = 28 if s == "bank3" else 19; fstop = 4; focus = lambda t: gb; amp[0] = K(1.8)
elif s == "skids":
    ashore(1, 3, 2, 4); yaw = 0; drop = lambda t: 8.5 - 7.35 * step(t, .4, 5.0) + .5 * step(t, 9.3, 11.2); heli = lambda t: Vector((-6.2 + .12 * math.sin(1.4 * t), 3.7, drop(t) + .06 * math.sin(2.6 * t)))
    pos[5] = lambda t: Vector((-5.6, 2.1, .28)) + bob(5, t) * .6 + Vector((0, .25, .85)) * step(t, 7.2, 9.0) + Vector((0, 0, .5)) * step(t, 9.3, 11.2); vest = lambda t: (pos[5](t) + Vector((.05, .25, -.22)), .8); amp[5] = lambda t: .7 + .5 * step(t, 7.0, 9.0)
    cam = lambda t: path([(0, (-9.6, -7.6, .55)), (11, (-8.0, -4.8, .42))], t); tgt = lambda t: path([(0, (-6, 3.5, 2.6)), (5, (-5.9, 3.2, 1.0))], t); fstop = 4; spot = (K(.5), lambda t: Vector((-5.6, 1.6, 0)))
elif s in ("search", "pullup"):
    for k in range(6): amp[k] = K(0)
    if s == "search":
        cam = lambda t: path([(0, (-24, -24, 6.5)), (8.4, (10, -15, 5.2))], t); aimp = lambda t: Vector((-9 + 2.6 * t + 6 * math.sin(1.15 * t), -1 + 5 * math.cos(.8 * t), 0)); tgt = lambda t: Vector((-10 + 2.5 * t, 1.5, .5)); fstop = 0; lens = 24; box = ((-55, 45), (-38, 60), (.5, 26))
        beam = light("SPOT", (0, 0, 0), 30000, (.86, .93, 1), spot_size=.22, spot_blend=.4); beam.rotation_mode = "QUATERNION"; move(beam, secs, lambda t: Vector(cam(t)) + Vector((5, 1, 5))); move(beam, secs, lambda t: (aimp(t) - Vector(cam(t)) - Vector((5, 1, 5))).to_track_quat("-Z", "Y"), "rotation_quaternion")
    else:
        heli = lambda t: hover(t); ring = lambda t: path([(1.2, (-2.4, -1.0, .35)), (5.4, (-3.2, -.6, 9.5))], t) + Vector((.3 * math.sin(1.8 * t), 0, 0)); cam = lambda t: (-3.6, -8.6, .9); tgt = lambda t: path([(0, (-2.3, -.6, 1.2)), (2.0, (-2.3, -.6, 1.5)), (5.4, (-2.6, -.4, 4.6))], t); focus = lambda t: ring(t)
elif s == "descent":
    for k in range(6): amp[k] = K(0)
    cam = lambda t: path([(0, (-6, -150, 50))], t) + Vector((.9 * t, 23.5 * t, -36 * step(t, .4, 8.6))); tgt = lambda t: Vector(cam(t)) + Vector((2, 60, -34 + 27 * step(t, 2.2, 6.6))); fstop = 0; lens = 22; shake = .35; roll = lambda t: -.16 * step(t, 1, 5) + .05 * math.sin(2.3 * t); box = ((-40, 40), (-160, 80), (.5, 50)); flakes = 15000
elif s in ("low", "lowone"):   # lowone (Shorts): the helicopter comes back and one light is left
    if s == "lowone": off(1, 2, 3, 4, 5); amp[0] = lambda t: 2.2 * breathe(t); pos[0] = lambda t: Vector((-2.7, -2.3, .34)) + bob(0, t)   # in front of the opening, so it is seen from the air
    cam = lambda t: path([(0, (-13, -92, 7.5)), (5.6, (-3.5, -25, 4.0))], t); tgt = lambda t: path([(0, (-4, -40, 2.0)), (5.6, (0, 1, 1.6))], t); fstop = 0; lens = 24; shake = .12; roll = lambda t: .07 * math.sin(1.1 * t); box = ((-45, 45), (-105, 40), (.5, 22)); flakes = 9000
elif s == "boots":
    for k in range(6): amp[k] = K(0)
    cam = lambda t: Vector((-44 + 1.1 * t, -46 + 8.0 * t, 11.5 - .25 * t)); tgt = lambda t: Vector(cam(t)) + Vector((.6, 4.4, -7.2)); fstop = 5.6; focus = lambda t: Vector(cam(t)) + Vector((0, 4, -7)); lens = 22; shake = .06; box = ((-60, -20), (-60, 30), (1, 20)); flakes = 5000
elif s == "rekindle":
    off(1, 2, 3, 4, 5); w = Vector((-1.2, -1.4, .26)); pos[0] = lambda t: w + bob(0, t) + Vector((0, 0, -.6 * (1 - step(t, 1.2, 2.8)))); amp[0] = lambda t: 1.15 * step(t, 1.4, 3.2) * breathe(t); cam = lambda t: w + path([(0, (-4.4, -6.4, 1.0)), (11, (-2.0, -3.2, .30))], t); tgt = lambda t: w + Vector((.9 * step(t, 2, 7), 0, .12)); fstop = 1.8; lens = 32; focus = lambda t: w
elif s == "among":       # you are light 2: your own glow lies on the water in front of you
    off(2); eye = lambda t: Vector((-1.6, -4.6, .42)) + bob(2, t) * 1.6; me = light("POINT", (0, 0, 0), 16, (1, .5, .2), shadow_soft_size=.3); move(me, secs, lambda t: eye(t) + Vector((0, .5, -.05))); cam = eye; tgt = lambda t: path([(0, (-7.5, 1.0, .5)), (4.6, (-.6, .6, .75)), (9.6, (6.2, -1.6, .5))], t); fstop = 4; lens = 20; focus = lambda t: P[0]; shake = .06; roll = lambda t: .07 * math.sin(1.5 * t)

# The close. The six in a row: 1 Duncan, 2 Stiley, 4 Tirado, 5 Felch, 3 Hamilton, 0 Williams (his place becomes "you")
if s in ("yourope", "names", "cold", "askring"):
    ROW = {1: (-7.0, -2.6), 2: (-4.4, -5.0), 4: (-1.7, -2.6), 5: (1.0, -5.0), 3: (3.6, -2.6), 0: (6.2, -4.7)}
    for k, (x, y) in ROW.items(): pos[k] = lambda t, k=k, x=x, y=y: Vector((x, y, .28)) + bob(k, t); amp[k] = lambda t, k=k: breathe(t, k)
    U = Vector((*ROW[0], .28))
    if s == "yourope":   # from your eyes: it comes down out of the light and lands beside you
        off(0); eye = lambda t: U + Vector((0, 0, .16)) + bob(2, t) * 1.5; me = light("POINT", (0, 0, 0), 16, (1, .5, .2), shadow_soft_size=.3); move(me, secs, lambda t: eye(t) + Vector((0, .4, -.05)))
        heli = lambda t: U + Vector((-3.2 + .2 * math.sin(1.3 * t), 7.5, 11.5 + .15 * math.sin(2.2 * t))); land = U + Vector((-.95, 1.75, -.10))
        ring = lambda t: path([(0, U + Vector((-2.3, 5.2, 7.0))), (1.9, land)], t) + Vector((.22 * math.sin(3 * t) * (1 - step(t, 1.3, 1.9)), 0, .07 * math.sin(5 * (t - 1.9)) * math.exp(-1.2 * (t - 1.9)) if t > 1.9 else 0))
        cam = eye; tgt = lambda t: path([(0, U + Vector((-2.4, 6, 5.6))), (2.0, land + Vector((-.25, .4, .32))), (5, land + Vector((-.7, .6, .36)))], t); lens = 22; fstop = 4; focus = ring; shake = .05; roll = lambda t: .06 * math.sin(1.5 * t)
    elif s == "names":
        cam = lambda t: path([(0, (-.7, -18.6, 3.3)), (6.4, (.1, -16.4, 2.9))], t); tgt = lambda t: (-.3, -2, .95); lens = 30; fstop = 0
    elif s == "cold":
        amp[0] = lambda t: 1.1 - .85 * step(t, .3, 3.2) + .10 * noise.noise(Vector((t * 5, 0, 0))); cam = lambda t: U + path([(0, (2.3, -2.5, .42)), (3.4, (1.5, -1.65, .22))], t); tgt = lambda t: U + Vector((-.35, .15, .10)); focus = lambda t: U; fstop = 1.6; lens = 32
    else:                # it hangs between your light and the next one
        amp[0] = lambda t: .75 * breathe(t); heli = lambda t: Vector((3.6, -1.2, 12)); ring = lambda t: Vector((4.95, -4.3, .98)) + Vector((.16 * math.sin(1.5 * t), .10 * math.sin(1.1 * t + 1), .03 * math.sin(2.1 * t))); ringrot = lambda t: (math.pi / 2 + .10 * math.sin(1.3 * t), .06 * math.sin(1.7 * t), .55 + .30 * math.sin(.8 * t))
        cam = lambda t: path([(0, (6.6, -9.0, 1.25)), (5, (6.0, -8.0, 1.12))], t); tgt = lambda t: (4.75, -3.4, .62); focus = ring; fstop = 2.0; lens = 34

far_up = s in ("bank1", "three", "snap", "wide3", "olian"); size = .24 if s == "wide3" else .17 if far_up else .12   # seen from high up the lights are drawn larger
YOU = None
if s == "cold":         # your own light goes out slowly: its glow falls, not only its size
    YOU = mat("you", (1, .42, .10), emit=11); em = YOU.node_tree.nodes.get("Principled BSDF").inputs["Emission Strength"]
    for f in range(int(secs * FPS) + 2): em.default_value = 11 * max(.03, amp[0](f / FPS) - .22); em.keyframe_insert("default_value", frame=f)
for k in range(6):
    if all(amp[k](secs * i / 8) == 0 for i in range(9)): continue
    g = gold.get(k)
    if not g or any(g(secs * i / 40) < 1 for i in range(41)): e = person((0, 0, 0), YOU if YOU and k == 0 else WARM, r=size); move(e, secs, pos[k]); glow(e, secs, lambda t, k=k: amp[k](t) * (1 - g(t) if g else 1), 60)
    if g: e = person((0, 0, 0), GOLD, r=size * 1.2); move(e, secs, pos[k]); glow(e, secs, lambda t, k=k: amp[k](t) * g(t), 16 if far_up else 45)
if s == "olian":
    for fn, m, am in extra: e = person((0, 0, 0), m, r=.13); e.children[1 if e.children[1].type == "LIGHT" else 0].data.color = (.85, .92, 1); move(e, secs, fn); glow(e, secs, am, 60)

if heli:
    rig = empty("rig"); h = helicopter(Z.BODY, Z.DARK, Z.BLUR, rig, secs); h.rotation_euler = (.06 if yaw else 0, .10 if yaw else .03, yaw); move(rig, secs, heli)
    if not spot: spot = (K(1.), lambda t: heli(t) + Vector((3.8, 1.4, -12.6)))
    so = light("SPOT", (0, 0, 0), 15000, (.86, .93, 1), spot_size=.62, spot_blend=.5); so.rotation_mode = "QUATERNION"; lens_at = lambda t: heli(t) + Vector((.9, -.2, -1.2)); move(so, secs, lens_at); move(so, secs, lambda t: (spot[1](t) - lens_at(t)).to_track_quat("-Z", "Y"), "rotation_quaternion")
    for f in range(int(secs * FPS) + 2): so.data.energy = 15000 * spot[0](f / FPS); so.data.keyframe_insert("energy", frame=f)
if ring:
    rg = prim("torus", RING, major_radius=.40, minor_radius=.10); move(rg, secs, ring); move(rg, secs, ringrot, "rotation_euler"); lines.append((lambda t: heli(t) + Vector((.2, .9, -.7)), lambda t: Vector(ring(t)) + Vector((0, 0, .38)), ROPE, .014 if s in ("yourope", "askring") else .025))
for l_a, l_b, l_m, l_r in lines: stretch(l_m, l_r, secs, l_a, l_b)
if vest:   # a small yellow vest: two pads and a collar; it swells when it fills with air
    v = empty("vest"); v.rotation_euler = (.12, -.08, .6)
    for x in (-.17, .17): prim("uv_sphere", VEST, (.15, .30, .075), parent=v, radius=1, location=(x, 0, 0))
    prim("torus", VEST, (1, 1, .8), parent=v, major_radius=.20, minor_radius=.065, location=(0, .30, .03)); move(v, secs, lambda t: Vector(vest(t)[0]) + Vector((0, 0, .03 * math.sin(2 * t)))); move(v, secs, lambda t: (.72 + .38 * vest(t)[1], .72 + .38 * vest(t)[1], .35 + 1.0 * vest(t)[1]), "scale")

near = [(Vector(cam(secs * i / 5)), 1.6 if s in ("descent", "low", "search") else 3.0) for i in range(6)]
snow(Z.FLAKE, box, flakes, secs, avoid=near, gust=gust); air(.0075 if s != "descent" else .0085)
co = camera(secs, cam, tgt, lens, fstop, focus, shake, roll)
if s == "names":         # where each light sits on screen (1920x1080), for the name labels in the edit
    import json
    from bpy_extras.object_utils import world_to_camera_view as w2c
    S = bpy.context.scene; S.render.resolution_x, S.render.resolution_y = 1920, 1080; at = []
    for f in range(0, int(secs * FPS) + 1, 6): S.frame_set(f); at.append([[round(v.x * 1920), round((1 - v.y) * 1080)] for v in (w2c(S, co, pos[k](f / FPS)) for k in (1, 2, 4, 5, 3, 0))])
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "names_at.json"), "w").write(json.dumps(at)); print("NAMES", at[0], at[-1])
if s == "boots":         # the pilot's view: two boots on pedals, a curved window below
    LEA = mat("boot", (.115, .070, .042), .38, bump=.25, bump_scale=9); LACE = mat("lace", (.42, .36, .28), .8); SOLE = mat("sole", (.012, .011, .010), .8); CLOTH = mat("cloth", (.055, .075, .105), .95, bump=.6, bump_scale=14); FR = mat("frame", (.02, .023, .027), .5)
    for x in (-.30, .30):
        for sc, lo in (((.112, .17, .085), (x * .98, -.13, -1.0)), ((.100, .30, .100), (x, -.31, -.98)), ((.118, .16, .118), (x * 1.02, -.56, -.93)), ((.118, .30, .30), (x * 1.06, -.76, -.72))): prim("uv_sphere", LEA, sc, parent=co, radius=1, location=lo)
        prim("uv_sphere", SOLE, (.128, .20, .05), parent=co, radius=1, location=(x * .98, -.13, -1.05)); prim("uv_sphere", CLOTH, (.165, .20, .40), parent=co, radius=1, location=(x * 1.08, -.86, -.66))
        for q in range(6): prim("cube", LACE, (.115 + .006 * q, .011, .012), (0, 0, .22 * (-1) ** q), co, size=1, location=(x, -.20 - .055 * q, -.893 + .003 * q))
        prim("cube", FR, (.30, .05, .05), parent=co, size=1, location=(x, -.10, -1.10))
    prim("torus", FR, (1.45, .92, 1), parent=co, major_radius=.86, minor_radius=.075, major_segments=72, location=(0, 0, -1.15)); prim("cube", FR, (.05, 1.7, .05), parent=co, size=1, location=(0, .0, -1.2))
    light("POINT", (.1, .25, -.25), 9, (.8, .9, 1), co)
finish(a, secs, blur=True)
