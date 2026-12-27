"""Two small things that mattered. Shots: switch (t11, one switch standing at OFF while frost creeps in), probe (g02, into the engine's mouth to a thin tube; ice closes it).
Simplified: the real panel has one switch for each engine. S1 pp.29, 47-48, 80, 107. Tag "Model, not to scale".
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

SHOTS = {"switch": 4.0, "probe": 9.6}
a = args(SHOTS); secs = SHOTS[a.shot]; s = a.shot; reset()
FROST = mat("frost", (.80, .90, 1), .45, bump=.8, bump_scale=9, emit=.03)
fbm = lambda x, y, z=0.: .55 * noise.noise(Vector((x, y, z))) + .28 * noise.noise(Vector((x * 2.7, y * 2.7, z))) + .17 * noise.noise(Vector((x * 7, y * 7, z)))

if s == "switch":
    PANEL = mat("panel", (.070, .085, .092), .5, .25, bump=.12, bump_scale=40); INK = mat("ink", (.93, .95, .92), .6, emit=.5); CH = mat("chrome", (.75, .78, .80), .16, 1.); BLK = mat("blk", (.01, .011, .013), .4); AMB = mat("amber", (1, .52, .10), .5, emit=1.4)
    p = prim("cube", PANEL, (7, 5, .3), size=1, location=(0, 0, -.15))
    for sx in (-1.55, 1.55):
        for sy in (-.98, .98): prim("cylinder", CH, radius=.085, depth=.05, location=(sx, sy, .01)); prim("cube", BLK, (.13, .022, .02), (0, 0, sx * 2 + sy), size=1, location=(sx, sy, .035))
    def text(b, x, y, z, m, sp=1.1): c = bpy.data.curves.new("t", "FONT"); c.body = b; c.size = z; c.align_x = "CENTER"; c.align_y = "CENTER"; c.space_character = sp; c.extrude = .003; c.offset = .004; c.materials.append(m); o = link(bpy.data.objects.new("t", c)); o.location = (x, y, .006)
    text("ENGINE ANTI-ICE", 0, .98, .17, INK); text("ON", 0, .62, .17, INK); text("OFF", 0, -.70, .27, AMB)
    for y in (.80,): prim("cube", INK, (2.1, .010, .004), size=1, location=(0, y, .003))
    prim("cylinder", CH, radius=.25, depth=.07, vertices=6, location=(0, 0, .035)); prim("cylinder", CH, radius=.17, depth=.17, location=(0, 0, .08)); prim("uv_sphere", BLK, radius=.13, location=(0, 0, .15))
    lv = empty("lever"); lv.location = (0, 0, .14); lv.rotation_euler = (math.radians(27), 0, 0); prim("cone", CH, None, None, lv, radius1=.060, radius2=.095, depth=.62, location=(0, 0, .31)); prim("uv_sphere", CH, (1, 1, .8), parent=lv, radius=.108, location=(0, 0, .63))
    # frost: a rough sheet, highest at the edges, that rises through the panel. It never covers the word.
    def f(u, v): x, y = -3 + 6 * u, -1.9 + 3.8 * v; e = max(abs(x) / 2.0, abs(y) / 1.35); return (x, y, .30 * (e - 1) + .11 * fbm(x * 1.6, y * 1.6) + .02 * abs(noise.noise(Vector((x * 11, y * 11, 1)))))
    fr = sheet("frost", FROST, 420, 270, f); move(fr, secs, lambda t: (0, 0, -.11 + .155 * step(t, .3, 3.9)))
    light("AREA", (-2.2, 2.4, 2.8), 70, (.70, .83, 1), size=1.3); aim(bpy.data.objects["AREA"], (0, 0, 0)); light("POINT", (1.8, -1.5, 1.1), 10, (1, .62, .32)); world((.05, .07, .10), .3)
    camera(secs, lambda t: (-.62 + .08 * t, -1.75 + .06 * t, 3.35 - .08 * t), lambda t: (0, .10, .1), 35, 2.8, lambda t: (0, -.35, .15)); finish(a, secs, exposure=.45)
else:
    COWL = mat("cowl", (.60, .63, .66), .22, .85); DUCT = mat("duct", (.18, .20, .22), .4, .6); FAN = mat("fan", (.30, .33, .36), .28, .9); CONE = mat("cone", (.10, .115, .13), .38, .4); TUBE = mat("tube", (.80, .72, .55), .20, 1.); HOLE = mat("hole", (.001, .001, .001), 1.); ICE = mat("ice", (.74, .87, .97), .10, bump=.18, bump_scale=7, emit=.05); SN = mat("fl", (.9, .95, 1), .9, emit=.3)
    def lathe(name, prof, m, n=96): return sheet(name, m, n, len(prof) - 1, lambda u, v: (prof[round(v * (len(prof) - 1))][0] * math.cos(2 * math.pi * u), prof[round(v * (len(prof) - 1))][1], prof[round(v * (len(prof) - 1))][0] * math.sin(2 * math.pi * u)))
    # engine axis along y, mouth towards -y; radius of the mouth 1.0
    lathe("lip", [(1.22, 2.4), (1.24, .8), (1.20, .1), (1.13, -.10), (1.06, -.15), (1.0, -.08), (.98, .1), (.97, .6), (1.0, 1.9)], COWL); lathe("duct", [(.965, .5), (.99, 1.9), (.99, 2.6), (.01, 2.7)], DUCT)
    lathe("spin", [(.0001, .62), (.05, .63), (.11, .67), (.18, .76), (.24, .92), (.29, 1.2), (.31, 1.6), (.31, 2.2)], CONE)
    fan = empty("fan"); fan.location = (0, 1.55, 0)
    for k in range(27):
        t = 2 * math.pi * k / 27; c, q = math.cos(t), math.sin(t); V = []
        for i in range(7): r = .30 + .68 * i / 6; tw = .35 + .75 * i / 6; w = .055 + .03 * i / 6; V += [(r * c - q * w * z * math.sin(tw), w * z * math.cos(tw) * 1.6, r * q + c * w * z * math.sin(tw)) for z in (-1, 1)]
        obj("blade", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(6)], FAN, True, fan)
    move(fan, secs, lambda t: (0, 2.2 * t, 0), "rotation_euler")
    # the probe: a thin tube standing out of the nose of the engine, its open end facing the wind
    prim("cylinder", TUBE, None, (math.pi / 2, 0, 0), radius=.030, depth=.34, location=(0, .47, 0)); prim("cone", CONE, None, (math.pi / 2, 0, 0), radius1=.065, radius2=.034, depth=.10, location=(0, .59, 0)); prim("torus", TUBE, None, (math.pi / 2, 0, 0), major_radius=.0245, minor_radius=.0068, location=(0, .30, 0)); prim("cylinder", HOLE, None, (math.pi / 2, 0, 0), radius=.0205, depth=.002, location=(0, .2985, 0))
    # ice: rough grains that grow around the rim and close over the hole between 4.0 s and 7.6 s
    seedm = bpy.data.meshes.new("g"); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); g0 = bpy.context.object
    for v in g0.data.vertices: v.co *= 1 + .28 * noise.noise(v.co * 1.7)
    for p in g0.data.polygons: p.use_smooth = True
    g0.data.materials.append(ICE); g0.hide_render = True
    for i in range(230):
        t = random.uniform(0, 6.283); inner = random.random() < .45; r = random.uniform(.0, .021) if inner else random.uniform(.022, .034); y = random.uniform(.293, .300) if inner else random.uniform(.292, .40); o = link(bpy.data.objects.new("gr", g0.data)); o.location = (r * math.cos(t), y, r * math.sin(t)); o.rotation_euler = [random.uniform(0, 6) for _ in range(3)]; big = random.uniform(.0045, .0135)
        t0 = (3.0 + 2.2 * random.random()) if not inner else 4.6 + 2.6 * (1 - r / .021) + random.uniform(-.2, .2)
        for f, k in ((0, .0001), (int(t0 * FPS), .0001), (int((t0 + 1.0) * FPS), big)): o.scale = (k, k * .8, k); o.keyframe_insert("scale", frame=f)
    light("AREA", (-2.4, -3.0, 2.6), 160, (.74, .86, 1), size=1.6); aim(bpy.data.objects["AREA"], (0, .6, 0)); light("POINT", (.35, -.25, .25), 1.6, (1, .80, .60), shadow_soft_size=.05); light("POINT", (.5, 1.1, -.4), 14, (.5, .72, 1)); world((.20, .27, .36), .45)
    L = [(0, (1.15, -3.3, .45)), (3.6, (.10, -.02, .055)), (9.4, (.062, .125, .036))]; T = [(0, (0, .8, 0)), (3.6, (0, .32, 0)), (9.4, (0, .30, 0))]
    snow(SN, ((-2, 2), (-3.4, -.4), (-1.6, 1.8)), 500, secs, wind=(0, 1, -.15), speed=.5, avoid=[(Vector((1.15, -3.3, .45)), .9)])
    camera(secs, lambda t: path(L, t), lambda t: path(T, t), 35, 5.6, lambda t: path([(0, (0, .5, 0)), (3.4, (0, .30, 0))], t)); finish(a, secs, exposure=.35, lens_clear=0)
