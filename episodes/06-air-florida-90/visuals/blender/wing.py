"""The wing in the snow. Shots: flakes (t03), tide (t04, the counter runs in Remotion), window (t06), exhaust (t07).
exhaust: the report says the heat of the jet ahead MAY have melted snow that froze again (keep "may" on screen). The other jet is plain, engines at the tail.
Wing: span +x, leading edge +y. Snow depth is exaggerated. Tag "Model, not to scale".
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"flakes": 5.0, "tide": 7.8, "window": 7.2, "exhaust": 7.8}
a = args(SHOTS); secs = SHOTS[a.shot]; s = a.shot; reset()
METAL = mat("wingmetal", (.13, .15, .18), .30, .75, bump=.05, bump_scale=2); LINE = mat("seam", (.03, .035, .04), .5); SNOW = mat("snow", (.88, .92, .97), .85, bump=.5, bump_scale=14); FLAKE = mat("flake", (.92, .96, 1), .7, emit=.25)
ICE = mat("ice", (.72, .84, .93), .07, bump=.4, bump_scale=6, alpha=.9); GROUND = mat("ground", (.75, .80, .87), .9, bump=.5, bump_scale=.3); SKIN = mat("skin", (.78, .80, .83), .35, .1); DARK = mat("dark", (.012, .014, .018), .4); NAV = mat("nav", (.1, 1, .35), emit=20)
SPAN = 13.5
def xy(u, v): c = 5.2 * (1 - .66 * u); return u * SPAN, 2.4 - 4.3 * u - (1 - v) * c          # v = 1 is the leading edge
def crown(v): w = 1 - v; return .62 * (math.sqrt(max(0, w)) * 1.48 - .63 * w - 1.76 * w * w + 1.42 * w ** 3 - .51 * w ** 4)   # aerofoil thickness
def top(u, v, h=0.): x, y = xy(u, v); return (x, y, crown(v) * (1 - .55 * u) + .55 * u + h)
sheet("wing", METAL, 90, 60, lambda u, v: top(u, 1 - (1 - v) ** 1.7)); sheet("under", METAL, 40, 20, lambda u, v: (*xy(u, v), -crown(v) * .45 * (1 - .55 * u) + .55 * u))
for v in (.16, .80): line("seam", [top(k / 20, v, .001) for k in range(21)], .006, LINE)
for u in (.15, .33, .52, .72): line("seam", [top(u, k / 20, .001) for k in range(1, 20)], .005, LINE)
prim("uv_sphere", NAV, radius=.07, location=top(1, .8, .05))
obj("ground", [(-300, -300, -2.6), (300, -300, -2.6), (300, 300, -2.6), (-300, 300, -2.6)], [(0, 1, 2, 3)], GROUND)

fbm = lambda x, y, z=0.: .60 * noise.noise(Vector((x * .55, y * .55, z))) + .28 * noise.noise(Vector((x * 1.7, y * 1.7, z + 5))) + .12 * noise.noise(Vector((x * 5, y * 5, z + 9)))
def blanket(depth=.05):
    """A bumpy snow sheet. Moved up through the wing it appears in patches, then joins up."""
    def f(u, v): v = 1 - (1 - v) ** 1.5; x, y = xy(u, v); return top(u, v, depth * 1.5 * fbm(x, y))
    return sheet("blanket", SNOW, 420, 150, f)

wind = dict(wind=(.45, -.3, -1), speed=2.4); box = ((-6, 16), (-9, 14), (-2.4, 8)); fl = 5000
if s == "flakes":
    def star():
        V, F = [], []
        for q in range(6):
            t = q * math.pi / 3; d = Vector((math.cos(t), math.sin(t), 0)); n = Vector((-d.y, d.x, 0)); k = len(V); V += [n * .09, d - n * .02, d + n * .06, -n * .09 + d * .1]; F.append((k, k + 3, k + 1, k + 2))
            for r in (.45, .7):
                for g in (1, -1): b = d * r; e = b + (d * .5 + n * g * .85) * .30; k = len(V); V += [b, b + d * .07, e + d * .03, e]; F.append((k, k + 1, k + 2, k + 3))
        return V, F
    base = obj("star", *star(), FLAKE); base.hide_render = True
    for i in range(2400):
        u, v = random.uniform(.12, .27), random.uniform(.40, .97); t0 = random.uniform(-.6, secs) if i > 90 else -1; o = link(bpy.data.objects.new("f", base.data)); r = random.uniform(.007, .019); o.scale = (r,) * 3; e = Vector(top(u, v, .004)); f1 = int(t0 * FPS)
        tilt = (random.gauss(0, .3), random.gauss(0, .3), random.uniform(0, 6)); o.rotation_euler = tilt; o.location = e
        if t0 > 0:
            o.keyframe_insert("location", frame=f1); o.keyframe_insert("rotation_euler", frame=f1); o.location = e + Vector((-.35, .22, 1.1)); o.rotation_euler = [q + random.uniform(-3, 3) for q in tilt]; o.keyframe_insert("location", frame=f1 - 30); o.keyframe_insert("rotation_euler", frame=f1 - 30); linear(o)
    c = Vector(top(.20, .62)); cam = lambda t: c + Vector((-.62 + .05 * t, -.80 + .05 * t, .34 - .012 * t)); tgt = lambda t: c + Vector((.06, .05, .0)); lens = 40; fstop = 2.0; focus = lambda t: c; fl = 0
elif s == "tide":
    b = blanket(); move(b, secs, lambda t: (0, 0, -.075 + .135 * min(1, t / (secs - .8))))
    cam = lambda t: (-.6 + .22 * t, -5.4 + .06 * t, 1.25 - .02 * t); tgt = lambda t: (8.0, -1.2, .25); lens = 28; fstop = 4; focus = lambda t: (4, -.6, .4)
elif s == "window":
    b = blanket(); b.location.z = .062; sheet("body", SKIN, 60, 40, lambda u, v: (-1.6 + 1.75 * math.cos(math.radians(-80 + 160 * v)), -14 + 26 * u, .75 + 1.9 * math.sin(math.radians(-80 + 160 * v))))
    cam = lambda t: (1.05 + .02 * t, 9.4 - .05 * t, 2.35); tgt = lambda t: (5.8, 0, .25); lens = 30; fstop = 5.6; focus = lambda t: (6, 0, .4); fl = 7000
else:
    b = blanket(); move(b, secs, lambda t: (0, 0, .055 - .15 * step(t, 1.6, 4.0)))
    def ridge(u, v): v2 = .70 + .295 * v; x, y = xy(u, v2); n = abs(noise.noise(Vector((x * .5, y * 5.5, 2)))) + .5 * noise.noise(Vector((x * 3, y * 9, 4))); return top(u, v2, .12 * n * math.sin(math.pi * min(1, v * 1.02)) - .02)
    rd = sheet("ridges", ICE, 420, 90, ridge); move(rd, secs, lambda t: (0, 0, -.10 + .10 * step(t, 4.2, 6.6)))
    wet = METAL.node_tree.nodes["Principled BSDF"].inputs["Roughness"]
    for f, v in ((0, .30), (int(1.8 * FPS), .30), (int(3.2 * FPS), .04), (int(5.0 * FPS), .04), (int(6.4 * FPS), .28)): wet.default_value = v; wet.keyframe_insert("default_value", frame=f)
    j = airliner(SKIN, METAL, DARK, rear=True); j.location = (3.5, 27, -2.6)
    heat = mat("heat", (1, 1, 1), 0., bump=.5, bump_scale=.9, flow=2.2, trans=1.); heat.node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value = 1.035
    for k in range(3): prim("cube", heat, (90, .02, 40), None, size=1, location=(4, 5.5 + 2.4 * k, 1.6))   # rippling warm air: three thin sheets that bend the view
    light("POINT", (3.5, 10.6, .2), 320, (1, .62, .32), shadow_soft_size=1.2)
    cam = lambda t: path([(1.5, (6.6, -4.2, 2.1)), (5.8, (5.9, -1.9, 1.35))], t); tgt = lambda t: path([(1.5, (3.6, 8, .4)), (5.8, (3.7, 1.7, .35))], t); lens = 28; fstop = 4; focus = lambda t: path([(1.5, (3.6, 12, .5)), (5, (4.2, .4, .4))], t); fl = 3500

if fl: snow(FLAKE, box, fl, secs, avoid=[(Vector(cam(secs * i / 4)), 1.6) for i in range(5)], **wind)
world((.30, .38, .48), .55, .011 if s != "flakes" else 0, ((0, 20, 10), (160, 160, 30))); su = light("SUN", (0, 0, 50), 1.3, (.80, .88, 1), angle=.4); su.rotation_euler = (1.0, .5, .4)
if s == "flakes": light("AREA", (3.5, 2.5, 1.8), 45, (.75, .86, 1), size=1.5); aim(bpy.data.objects["AREA"], c)
co = camera(secs, cam, tgt, lens, fstop, focus, .015)
if s == "window":        # the inside of the cockpit side window, fixed to the camera
    FR = mat("frame", (.035, .04, .045), .6, bump=.2, bump_scale=20); n = 64; V = []
    for k in range(n):
        t = 2 * math.pi * k / n; c, q = math.cos(t), math.sin(t); f = (abs(c) ** 5 + abs(q) ** 5) ** (-1 / 5); V += [(.46 * f * c + .05 * f * q, .24 * f * q, -1), (.52 * f * c + .05 * f * q, .30 * f * q, -.90), (3 * c, 3 * q, -.88)]
    obj("frame", V, [q for k in range(n) for q in ((3 * k, 3 * ((k + 1) % n), 3 * ((k + 1) % n) + 1, 3 * k + 1), (3 * k + 1, 3 * ((k + 1) % n) + 1, 3 * ((k + 1) % n) + 2, 3 * k + 2))], FR, True, co); light("POINT", (-.3, -.5, -.35), .8, (1, .75, .5), co)
finish(a, secs, exposure=.1 if s != "flakes" else .3, bounces=14 if s == "exhaust" else 5, lens_clear=1.3 if s != "flakes" else 0, inside=1.15 if s == "window" else 0)
