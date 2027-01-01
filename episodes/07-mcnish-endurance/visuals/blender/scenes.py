"""Every 3D scene of episode 07 (tag on screen: "Model"). Parts: caird.py; helpers: kit.py from episode 06.
  blender -b --factory-startup -P scenes.py -- OUT --shot spine [--still 2.0] [--w 960] [--samples 32] [--gpu]
With STILLS=1.2,4.0 in the environment it writes OUT_1.2.png and OUT_4.0.png instead of the animation.
"""
import math, os, random, sys
import bpy
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "..", "06-air-florida-90", "visuals", "blender")]
import kit as K

# seconds: a little longer than the line it plays under
SHOTS = {"boats_turn": 5, "boats_low": 5, "boats_water": 5, "sea_foot": 5, "wall_up": 5, "wall_hold": 8, "sides_up": 8, "seam_fill": 9, "caird_turn": 5, "seam_open": 6, "hull_gaps": 7, "beach": 9, "canvas_stiff": 4, "spine": 9,
         "deck_build": 8, "light_deck": 12, "surf_roll": 4, "sea_high": 4, "sea_down": 4, "inside": 8, "ice_grow": 10, "ice_deck": 5, "night_far": 6, "wave_lift": 11, "after": 7, "lives": 4, "above": 12, "sides_off": 10}
a = K.args(SHOTS); secs = SHOTS[a.shot]; shot = a.shot; K.reset(7)
from caird import *
T = lambda t: min(1, max(0, t / secs)); E = lambda t: K.ease(T(t)); STEP = K.step


def done(**k):
    ts = [x for x in os.environ.get("STILLS", "").split(",") if x]
    if not ts: return K.finish(a, secs, **k)
    base = a.out
    for x in ts: a.still, a.out = min(float(x), secs - .1), f"{base}_{x}.png"; K.finish(a, secs, **k)


def live(o, fn):
    """Move every point of a mesh on every frame: fn(seconds) gives the points."""
    def go(sc, *_): o.data.vertices.foreach_set("co", np.asarray(fn(sc.frame_current / K.FPS), "f4").ravel()); o.data.update()
    bpy.app.handlers.frame_change_pre.append(go); go(K.S)


def appear(o, t):
    for f, h in ((0, t > 0), (max(1, round(t * 30)), False)): o.hide_render = h; o.keyframe_insert("hide_render", frame=f)


def fly(o, t0, off, dur=.55, out=False):
    """A part comes in from `off` and settles (out: leaves again)."""
    home = o.location.copy(); off = Vector(off)
    if not out: appear(o, t0)
    K.move(o, secs, lambda t: home + off * (STEP(t, t0, t0 + dur) if out else 1 - STEP(t, t0, t0 + dur)))


def orbit(r, h, a0, a1, tgt, lens=33, fstop=5.6, h1=None, r1=None, **k):
    an = lambda t: math.radians(a0 + (a1 - a0) * E(t)); R = lambda t: r + ((r1 or r) - r) * E(t); Z = lambda t: h + ((h if h1 is None else h1) - h) * E(t)
    K.camera(secs, lambda t: (tgt[0] + R(t) * math.cos(an(t)), tgt[1] + R(t) * math.sin(an(t)), Z(t)), lambda t: tgt, lens=lens, fstop=fstop, **k)


def day(power=4.2, sky=.75): K.world((.50, .66, .90), sky); sun((math.radians(66), 0, math.radians(-52)), power, (1, .86, .68))
def on_ice(o, z=.30): e = K.empty("rig"); o.parent = e; o.location = (0, 0, z); sledge(e); return e
def deckpt(s, w, up=0.): p = point(s, 1, RAISE); return Vector((p.x, w * (p.y + .03), p.z + .03 + .10 * (1 - w * w) + up))


def canvas_mat(glow=0.):
    m = fine(K.mat("deckcanvas", (.40, .36, .28), .92, bump=.6, bump_scale=7), .05)
    if glow:   # thin enough for a lamp to shine through
        n = m.node_tree; b = n.nodes["Principled BSDF"]; t = n.nodes.new("ShaderNodeBsdfTranslucent"); t.inputs[0].default_value = (.95, .70, .38, 1); x = n.nodes.new("ShaderNodeMixShader"); x.inputs[0].default_value = glow; n.links.new(b.outputs[0], x.inputs[1]); n.links.new(t.outputs[0], x.inputs[2]); n.links.new(x.outputs[0], n.nodes["Material Output"].inputs[0])
    return m


def battens(e, at=None):
    """Sledge runners lengthwise, box lids across. at(i) = second the part arrives."""
    w, lid, i = OLD(), grain("lids", (.42, .30, .17), (.25, .16, .08)), 0
    for y in (-.36, -.12, .12, .36):
        o = K.line("runner", [deckpt(-.60 + 1.45 * k / 12, y / max(.3, point(-.60 + 1.45 * k / 12, 1, RAISE).y) if point(-.60 + 1.45 * k / 12, 1, RAISE).y > .42 else y * 1.9, -.085) for k in range(13)], .024, w, e)
        if at: fly(o, at(i), (0, 0, 1.6), .4)
        i += 1
    for k in range(11):
        s = -.56 + 1.40 * k / 10; j = random.uniform(-.03, .03); o = K.sheet("lid", lid, 1, 10, lambda u, v: deckpt(s + ((u - .5) * .26 + (v - .5) * j) / L2, (v * 2 - 1) * .95, -.034), e); q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = .018
        if at: fly(o, at(i), (0, 0, 1.4), .35)
        i += 1


def deck(e, m, upto=None, lift=0., n=70):
    """The canvas over the top. upto(t) = how far it has been drawn, 0..1."""
    def P(q): return [deckpt(.98 - 1.60 * u / n * q, v / 7 - 1, lift - .010 * abs(math.sin(u * q * .8)) + (.05 * math.exp(-((n - u) / 2.5) ** 2) if q < .999 else 0)) for u in range(n + 1) for v in range(15)]
    o = K.obj("deck", P(1), [(i * 15 + j, i * 15 + j + 1, (i + 1) * 15 + j + 1, (i + 1) * 15 + j) for i in range(n) for j in range(14)], m, True, e)
    if upto: live(o, lambda t: P(max(.004, upto(t))))
    return o


def float_boat(sea, b, x=lambda t: 0., y=lambda t: 0., sink=lambda t: .52, roll=lambda t: 0., pitch=lambda t: 0., head=.12, ease=.8):
    for f in range(int(secs * K.FPS) + 2):
        t = f / K.FPS; z, px, py = sea.pose(x(t), y(t), t); b.location = (x(t), y(t), z - sink(t)); b.rotation_euler = (py * ease + roll(t), -px * ease + pitch(t), head); b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)


def spray(n, born, src, vel, spread, size=.05, seed=4):
    """White drops thrown up: one mesh of small beads on ballistic paths, each drawn out along the way it flies."""
    n *= 3; r = np.random.default_rng(seed); p0 = np.array(src) + r.normal(0, 1, (n, 3)) * np.array(spread); v0 = np.array(vel) + r.normal(0, 1, (n, 3)) * np.array((2.2, 2.6, 1.8)); tb = born[0] + r.random(n) * (born[1] - born[0]); sz = size * .42 * r.uniform(.25, 1., (n, 1)) ** 1.6
    def P(t):
        q = np.maximum(0, t - tb)[:, None]; c = p0 + v0 * q + np.array((0, 0, -4.9)) * q * q; w = v0 + np.array((0, 0, -9.8)) * q; w = w / np.linalg.norm(w, axis=1, keepdims=True); a = np.cross(w, (.31, .95, .02)); a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-9; h = np.cross(w, a); k = sz * ((t > tb) & (q[:, 0] < 2.6))[:, None]
        return np.stack([c + w * k * 2.2, c + a * k, c + h * k, c - a * k, c - h * k, c - w * k * 2.2], 1).reshape(-1, 3)
    o = K.obj("spray", P(0), [tuple(6 * i + k for k in f) for i in range(n) for f in ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4))], K.mat("foam", (.75, .80, .84), .5, emit=.12), True); live(o, P); return o


def night(power=1.1, sky=.10): K.world((.10, .17, .30), sky); sun((math.radians(62), 0, math.radians(150)), power, (.62, .76, 1), .06)


def shingle(size=70, n=260):
    """A stony beach with old snow in patches; behind it the land goes up. Loose stones lie near the boat."""
    def h(x, y): return .05 * K.noise.noise(Vector((x, y, 0)) * 2.2) + .03 * K.noise.noise(Vector((x, y, 0)) * 7) + (.10 * max(0, y - 6) + 5.5 * max(0, (y - 16) / 18) ** 1.3 * (1 + .8 * K.noise.noise(Vector((x, y, 0)) * .16)) if y > 6 else 0) - .02
    m = stones(); rk = grain("rock", (.125, .122, .116), (.050, .050, .053), (1.6, 1.6, 1.6), .85, .6); r = random.Random(31); rocks = []
    for i in range(5):
        o = K.prim("ico_sphere", rk, None, None, None, subdivisions=3, radius=1)
        for v in o.data.vertices: v.co *= 1 + .35 * K.noise.noise(v.co * 1.1 + Vector((i * 7, 0, 0))) + .08 * K.noise.noise(v.co * 4 + Vector((i * 7, 0, 0)))
        o.hide_render = True; rocks.append(o.data)
    for i in range(520):
        x, y = r.uniform(-9, 9), r.uniform(-8, 9); s = .035 + .13 * r.random() ** 3
        if abs(x) < 4.1 and abs(y) < 1.45: continue
        o = K.link(bpy.data.objects.new("stone", rocks[i % 5])); o.scale = (s * r.uniform(1, 1.5), s, s * r.uniform(.5, .8)); o.location = (x, y, h(x, y) + s * .12); o.rotation_euler = (0, 0, r.uniform(0, 6))
    return K.sheet("beach", m, n, n, lambda u, v: (lambda x, y: Vector((x, y, h(x, y))))((u - .5) * size * 1.5, (v - .3) * size))


# ================================================== the scenes ==================================================
def two_boats():
    A, B = boat(True, name="caird", floor=True), boat(False, name="second", floor=True); out = []
    for o, x, y, r in ((A, 0, 0, 0), (B, -2.6, 4.1, .22)): e = K.empty("rig"); e.location = (x, y, 0); e.rotation_euler = (0, 0, r); o.parent = e; o.location = (0, 0, .30); out.append((e, sledge(e), r))
    day(); return out


def boats_turn(): two_boats(); snowfield(); orbit(9.6, 3.3, -62, -28, (-.6, 1.2, .75), h1=2.8); done(exposure=-.1)
def boats_low(): two_boats(); snowfield(); boots((3.9, -1.55, -.055), -.15); K.camera(secs, lambda t: (6.3 - .7 * T(t), -3.9 + .5 * T(t), .34 + .05 * T(t)), lambda t: (1.9, -.45, .86), lens=27, fstop=3.2, focus=lambda t: (3.9, -1.55, .3)); done(exposure=-.1)


def under_boat(c, at, r, reach=3.3):
    d = Vector((c.x - at.x, c.y - at.y)); u = d.x * math.cos(r) + d.y * math.sin(r); v = -d.x * math.sin(r) + d.y * math.cos(r); return math.hypot(max(0, abs(u) - L2), v) < reach


def boats_water():
    rigs = two_boats(); sea = Sea(70, 240, .20, color=(.012, .035, .048)); sea.play(); m = SNOW(); rnd = random.Random(5); n = 15; st = 3.0   # plates of ice that tilt, sink and leave the boats afloat
    P = {(i, j): Vector(((i - n / 2 + rnd.uniform(-.34, .34)) * st, (j - n / 2 + rnd.uniform(-.34, .34)) * st, 0)) for i in range(n + 1) for j in range(n + 1)}
    for i in range(n):
        for j in range(n):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]; c = sum(q, Vector()) / 4; q = [(p - c) * .992 for p in q]
            o = K.obj("plate", [p + Vector((0, 0, z)) for z in (0, -.5) for p in q], [(0, 1, 2, 3), (7, 6, 5, 4)] + [(k, k + 4, (k + 1) % 4 + 4, (k + 1) % 4) for k in range(4)], m); b = o.modifiers.new("b", "BEVEL"); b.width = .06; b.segments = 3
            t0 = .5 + .11 * c.length + rnd.uniform(0, .5); ax = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0)).normalized(); tl = rnd.uniform(.15, .5)
            under = any(under_boat(c, e.location, r) for e, sl, r in rigs); t0, tl, g = (.6, .08, 3.) if under else (t0, tl, .55)   # the ice under a boat goes first and fast: none of it may come up through her
            for f in range(0, secs * K.FPS + 2, 2): w = max(0, f / K.FPS - t0); o.location = c + Vector((0, 0, -.02 - g * w * w)); o.rotation_euler = Matrix.Rotation(tl * min(1.6, w), 3, ax).to_euler(); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    for e, sl, r in rigs:
        for f in range(secs * K.FPS + 2):
            t = f / K.FPS; w = STEP(t, .7, 2.2); z, px, py = sea.pose(e.location.x, e.location.y, t); e.location.z = w * (z - .72); e.rotation_euler = (py * w * .7, -px * w * .8, r); sl.location.z = -1.6 * max(0, t - .8) ** 2
            e.keyframe_insert("location", frame=f); e.keyframe_insert("rotation_euler", frame=f); sl.keyframe_insert("location", frame=f)
    orbit(9.8, 3.0, -40, -26, (-.7, 1.2, .5), lens=30, h1=5.6); done(exposure=-.1, blur=False)


def moonlit(b, power):
    """Moonlight from the camera's side that falls on the boat only, so she stands out from the black water."""
    o = sun((math.radians(55), 0, math.radians(24)), power, (.46, .66, 1), .08); c = bpy.data.collections.new("boat only")
    for q in b.children_recursive:
        if q.type != "EMPTY": c.objects.link(q)
    o.light_linking.receiver_collection = c


def big_ridge(x0, speed, height, foam=.86, falls=None):
    """One wave far bigger than the rest. Its top is at x0 + speed * t. falls(t) = how much of its height it has lost after breaking."""
    full = height
    def f(x, y, t):
        height = full * (1 - (falls(t) if falls else 0))
        d = (x - x0 - speed * t) + .10 * y + 1.6 * np.sin(y * .09); z = height * np.exp(-(np.where(d > 0, d / (height * .60), d / (height * 1.25))) ** 2) * (1 + .10 * np.sin(y * .21 + 1)); return z, np.clip((z - height * foam) / (height * .15), 0, 1) * (d > -2.5), .30 * height * np.clip((z - height * .5) / (height * .5), 0, 1)
    return f


def at_sea(height=1., size=110, n=320, ridge=None, color=(.006, .016, .024), sparkle=False):
    for q in K.S.objects:
        if q.type == "LIGHT" and q.data.type == "SUN": q.visible_glossy = sparkle
    sea = Sea(size, n, height, ridge=ridge, color=color); sea.play(); b = boat(True, name="caird", gear=False); decked(b); return sea, b


def sea_foot():
    K.world((.16, .24, .34), .55); sun((math.radians(74), 0, math.radians(118)), 2.4, (.75, .88, 1), .1); sea, b = at_sea(.8, 120, 340, big_ridge(-21, 2.6, 10.5)); float_boat(sea, b)
    K.camera(secs, sea.over(lambda t: (19 - 1.8 * T(t), -17 + 1.2 * T(t), 5.6 + .3 * T(t))), lambda t: (-4, 0, 3.2), lens=33, fstop=0, shake=.12); done(exposure=.35, blur=False)


# ---------- the ship cut open: bow to +X, stern to -X, the near side taken away ----------
SB = lambda x: 3.8 * max(0, 1 - abs(x / 20) ** 3) ** .7
def shipy(x, z, d=0.): v = math.acos(max(0, min(1, (1 - z / 6.)) ) ** (1 / .9)) / (math.pi / 2); return max(0, SB(x) * math.sin(v * math.pi / 2) ** .6 - d * math.exp(-((x + 2) / 6) ** 2) * math.exp(-((z - 3.4) / 1.9) ** 2))


def ship(hold):
    d = (lambda t: 1.15 * STEP(t, .8, 7) + .03 * math.sin(t * 23) * (t > 1)) if hold else (lambda t: 0.)
    nx, nz = 90, 24; Z = [6 * (k / nz) ** 1.5 for k in range(nz + 1)]; X = [-19.6 + 39.2 * i / nx for i in range(nx + 1)]
    H = lambda t: [(x, shipy(x, z, d(t)), z) for x in X for z in Z]
    hull = K.obj("shiphull", H(0), [(i * (nz + 1) + j, i * (nz + 1) + j + 1, (i + 1) * (nz + 1) + j + 1, (i + 1) * (nz + 1) + j) for i in range(nx) for j in range(nz)], grain("shipside", (.25, .16, .09), (.10, .062, .035), (.35, 5, 5)), True)
    rx = [-18.4 + 1.55 * i for i in range(25)]; rz = [.05 + 5.9 * k / 12 for k in range(13)]
    def R(t):
        o = []
        for x in rx:
            for z in rz: y = shipy(x, z, d(t)); o += [(x - .11, y - .02, z), (x + .11, y - .02, z), (x + .11, max(0, y - .30), z), (x - .11, max(0, y - .30), z)]
        return o
    F = [(r * 52 + k * 4 + q, r * 52 + k * 4 + (q + 1) % 4, r * 52 + (k + 1) * 4 + (q + 1) % 4, r * 52 + (k + 1) * 4 + q) for r in range(len(rx)) for k in range(12) for q in range(4)]
    ribs = K.obj("shipribs", R(0), F, grain("ribwood", (.34, .22, .12), (.17, .10, .055), (6, 6, .8)))
    if hold: live(hull, H); live(ribs, R)
    old = OLD(); K.prim("cube", old, (39, .5, .4), size=1, location=(0, .1, -.12))
    for x in rx[1:-1:2]: K.prim("cube", old, (.24, SB(x), .22), size=1, location=(x, SB(x) / 2, 5.85))
    # the wall, planks across at x = -7, and the water behind it
    xw, N, w = -7., 11, grain("wallwood", (.52, .34, .17), (.30, .18, .085), (6, .8, 6))
    for y in (.5, 1.7, 2.9): K.prim("cube", old, (.2, .2, 4.2), size=1, location=(xw + .24, y, 2.1))
    for k in range(N):
        z = .22 + k * .36; o = K.prim("cube", w, (.10, shipy(xw, z) + .1, .335), (random.uniform(-.012, .012), 0, 0), size=1, location=(xw, shipy(xw, z) / 2, z))
        if not hold and k >= 4: fly(o, .15 + (k - 4) * .62, (2.4, -1.8, 1.2), .5)
    lv = (lambda t: 1.05 + .42 * t) if not hold else (lambda t: 3.35 + .15 * T(t)); wx = [-19 + (xw - .06 + 19) * i / 40 for i in range(41)]
    def Wt(t):
        L = [lv(t) + .035 * math.sin(x * 2.1 + t * 3) + .02 * math.sin(x * 5 - t * 4.3) for x in wx]; return [(x, 0, l) for x, l in zip(wx, L)] + [(x, shipy(x, l, d(t)), l) for x, l in zip(wx, L)] + [(x, 0, .0) for x in wx]
    water = K.obj("shipwater", Wt(0), [(i, i + 1, 41 + i + 1, 41 + i) for i in range(40)] + [(82 + i, 82 + i + 1, i + 1, i) for i in range(40)], K.mat("black", (.008, .030, .040), .06, bump=.12, bump_scale=3, flow=.6), True); live(water, Wt)
    K.prim("plane", K.mat("deep", (.008, .014, .022), .6), size=300, location=(0, -60, -1.2))   # dark under the cut, not empty sky
    # ice pressed against the far side
    sn = SNOW(); K.sheet("floe", sn, 90, 60, lambda u, v: (lambda x, y: Vector((x, y, 4.5 + .35 * K.noise.noise(Vector((x, y, 0)) * .5) + .1 * K.noise.noise(Vector((x, y, 0)) * 2))))((u - .5) * 90, SB((u - .5) * 90) + .1 + v * 45)); r = random.Random(3)
    for i in range(46):
        x = -20 + 40 * i / 45 + r.uniform(-.5, .5); s = r.uniform(.6, 1.9); o = K.prim("cube", sn, (s * 1.4, s, s * .55), (r.uniform(-.7, .7), r.uniform(-.7, .7), r.uniform(0, 3)), size=1, location=(x, SB(x) + .9 + r.uniform(0, 1.6), 4.9 + r.uniform(0, .8))); b = o.modifiers.new("b", "BEVEL"); b.width = .07; b.segments = 2; h = o.location.copy()
        if hold: K.move(o, secs, lambda t, h=h, k=r.uniform(.6, 1.3): h + Vector((0, -d(t) * k * math.exp(-((h.x + 2) / 8) ** 2), .45 * d(t) * k)))
    K.world((.30, .42, .62), .42); sun((math.radians(58), 0, math.radians(200)), 1.6, (.72, .84, 1), .08); K.light("POINT", (xw + 2.2, -.6, 4.4), 900, (1, .62, .30), shadow_soft_size=.18); K.light("POINT", (xw - 5, -1.2, 5.2), 260, (.6, .8, 1), shadow_soft_size=.5)


def wall_up(): ship(False); K.camera(secs, lambda t: (-1.5 - 1.5 * T(t), -12.5 + 1.6 * T(t), 6.6 - .5 * T(t)), lambda t: (-7.6, .8, 2.2), lens=33, fstop=0); done(exposure=.35, blur=False)
def wall_hold(): ship(True); K.camera(secs, lambda t: (1.5 - 1.8 * T(t), -15 + 1.8 * T(t), 9.2 - .8 * T(t)), lambda t: (-3.6, 1.6, 2.9), lens=32, fstop=0, shake=.05); done(exposure=.35, blur=False)


# ---------- the raised sides ----------
def sides(off):
    b = boat(False, name="caird", gear=False); new = NEW(); old = OLD(); i = 0; n = 12
    for k in range(2):
        for q in range(3):
            for sd in (1, -1):
                s0 = -1 + 2 * q / 3; o = strake("new", new, 1, 1, k * RAISE / 2 or .012, (k + 1) * RAISE / 2 - .002, sd, b, s0=s0 + .003, s1=s0 + 2 / 3 - .003, n=24)
                if off: fly(o, 1.2 + (n - 1 - i) * (secs - 3.6) / n, (.2, sd * 1.9, -1.15 - k * .1), .7, True)
                else: fly(o, .5 + i * 4.1 / n, (0, sd * 1.1, 1.0), .5)
                i += 1
    for sd in (1, -1):
        o = K.line("rail", [Vector((p.x, sd * p.y, p.z + .015)) for p in (point(-1 + i / 20, 1, RAISE) for i in range(41))], .034, new, b)
        fly(o, .4 if off else 4.9, (0, sd * (1.6 if off else .8), .8 if off else 1.2), .6, off)
    for sg in (1, -1):   # the end posts grow with the sides, or the new planks would end in the air
        c = Vector((sg * L2 * 1.060, 0, 1.47)); o = K.line("posttop", [Vector((sg * L2 * f, 0, z)) - c for f, z in ((1.0525, 1.28), (1.060, 1.47), (1.068, 1.66))], .052, new, b); o.location = c
        if off: fly(o, .9, (sg * .75, -.5, -1.50), .7, True); K.move(o, secs, lambda t, sg=sg: (0, sg * 1.5 * STEP(t, .9, 1.6), 0), "rotation_euler")
        else: fly(o, .25, (0, 0, .9), .5)
    return b


def sides_up(): on_ice(sides(False)); day(); snowfield(); orbit(8.9, 2.6, -74, -50, (0, 0, .95), h1=2.2); done(exposure=-.1)
def sides_off(): b = sides(True); b.location.z = .12; K.world((.42, .52, .66), .8); sun((math.radians(60), 0, math.radians(-40)), 2.6, (1, .92, .82), .1); shingle(); orbit(9.0, 2.7, -112, -78, (0, 0, .8), h1=2.2); done(exposure=.15)
def caird_turn(): on_ice(boat(True, name="caird")); day(); snowfield(); orbit(8.2, 1.7, -64, -18, (0, 0, 1.0), lens=36, h1=1.5); done(exposure=-.1)


# ---------- one seam, very close ----------
def panel(gap, back):
    """Five planks of the side, 1.7 m long and 14 cm high. gap(t) = the open middle seam."""
    pl = []
    for k in range(5):
        z = (k - 2) * .142 + .071 * 0; o = K.prim("cube", PAINT() if k < 3 else NEW(), (1.7, .03, .138), size=1, location=(0, .012 * (k - 2) ** 2 * .3, z)); b = o.modifiers.new("b", "BEVEL"); b.width = .004; b.segments = 3; pl.append((o, z))
    for o, z in pl: K.move(o, secs, lambda t, o=o, z=z: Vector((0, o.location.y, z + (gap(t) / 2 if z > .1 else -gap(t) / 2 if z < .1 else 0))))
    K.prim("cube", back, (3, .01, 2), size=1, location=(0, .12, 0)); nail = K.mat("iron", (.05, .035, .03), .5, .8)
    for x in (-.7, -.35, 0, .35, .7):
        for o, z in pl: K.prim("cylinder", nail, None, (math.pi / 2, 0, 0), radius=.006, depth=.004, location=(x + .01 * (z > 0), -.018 + .012 * ((z / .142) ** 2) * .3, z))
    return .071   # height of the seam between plank 2 and plank 3


def run(o, t0, t1):
    c = o.data; c.bevel_factor_mapping_end = "SPLINE"
    for f in range(int(secs * 30) + 2): c.bevel_factor_end = max(.0001, STEP(f / 30, t0, t1)); c.keyframe_insert("bevel_factor_end", frame=f)
    appear(o, t0)


def seam_light(): K.world((.45, .55, .70), .45); d = K.light("AREA", (-1.6, -1.5, 1.2), 34, (1, .85, .66), size=.5); K.aim(d, (0, 0, 0))


def seam_fill():
    z = panel(lambda t: .014, DARK()); seam_light(); r = random.Random(2); cord = K.line("wick", [Vector((-.8 + 1.6 * i / 40, -.013 + r.uniform(-.0015, .0015), z + r.uniform(-.0015, .0015))) for i in range(41)], .0085, fine(K.mat("wick", (.66, .60, .46), 1, bump=.8, bump_scale=150), .003)); run(cord, .7, 4.2)
    for q, (c, x0, x1) in enumerate((((.03, .10, .26), -.8, -.28), ((.48, .24, .05), -.29, .27), ((.30, .05, .03), .26, .8))):   # artist's paint, three tubes
        m = fine(K.mat("oil", c, .28, bump=.7, bump_scale=38), .006); m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = .6; o = K.line("paint", [Vector((x0 + (x1 - x0) * i / 24, -.021 + r.uniform(-.0008, .0008), z + r.uniform(-.003, .003))) for i in range(25)], .017, m); o.scale = (1, .45, 1); pp = o.data.splines[0].points
        for g, w in ((0, .35), (1, .8), (23, .8), (24, .35)): pp[g].radius = w
        o.scale = (1, .45, 1); o.location.y = -.0115; run(o, 4.5 + q * 1.25, 5.8 + q * 1.25)
    K.camera(secs, lambda t: (-.52 + .92 * T(t), -.62, .20), lambda t: (-.36 + .80 * T(t), 0, z), lens=42, fstop=2.8); done(exposure=.2)


def seam_open():
    z = panel(lambda t: .010 + .036 * STEP(t, .5, 3.4) + .002 * math.sin(t * 19) * (t < 3.4), K.mat("daylight", (.62, .78, .95), emit=1.1)); seam_light(); r = random.Random(2); mm = [fine(K.mat("oil", c, .5, bump=.7, bump_scale=45), .004) for c in ((.05, .10, .19), (.34, .18, .05), (.22, .05, .035))]
    def chip(w, m):   # a broken flake of old paint
        n = 9; up = [Vector((-w / 2 + w * i / n, 0, r.uniform(.006, .015) * (.35 if i in (0, n) else 1))) for i in range(n + 1)]; dn = [Vector((-w / 2 + w * i / n + r.uniform(-.003, .003), 0, -r.uniform(.006, .015) * (.35 if i in (0, n) else 1))) for i in range(n + 1)]
        o = K.obj("chip", up + dn, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], m); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .004; return o
    for q in range(9):   # the old paint has cracked into pieces; some fall
        x = -.72 + q * .18; o = chip(r.uniform(.09, .16), mm[min(2, q // 3)]); o.rotation_euler = (0, r.uniform(-.1, .1), 0); o.location = (x, -.018, z - .012 * (q % 2)); h = o.location.copy(); t0 = 1.0 + r.uniform(0, 2.2)
        if q % 3 == 1: K.move(o, secs, lambda t, h=h: h + Vector((0, 0, -.016 - .018 * STEP(t, .5, 3.4))))
        else: K.move(o, secs, lambda t, h=h, t0=t0: h + Vector((0, -.05 * max(0, t - t0), -4.9 * max(0, t - t0) ** 2))); K.move(o, secs, lambda t, t0=t0, w=r.uniform(-3, 3): (w * max(0, t - t0), 0, 0), "rotation_euler")
    K.camera(secs, lambda t: (.34 - .30 * T(t), -.60 + .10 * T(t), .18), lambda t: (.06 - .06 * T(t), 0, z), lens=42, fstop=2.8); done(exposure=.1)


def hull_gaps():
    b = boat(True, name="caird", gear=False, shell=False, gap=.010); on_ice(b); snowfield(); K.world((.16, .26, .46), .32); sun((math.radians(74), 0, math.radians(-40)), .5, (.6, .75, 1), .1)
    for i in range(7):
        x = -2.7 + .9 * i; l = K.light("POINT", (x, 0, .95), 1, (1, .80, .52), shadow_soft_size=.10)
        for f in range(secs * 30 + 2): l.data.energy = 150 * STEP(f / 30, .3 + i * .75, .8 + i * .75); l.data.keyframe_insert("energy", frame=f)
    K.camera(secs, lambda t: (-3.6 + 6.4 * E(t), -3.3, .92), lambda t: (-2.3 + 5.0 * E(t), 0, .95), lens=32, fstop=4); done(exposure=.4)


# ---------- the beach on Elephant Island ----------
def grey(p=1.1): K.world((.40, .48, .58), .55, haze=.022, box=((0, 10, 8), (120, 90, 24))); sun((math.radians(50), 0, math.radians(-30)), p, (.9, .95, 1), .4)
def blow(n=5200): K.snow(K.mat("flake", (.85, .9, .95), .6, emit=.25), ((-14, 14), (-9, 13), (0, 7)), n, secs, wind=(-1, .10, -.18), speed=8.5)


def beach():
    b = boat(True, name="caird"); b.location.z = .12; shingle(); grey(); blow(); A, B = figure(legs=True, walk=secs), figure(legs=True, walk=secs, coat=(.055, .058, .062)); way = lambda t: math.radians(58 - 104 * T(t))   # round the bow, to our side
    for f in range(secs * 30 + 2):
        t = f / 30; q = way(t); A.location = (4.9 * math.cos(q), 2.6 * math.sin(q) + .3, .02 + .03 * abs(math.sin(t * 5))); A.rotation_euler = (0, .10, q - math.pi / 2); u = STEP(t, secs * .45, secs * .9); B.location = (9.5 - 4.4 * u, 6.5 - 4.6 * u, .02 + .03 * abs(math.sin(t * 5.4)) * (0 < u < 1)); B.rotation_euler = (0, .10, math.radians(226))
        for o in (A, B): o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
    K.camera(secs, lambda t: (-6.6 + 1.0 * T(t), -7.8 + .7 * T(t), 1.9), lambda t: (.8, .8, 1.0), lens=31, fstop=0, shake=.06); done(exposure=.35, bounces=4)


def canvas_stiff():
    b = boat(True, name="caird"); b.location = (0, 2.4, .12); shingle(); grey(1.5); blow(1500); box = grain("box", (.40, .27, .14), (.22, .14, .07))
    for x, y, r in ((-.75, -.5, .1), (.85, -.35, -.2)): K.prim("cube", box, (.62, .42, .36), (0, 0, r), size=1, location=(x, y, .18))
    c = K.sheet("stiff", frosted(canvas_mat(), .53, .60, 2.4), 60, 40, lambda u, v: Vector(((u - .5) * 2.9, -.45 + (v - .5) * 1.5, .40 + .16 * abs(((u * 3.2 + v * .7) % 1) - .5) + .10 * abs(((v * 2.3 - u * .4) % 1) - .5) - .32 * max(0, abs(u - .5) - .36) * 2.2 + .02 * K.noise.noise(Vector((u * 9, v * 9, 0)))))); s = c.modifiers.new("s", "SOLIDIFY"); s.thickness = .012
    K.camera(secs, lambda t: (-1.9 + .9 * T(t), -2.9, 1.35), lambda t: (.05, -.1, .52), lens=34, fstop=3.5); done(exposure=.35, bounces=4)


def spine():
    ghost = K.mat("ghost", (.66, .80, .92), .35, alpha=.085); b = boat(True, name="caird", gear=False, shell=False, skin=ghost)
    for o in b.children:
        if o.name.startswith(("rib", "Cube")) and o.data.materials: o.data.materials[0] = K.mat("ghost2", (.66, .80, .92), .5, alpha=.45)
    K.world((.022, .032, .046), 1.0); sun((math.radians(48), 0, math.radians(-35)), 4.2, (1, .95, .88), .1); K.prim("plane", K.mat("page", (.010, .015, .022), .95), size=400, location=(0, 0, -.35)); b.location.z = .05
    mast = K.prim("cylinder", grain("mast", (.86, .42, .10), (.62, .26, .05), (12, 12, .8), .5), None, (0, math.pi / 2, 0), b, radius=.075, depth=5.0, location=(0, 0, .20)); h = mast.location.copy(); K.move(mast, secs, lambda t: h + Vector((-7.6, 0, .9)) * (1 - STEP(t, .5, 3.6)))
    rope = K.mat("rope", (.62, .50, .32), .95)
    for i in range(7): o = K.prim("torus", rope, None, (0, math.pi / 2, 0), b, major_radius=.10, minor_radius=.018, location=(-2.1 + .7 * i, 0, .19)); fly(o, 3.9 + .35 * i, (0, 0, .5), .3)
    orbit(9.2, 1.7, -96, -66, (0, 0, .75), lens=36, h1=2.1, fstop=0); done(exposure=0.)


def deck_build():
    b = boat(True, name="caird", gear=False); b.location.z = .12; shingle(); grey(1.6); battens(b, lambda i: .3 + i * .18); deck(b, canvas_mat(), lambda t: STEP(t, 3.6, 7.0), .02)
    K.camera(secs, lambda t: (-6.4 + 1.2 * T(t), -3.4 + 1.2 * T(t), 4.7 + .3 * T(t)), lambda t: (.3, 0, 1.0), lens=34, fstop=0); done(exposure=.35, blur=False, bounces=4)


def light_deck():
    b = boat(True, name="caird", gear=False); b.location.z = .12; battens(b); m = canvas_mat(.55); deck(b, m, None, .02); shingle(); night(.7, .10); on = [K.light("POINT", (x, 0, .80), 1, (1, .62, .28), b, shadow_soft_size=.06) for x in (-1.1, .9)]
    for l in on:
        for f in range(secs * 30 + 2): t = f / 30; l.data.energy = .001 + 95 * STEP(t, 3.4, 4.6) * (1 + .10 * math.sin(t * 9) * math.sin(t * 5.3)); l.data.keyframe_insert("energy", frame=f)
    orbit(6.8, .95, -50, -112, (.1, 0, 1.1), lens=34, h1=3.0, r1=5.4, fstop=0); done(exposure=1.0, bounces=6)


# ---------- at sea ----------
def surf_roll():
    K.world((.42, .50, .60), .6); sun((math.radians(56), 0, math.radians(140)), 2.0, (.95, .97, 1), .2); sea, b = at_sea(.55, 80, 300, big_ridge(-7, 5.2, 2.5, .62, lambda t: .75 * STEP(t, 1.0, 2.0)), (.014, .034, .044)); roll = lambda t: 1.38 * STEP(t, .9, 1.9) - .55 * STEP(t, 2.7, 3.9); float_boat(sea, b, y=lambda t: -1.0 * STEP(t, 1, 2.2), roll=roll, sink=lambda t: .52 - .95 * STEP(t, .9, 1.9) + .5 * STEP(t, 2.7, 3.9), head=1.35)
    p = K.empty("fell"); figure(p, (0, 0, -1.0), legs=True); K.move(p, secs, lambda t: Vector((1.2 + 1.9 * max(0, t - 1.2), -.4 + .2 * t, 1.75 + 1.2 * max(0, t - 1.2) - 4.9 * max(0, t - 1.2) ** 2 if t < 2.05 else -2.5))); K.move(p, secs, lambda t: (0, 2.6 * max(0, t - 1.2), 0), "rotation_euler"); [appear(q, 1.15) for q in p.children_recursive if q.type != "EMPTY"]
    spray(900, (.8, 1.5), (-1.2, 0, 1.2), (2.4, 0, 3.6), (.6, 2.6, .3), .035); spray(260, (2.0, 2.15), (2.9, 0, .2), (0, 0, 3.2), (.25, .25, .1), .035, 9)
    K.camera(secs, sea.over(lambda t: (10.6 - .6 * T(t), -5.8, 5.0), 1.3), lambda t: (.4, -.3, 1.0), lens=33, fstop=0, shake=.10); done(exposure=.2, blur=False)


def open_day(p=2.2): K.world((.30, .40, .52), .6); sun((math.radians(60), 0, math.radians(130)), p, (.9, .95, 1), .15)
def sea_high(): open_day(); sea, b = at_sea(1.0, 150, 380); float_boat(sea, b); K.camera(secs, lambda t: (10 - 2 * T(t), -16, 56 - 9 * T(t)), lambda t: (2, 0, 0), lens=30, fstop=0); done(exposure=.2, blur=False)
def sea_down(): open_day(); sea, b = at_sea(1.0, 150, 380); float_boat(sea, b); K.camera(secs, sea.over(lambda t: (8 + 2.0 * E(t), -16 + 7.5 * E(t), 47 - 44.2 * E(t)), 1.3), lambda t: (1.6 * (1 - E(t)), 0, .4 + .6 * E(t)), lens=30, fstop=0); done(exposure=.2, blur=False)


def inside():
    b = boat(True, name="caird", gear=False); battens(b); deck(b, canvas_mat(.35), None, .02); K.world((.45, .58, .75), 1.2); sun((math.radians(35), 0, math.radians(60)), 5, (.85, .93, 1), .3); wet = K.mat("drop", (.75, .88, .95), .02, trans=.9, emit=.12); r = random.Random(11)
    for i in range(13):   # a dozen drips and one more; each starts later than the last
        s, w = r.uniform(-.25, .55), r.uniform(-.6, .6); top = deckpt(s, w, -.07); t0 = .25 + i * .42
        for q in range(3):
            o = K.prim("uv_sphere", wet, (.75, .75, 1.35), None, b, radius=.0065, location=top); per = r.uniform(.75, 1.1); ph = q * per / 3; K.move(o, secs, lambda t, top=top, t0=t0, per=per, ph=ph: top + Vector((0, 0, -4.9 * ((t - t0 - ph) % per) ** 2 * (t > t0 + ph)))); appear(o, t0 + ph)
    K.prim("plane", K.mat("bilge", (.01, .02, .025), .05, bump=.4, bump_scale=6, flow=1.2), (2.4, .62, 1), None, b, size=2, location=(0, 0, .30))
    for f in range(secs * 30 + 2): t = f / 30; b.rotation_euler = (.13 * math.sin(t * 1.7), .06 * math.sin(t * 1.25 + 1), 0); b.keyframe_insert("rotation_euler", frame=f)
    K.camera(secs, lambda t: (-2.0 + .35 * T(t), .10, .74), lambda t: (1.3, -.05, 1.12), lens=21, fstop=0, shake=.03); done(exposure=.9, lens_clear=0)


def iced(b, g):
    """Ice on the deck, the sides, the masts and the edge. g(t) = 0..1, how much."""
    ice = K.mat("ice", (.66, .80, .90), .16, bump=.5, bump_scale=5, trans=.35); n, mm = 60, 18
    base = [(deckpt(-.64 + 1.63 * i / n, j / mm * 2 - 1), .035 + .10 * abs(K.noise.noise(Vector((i * .19, j * .33, 2)))) + .05 * abs(K.noise.noise(Vector((i * .7, j * .9, 5))))) for i in range(n + 1) for j in range(mm + 1)]
    f = [(i * (mm + 1) + j, (i + 1) * (mm + 1) + j, (i + 1) * (mm + 1) + j + 1, i * (mm + 1) + j + 1) for i in range(n) for j in range(mm)]; P = lambda t: [(p.x, p.y * (1 + .05 * g(t)), p.z - .012 + 1.6 * h * g(t)) for p, h in base]; o = K.obj("deckice", P(secs), f, ice, True, b); live(o, P)
    for sd in (1, -1):
        sb = [(point(-.98 + 1.96 * i / n, .45 + .55 * min(1, j / 6), RAISE * max(0, j - 6) / 4), .03 + .10 * abs(K.noise.noise(Vector((i * .25, j * .5, 8 + sd))))) for i in range(n + 1) for j in range(11)]; Q = lambda t, sb=sb, sd=sd: [(p.x, sd * (p.y - .03 + (.03 + 1.5 * h) * g(t)), p.z) for p, h in sb]; o = K.obj("sideice", Q(secs), [(i * 11 + j, (i + 1) * 11 + j, (i + 1) * 11 + j + 1, i * 11 + j + 1) for i in range(n) for j in range(10)], ice, True, b); live(o, Q)
    r = random.Random(6)
    for i in range(54):   # icicles along the edge and the ropes
        s = r.uniform(-.85, .9); sd = r.choice((1, -1)); p = point(s, 1, RAISE); l = r.uniform(.12, .42); o = K.prim("cone", ice, None, (math.pi, 0, 0), b, radius1=.026, radius2=.002, depth=1, location=(p.x, sd * (p.y + .07), p.z)); t0 = r.uniform(.05, .6)
        for f_ in range(0, secs * 30 + 2, 3): q = max(.004, min(1, (g(f_ / 30) - t0) / .4)) * l; o.scale = (1, 1, q); o.location.z = p.z - q / 2; o.keyframe_insert("scale", frame=f_); o.keyframe_insert("location", frame=f_)
    for x, h in ((1.1, 3.1), (-1.75, 2.0)):
        o = K.prim("cylinder", ice, None, None, b, radius=.13, depth=h * .8, location=(x, 0, 1.2 + h * .45))
        for f_ in range(0, secs * 30 + 2, 3): q = .30 + .75 * g(f_ / 30); o.scale = (q, q, 1); o.keyframe_insert("scale", frame=f_)


def ice_grow():
    K.world((.42, .52, .64), .7); sun((math.radians(62), 0, math.radians(125)), 2.0, (.92, .96, 1), .2); sea, b = at_sea(.72, 110, 320); g = lambda t: STEP(t, .4, secs - 1.5); iced(b, g); float_boat(sea, b, sink=lambda t: .52 + .30 * g(t), ease=.55)
    orbit(9.0, 3.0, -58, -30, (.1, 0, 1.0), lens=34, h1=2.4, r1=8.4, fstop=0, shake=.05); done(exposure=.15, blur=False)


def ice_deck():
    K.world((.42, .52, .64), .7); sun((math.radians(68), 0, math.radians(150)), 2.6, (1, .96, .9), .1); sea, b = at_sea(.30, 110, 320); iced(b, lambda t: 1.)
    b.location.z = -.72; b.rotation_euler = (0, 0, .12); K.camera(secs, lambda t: (-1.5 + .5 * T(t), -.75, 1.25), lambda t: (1.6, .1, .45), lens=26, fstop=2.8, focus=lambda t: (.4, -.2, .65), shake=.05); done(exposure=.1, blur=False)


def night_far(): night(1.0, .07); sea, b = at_sea(1.0, 190, 400, color=(.004, .009, .014)); moonlit(b, .75); float_boat(sea, b); K.camera(secs, sea.over(lambda t: (20 - 2 * T(t), -23 + 2 * T(t), 11.)), lambda t: (0, 0, 2.6), lens=38, fstop=0, shake=.08); done(exposure=1.5, blur=False)


def wave_lift():
    """The top of the wave reaches the boat at 5.6 s."""
    night(1.7, .16); rd = big_ridge(-31, 5.6, 9.5, .74, lambda t: .62 * STEP(t, 6.0, 9.4)); sea, b = at_sea(1.0, 130, 380, rd, (.005, .012, .018)); moonlit(b, .75); go = lambda t: 11. * STEP(t, 5.0, 8.2); under = lambda t: 1.9 * STEP(t, 6.4, 7.6)
    float_boat(sea, b, x=go, sink=lambda t: .52 + under(t), roll=lambda t: .45 * STEP(t, 5.2, 6.4) - .2 * STEP(t, 7, 9), pitch=lambda t: .28 * STEP(t, 5.2, 6.6) - .2 * STEP(t, 7, 9)); spray(3600, (5.2, 7.4), (3.5, 0, 8.6), (6.5, 0, 1.6), (1.8, 7, .8), .07); spray(1500, (6.6, 8.4), (8.5, 0, 3.0), (4.0, 0, 4.4), (2.0, 3.5, .5), .06, 8)
    K.camera(secs, sea.over(lambda t: (19 + .55 * go(t) - 1.5 * T(t), -15, 6.4 + 1.4 * STEP(t, 2, 5.6)), 2.2), lambda t: (-3 * (1 - STEP(t, 1, 5)) + .8 * go(t), 0, 3.0 + 4.0 * STEP(t, 2.4, 5.4) - 4.6 * STEP(t, 6, 8)), lens=31, fstop=0, shake=.16); done(exposure=1.25, blur=False)


def up_again(t0):
    """Black water, then a mast, then the whole boat. The two scenes are one movement: `lives` goes on where `after` stops."""
    night(1.7, .16); sea, b = at_sea(1.0, 110, 340, color=(.005, .012, .018)); moonlit(b, .75); z = lambda t: 4.6 - 2.5 * STEP(t + t0, 2.6, 6.4) - 1.58 * STEP(t + t0, 7.0, 8.6); float_boat(sea, b, sink=z, roll=lambda t: .42 * math.cos((t + t0) * 1.1) * (1 - .6 * STEP(t + t0, 7, 9.5)), ease=.7)
    if t0 > 5: spray(1500, (0., 1.7), (0, 0, 1.6), (0, 0, 1.5), (2.4, 1.0, .3), .035)
    K.camera(secs, sea.over(lambda t: (11.5 - .16 * (t + t0), -9.5 + .12 * (t + t0), 3.2), 1.5), lambda t: (0, 0, 1.3), lens=31, fstop=0, shake=.12); done(exposure=1.2, blur=False)


def after(): up_again(2.2)
def lives(): up_again(8.0)


def above():
    K.world((.55, .66, .82), .7); sun((math.radians(58), 0, math.radians(125)), 3.4, (1, .84, .62), .06); sea, b = at_sea(.42, 90, 320, color=(.010, .034, .046), sparkle=True); r = random.Random(12); pm = [grain(f"patch{i}", c, tuple(v * .6 for v in c), (12, 12, 12)) for i, c in enumerate(((.31, .27, .20), (.44, .40, .32), (.26, .23, .17)))]; st = K.mat("thread", (.08, .06, .04), .9)
    for i in range(11):
        s, w, q = r.uniform(-.5, .75), r.uniform(-.55, .55), r.uniform(.10, .22); o = K.sheet("patch", pm[i % 3], 6, 6, lambda u, v: deckpt(s + (u - .5) * q * .9, w + (v - .5) * q * 1.6 / max(.4, beam(s)), .012), b)
        for k in range(28): u = (k // 2 + .5) / 14; K.prim("cube", st, (.006, .028, .004), (0, 0, .35), b, size=1, location=deckpt(s + (u - .5) * q * .9, w + (k % 2 - .5) * q * 1.6 / max(.4, beam(s)), .015))
    float_boat(sea, b, ease=.5); K.camera(secs, lambda t: (.02, 0, 15 - 5.2 * E(t)), lambda t: (0, 0, 0), lens=34, fstop=0, roll=lambda t: 1.92 - .30 * T(t)); done(exposure=-.05, blur=False)


globals()[shot]()
