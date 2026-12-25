"""The jet in the snow, plain and unmarked. Shots: parked (o14), stall (f01, nose too high and sinking), tooclose (t08, two jets nose to tail; a glass copy
slides ahead to where the front one should be; no distance in metres is shown), bridge_gap (f07) and bridge_calm (a04). Tag "Model, not to scale".
bridge_gap: 97 ft of railing and 41 ft of wall were torn away (S1 p.5); no vehicle, no crash, nobody is shown.
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"parked": 3.2, "stall": 6.4, "tooclose": 5.0, "bridge_gap": 5.4, "bridge_calm": 6.0}
a = args(SHOTS); secs = SHOTS[a.shot]; s = a.shot; reset()
SNOW = mat("snow", (.86, .90, .95), .9, bump=.6, bump_scale=.35); TAR = mat("tar", (.13, .15, .18), .4, bump=.4, bump_scale=.7); SKIN = mat("skin", (.78, .80, .83), .35, .1); METAL = mat("metal", (.42, .46, .50), .3, .7); DARK = mat("dark", (.012, .014, .018), .35)
FLAKE = mat("flake", (.9, .95, 1), .9, emit=.35); LAMP = mat("lamp", (1, .78, .48), emit=20); BLUE = mat("blue", (.1, .3, 1), emit=22); CONC = mat("conc", (.34, .36, .38), .9, bump=.35, bump_scale=2); STEEL = mat("steel", (.22, .25, .28), .45, .6); fog = .011; back = ((.30, .38, .48), .55)

if s in ("parked", "tooclose"):
    obj("field", [(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [(0, 1, 2, 3)], SNOW); sheet("way", TAR, 4, 4, lambda u, v: (-11 + 22 * u, -90 + 220 * v, .02))
    for k in range(16):
        for q in (12, -12): prim("uv_sphere", BLUE, radius=.13, segments=12, ring_count=8, location=(q, -70 + 12 * k, .35))
if s == "parked":
    j = airliner(SKIN, METAL, DARK); roof = [(q * .8, y, 5.12 - .16 * q * q) for y in (-9, 10) for q in (-1.4, -.7, 0, .7, 1.4)]; obj("cap", roof, [(q, q + 1, q + 6, q + 5) for q in range(4)], SNOW, True, j)
    light("SPOT", (22, 26, 12), 9000, (1, .80, .55), spot_size=1.0, spot_blend=.6); aim(bpy.data.objects["SPOT"], (0, 4, 2)); light("POINT", (-9, 14, 6), 700, (.7, .84, 1))
    cam = lambda t: (17.5 - .9 * t, 25 - .8 * t, 1.7); tgt = lambda t: (.4, 5.5, 3.2); lens = 30; box = ((-30, 35), (-30, 35), (.1, 18)); fl = 15000; wind = dict(wind=(.6, -.2, -1), speed=2.6)
elif s == "stall":        # the camera flies backwards in front of it, a little below
    j = airliner(SKIN, METAL, DARK); move(j, secs, lambda t: (.8 * math.sin(.8 * t), 0, 6 - .45 * t - .28 * t * t)); buzz = lambda t: .010 * math.sin(t * 61) * step(t, .8, 1.6); move(j, secs, lambda t: (.34 + .10 * step(t, 0, 3) + buzz(t), .10 * math.sin(1.6 * t) + buzz(t + .1), 0), "rotation_euler")
    light("SPOT", (0, 12, 2.4), 700, (.92, .96, 1), j, spot_size=.6, spot_blend=.7).rotation_euler = (math.radians(86), 0, 0)
    cam = lambda t: (24 - .6 * t, 46 - .8 * t, -1.0 - .3 * t); tgt = lambda t: (0, 0, 9.0 - .45 * t - .28 * t * t); lens = 34; box = ((-30, 30), (-30, 45), (-14, 20)); fl = 14000; wind = dict(wind=(.1, -1, -.18), speed=17); fog = .024; back = ((.52, .60, .68), .95)
elif s == "tooclose":
    me = airliner(SKIN, METAL, DARK); fr = airliner(SKIN, METAL, DARK, rear=True); fr.location = (0, 35, 0); GLASS = mat("ghost", (.35, .78, 1), .15, emit=.9, alpha=.16); RED = mat("red", (1, .16, .06), emit=5); GREEN = mat("green", (.1, 1, .42), emit=5)
    g = airliner(GLASS, GLASS, GLASS, windows=False, rear=True); gy = lambda t: 35 + 42 * step(t, 1.9, 4.2); move(g, secs, lambda t: (0, gy(t), .02))
    bar = lambda m, f: [prim("cube", m, (.35, 1, .05), size=1, location=(8.5, 0, .08)), f]
    r, _ = bar(RED, 0); r.location.y = 17.7; r.scale.y = 4.0; e, _ = bar(GREEN, 0); move(e, secs, lambda t: (8.5, 20 + (gy(t) - 35) / 2, .07)); move(e, secs, lambda t: (.35, max(.01, gy(t) - 35), .05), "scale")
    heat = mat("warmair", (1, .55, .28), emit=.25, alpha=.018)
    for k in range(5): prim("uv_sphere", heat, (1.6 + .3 * k, 2.6, 1.0 + .2 * k), radius=1, location=(0, 21.5 - 2.4 * k, 3.3 - .2 * k))
    cam = lambda t: path([(0, (17, 9, 3.2)), (4.4, (40, 30, 42))], t); tgt = lambda t: path([(0, (0, 18, 2.6)), (4.4, (0, 45, 0))], t); lens = 28; box = ((-30, 45), (-25, 95), (.1, 34)); fl = 14000; wind = dict(wind=(.4, -.2, -1), speed=2.6); fog = .006
else:
    gap = s == "bridge_gap"; obj("deck", [(-120, -7, 0), (120, -7, 0), (120, 0, 0), (-120, 0, 0)], [(0, 1, 2, 3)], TAR); obj("drift", [(-120, -1.4, .05), (120, -1.4, .05), (120, .6, .16), (-120, .6, .16)], [(0, 1, 2, 3)], SNOW); obj("river", [(-400, .7, -9), (400, .7, -9), (400, 400, -9), (-400, 400, -9)], [(0, 1, 2, 3)], mat("water", (.004, .012, .022), .08, bump=.14, bump_scale=.8, flow=.4))
    ICE = mat("ice", (.80, .88, .95), .55); V, F = [], []
    for _ in range(900):
        x, y, r = random.uniform(-90, 110), 5 + 110 * random.random() ** 1.3, random.uniform(.8, 2.6); k = len(V)
        if gap and math.hypot((x - 12) * .7, y - 16) < 13: continue
        V += [(x + r * random.uniform(.7, 1.1) * math.cos(q * 1.047), y + r * random.uniform(.7, 1.1) * math.sin(q * 1.047), -8.9) for q in range(6)]; F.append(tuple(range(k, k + 6)))
    obj("floes", V, F, ICE)
    wall0, wall1, rail0, rail1 = (6, 18.5, -3, 26.6) if gap else (0, 0, 0, 0)
    for x in range(-110, 111):
        if not (gap and wall0 <= x <= wall1): prim("cube", CONC, (1.02, .42, .62), size=1, location=(x, .35, .31))
        if x % 2 == 0 and not (gap and rail0 < x < rail1): prim("cube", STEEL, (.10, .10, .62), size=1, location=(x, .35, .92))
    for z in (.88, 1.20):
        if gap:
            for p in ([(-111, .35, z), (-20, .35, z), (-6, .35, z), (-3.4, .5, z), (-2.2, 1.3, z - .25), (-1.6, 2.1, z - .8)], [(28.4, 1.5, z - .5), (28.0, .8, z - .1), (27.4, .4, z), (31, .35, z), (60, .35, z), (111, .35, z)]): line("rail", p, .055, STEEL)
        else: line("rail", [(-111, .35, z), (0, .35, z), (111, .35, z)], .055, STEEL)
    for i in range(-5, 6):
        x = 12 + i * 21
        if gap and i == 0: continue
        prim("cylinder", STEEL, radius=.09, depth=7.4, location=(x, -.35, 3.7)); prim("cube", STEEL, (.12, 1.6, .10), size=1, location=(x, -1.1, 7.4)); m = LAMP if gap else mat(f"l{i}", (1, .62, .25) if i == 1 else (.92, .94, 1), emit=20); prim("uv_sphere", m, (1.5, 1, .55), radius=.24, location=(x, -1.75, 7.25)); lt = light("POINT", (x, -1.75, 6.9), 420, (1, .62, .28) if i == 1 and not gap else (1, .84, .62) if gap else (.85, .92, 1), shadow_soft_size=.3)
        if not gap:       # they come on one by one towards us; the last one is warm
            order = {5: 0, 4: 1, 3: 2, 2: 3, -5: 9, -4: 9, -3: 9, -2: 9, -1: 9, 0: 9, 1: 4}[i]; t0 = .5 + .55 * order if order < 9 else 99; em = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
            for f in range(int(secs * FPS) + 2): g = step(f / FPS, t0, t0 + .35); em.default_value = .05 + (30 if i == 1 else 20) * g; em.keyframe_insert("default_value", frame=f); lt.data.energy = (900 if i == 1 else 420) * g; lt.data.keyframe_insert("energy", frame=f)
    if gap: cam = lambda t: (-1.5 + 1.3 * t, -5.6, 2.5); tgt = lambda t: (10.5 + .7 * t, 6, -2.2); fl = 9000
    else: cam = lambda t: (-3 + .9 * t, -4.8, 1.75); tgt = lambda t: (36 + .5 * t, 1.6, 3.1); fl = 5000
    lens = 28; box = ((-25, 70), (-8, 40), (-8, 14)); wind = dict(wind=(.25, .15, -1), speed=1.7 if gap else 1.1); fog = .009; back = ((.075, .13, .22), .8)

snow(FLAKE, box, fl, secs, avoid=[(Vector(cam(secs * i / 5)), 2.4) for i in range(6)], **wind)
world(*back, fog, ((0, 30, 20), (420, 420, 80))); su = light("SUN", (0, 0, 50), .9, (.72, .84, 1), angle=.5); su.rotation_euler = (.8, .3, 0)
if s == "stall": bpy.data.materials["haze"].node_tree.nodes["Volume Scatter"].inputs["Color"].default_value = (1, 1, 1, 1)   # no colour cast in thick cloud
camera(secs, cam, tgt, lens, 0, None, .03 if s != "stall" else .16)
finish(a, secs, exposure=.1 if "bridge" not in s else .35)
