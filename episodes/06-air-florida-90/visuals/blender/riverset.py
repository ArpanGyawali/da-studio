"""The river set (ice, water, bank, far bridge, torn tail), used by river.py and rescue.py. A sketch, not a survey: "Model, not to scale"."""
from types import SimpleNamespace
from kit import *


def build(gone=False, wreck=True, far_bridge=True):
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
    wf.append(tuple(range(ln * seg, ln * seg + seg)))   # close the far end
    tube = obj("tube", wv, wf, HULL, True); tube.modifiers.new("s", "SOLIDIFY").thickness = .09
    fin = obj("fin", [(5.2, 0, 1.6), (9.9, 0, 1.4), (12.3, 0, 7.0), (10.1, 0, 7.0)], [(0, 1, 2, 3)], HULL); fin.modifiers.new("s", "SOLIDIFY").thickness = .28
    for sgn in (1, -1):
        st = obj("stab", [(7.2, .3 * sgn, 1.7), (9.7, .3 * sgn, 1.6), (11.4, 5.0 * sgn, 2.2), (10.0, 5.0 * sgn, 2.2)], [(0, 1, 2, 3)], HULL); st.modifiers.new("s", "SOLIDIFY").thickness = .18; st.parent = tube
    fin.parent = tube
    tube.location = (1.0, 1.5, -.35); tube.rotation_euler = (.42, -.13, .35)
    if gone: tube.rotation_euler = (1.25, -.05, .12); tube.location = (2.6, 3.2, -1.25)   # the wreckage has moved

    if not wreck:
        for o in [tube, *tube.children]: o.hide_render = True
    return SimpleNamespace(tube=tube, bank=bpy.data.objects["bank"], ICE=ICE, EDGE=EDGE, WATER=WATER, HULL=HULL, DARK=DARK, BODY=BODY, CONC=CONC, WARM=WARM, ROPE=ROPE, RING=RING, FLAKE=FLAKE, LAMP=LAMP, BLUR=BLUR)


HERO = (Vector((8.5, -24, 3.0)), Vector((.2, 2, 6.0)))
SPOTS = [(.3, .4, .75), (-3.4, -1.0, .28), (-1.6, -3.6, .28), (2.2, -3.0, .28), (5.6, -2.7, .28), (-5.6, 2.2, .28)]   # 0 is the man in the wreckage
bob = lambda k, t: Vector((.10 * math.sin(.9 * t + k), .08 * math.sin(.7 * t + 2 * k), .055 * math.sin(2.1 * t + 1.7 * k)))


def air(haze=.0075):
    world((.075, .13, .22), .75, haze, ((0, 20, 24), (260, 240, 60)))
    su = light("SUN", (0, 0, 50), .9, (.62, .76, 1), angle=.2); su.rotation_euler = (1.05, .15, -.7)
