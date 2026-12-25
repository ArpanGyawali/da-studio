"""The river: one 3D model scene for episode 06. Six warm lights are the six people; a light on the bank is a person who got out.
A drawn model, never shown as real footage. Positions are a sketch: no source records an exact layout (tag "Model, not to scale").
  blender -b --factory-startup -P river.py -- OUT.png --view hero|top|low --state 6 [--w 960] [--samples 48] [--threads 8]
Units are metres. Plain grey wreck: no airline colours, letters or logos.
"""
import argparse, math, random, sys
import bpy
from mathutils import Vector, noise

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("--view", default="hero"); ap.add_argument("--w", type=int, default=960)
ap.add_argument("--samples", type=int, default=48); ap.add_argument("--threads", type=int, default=8)
ap.add_argument("--out-count", type=int, default=0, help="how many lights are already on the bank")
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
random.seed(90)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection


def mat(name, color, rough=0.6, metal=0.0, emit=0.0, bump=None, bump_scale=1.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; b = n.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = emit
    if bump:
        t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = bump_scale; t.inputs["Detail"].default_value = 6
        g = n.nodes.new("ShaderNodeTexCoord"); u = n.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = 0.25
        n.links.new(g.outputs["Object"], t.inputs["Vector"]); n.links.new(t.outputs["Fac"], u.inputs["Height"]); n.links.new(u.outputs["Normal"], b.inputs["Normal"])
    return m


def obj(name, verts, faces, m, smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); o.data.materials.append(m); C.objects.link(o); return o


def prim(op, m, **k):
    op(**k); o = bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return o


def line(name, pts, r, m):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; s = cu.splines.new("NURBS"); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_endpoint_u = True; s.order_u = 3; o = bpy.data.objects.new(name, cu); cu.materials.append(m); C.objects.link(o); return o


ICE = mat("ice", (0.80, 0.88, 0.95), 0.55, bump=0.5, bump_scale=0.9); EDGE = mat("snow", (0.9, 0.93, 0.97), 0.9, bump=0.7, bump_scale=0.35)
WATER = mat("water", (0.004, 0.012, 0.022), 0.08, bump=0.12, bump_scale=0.8); HULL = mat("hull", (0.42, 0.46, 0.50), 0.38, 0.55, bump=0.08, bump_scale=3)
DARK = mat("dark", (0.02, 0.025, 0.03), 0.5); BODY = mat("heli", (0.10, 0.13, 0.17), 0.3, 0.3); CONC = mat("concrete", (0.30, 0.32, 0.34), 0.9, bump=0.3)
WARM = mat("warm", (1.0, 0.45, 0.12), emit=40); ROPE = mat("rope", (0.95, 0.80, 0.55), 0.8, emit=0.6); RING = mat("ring", (1.0, 0.28, 0.05), 0.6, emit=1.2)
FLAKE = mat("flake", (0.9, 0.95, 1.0), 0.9, emit=0.35); LAMP = mat("lamp", (1.0, 0.75, 0.45), emit=18); BLUR = mat("rotor", (0.03, 0.035, 0.04), 0.5, alpha=0.16)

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
    prim(bpy.ops.mesh.primitive_cube_add, CONC, size=1, location=(-70 + k * 22, 78, 4)).scale = (3, 9, 10)
    prim(bpy.ops.mesh.primitive_uv_sphere_add, LAMP, radius=.32, location=(-60 + k * 22, 73, 16.5)); prim(bpy.ops.mesh.primitive_cylinder_add, CONC, radius=.12, depth=6, location=(-60 + k * 22, 73, 13.4))
prim(bpy.ops.mesh.primitive_cube_add, CONC, size=1, location=(18, 78, 9.6)).scale = (230, 13, 1.6)
prim(bpy.ops.mesh.primitive_cube_add, EDGE, size=1, location=(18, 71.8, 10.9)).scale = (230, .5, 1.0)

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

# six people as six lights
spots = [(.3, .4, .75), (-3.4, -1.0, .28), (-1.6, -3.6, .28), (2.2, -3.0, .28), (5.6, -2.7, .28), (-5.6, 2.2, .28)]   # the first is the man in the wreckage
bank = [(-36.5, 3 + 2.2 * k, 2.7) for k in range(5)]
for k, p in enumerate(spots):
    if 1 <= k <= a.out_count: p = bank[k - 1]
    prim(bpy.ops.mesh.primitive_uv_sphere_add, WARM, radius=.17, location=p)
    L = bpy.data.lights.new("p", "POINT"); L.energy = 60; L.color = (1, .5, .2); L.shadow_soft_size = .25; o = bpy.data.objects.new("p", L); o.location = (p[0], p[1], p[2] + .45); C.objects.link(o)

# the helicopter, seen small: body, boom, skids, rotor blur, one searchlight, the rope and the ring
H = Vector((-3.6, -1.0, 12.6)); hub = bpy.data.objects.new("hub", None); C.objects.link(hub)
def hp(op, m, scale=None, rot=None, **k):
    o = prim(op, m, **k); o.scale = scale or o.scale; o.rotation_euler = rot or o.rotation_euler; o.parent = hub; return o
sp, cy, cu = bpy.ops.mesh.primitive_uv_sphere_add, bpy.ops.mesh.primitive_cylinder_add, bpy.ops.mesh.primitive_cube_add
hp(sp, BODY, (2.5, .82, .95), radius=1, location=(0, 0, 0)); hp(sp, DARK, (1.15, .78, .72), radius=1, location=(1.42, 0, .1)); hp(sp, BODY, (1.35, .5, .42), radius=1, location=(-.5, 0, .95))
hp(bpy.ops.mesh.primitive_cone_add, BODY, None, (0, -math.pi / 2, 0), radius1=.42, radius2=.13, depth=5.2, location=(-4.4, 0, .35))
hp(cu, BODY, (.75, .07, 1.7), (0, .45, 0), size=1, location=(-7.0, 0, .75)); hp(cu, BODY, (.6, 1.9, .06), size=1, location=(-5.4, 0, .4))
hp(cy, BLUR, None, radius=5.6, depth=.03, location=(-.2, 0, 1.62)); hp(cy, DARK, None, radius=.08, depth=.7, location=(-.2, 0, 1.35))
for t in (.5, .5 + math.pi): hp(cu, DARK, (5.5, .2, .04), (0, 0, t), size=1, location=(-.2 + 2.75 * math.cos(t), 2.75 * math.sin(t), 1.66))
for sg in (1, -1):
    hp(cy, DARK, None, (0, math.pi / 2, 0), radius=.06, depth=4.2, location=(.1, sg * 1.05, -1.55))
    for x in (-.9, 1.0): hp(cy, DARK, None, (sg * .28, 0, 0), radius=.045, depth=1.0, location=(x, sg * .92, -1.1))
hub.location = H; hub.rotation_euler = (.06, .10, .5)
ringp = Vector((spots[0][0] - .5, spots[0][1] - .5, 1.3))
line("rope", [tuple(H + Vector((.2, .9, -.7))), (H.x + .4, H.y + .9, 9.5), (-1.4, .9, 5), tuple(ringp + Vector((0, 0, .45)))], .035, ROPE)
prim(bpy.ops.mesh.primitive_torus_add, RING, major_radius=.40, minor_radius=.10, location=ringp, rotation=(1.0, .3, 0))
sl = bpy.data.lights.new("search", "SPOT"); sl.energy = 15000; sl.spot_size = .62; sl.spot_blend = .5; sl.color = (.86, .93, 1); so = bpy.data.objects.new("search", sl); so.location = H + Vector((.6, 0, -1.1))
so.rotation_euler = (Vector((.4, .6, 0)) - so.location).to_track_quat("-Z", "Y").to_euler(); C.objects.link(so)

# falling snow: many small flakes, streaked by the wash near the helicopter
fv, ff = [], []
for _ in range(5200):
    p = Vector((random.uniform(-45, 45), random.uniform(-38, 60), random.uniform(.5, 26)))
    if (p - Vector((13.5, -25, 3.6))).length < 9 or (p - Vector((-5.5, -9.5, .75))).length < 5: continue
    s = random.uniform(.018, .05); st = Vector((.5, -.25, -1)).normalized() * s * random.uniform(1.5, 5); n0 = len(fv)
    fv += [tuple(p + st), tuple(p + Vector((s, 0, 0))), tuple(p + Vector((0, s, 0))), tuple(p + Vector((-s, -s, 0))), tuple(p - st)]
    ff += [(n0, n0 + 1, n0 + 2), (n0, n0 + 2, n0 + 3), (n0, n0 + 3, n0 + 1), (n0 + 4, n0 + 2, n0 + 1), (n0 + 4, n0 + 3, n0 + 2), (n0 + 4, n0 + 1, n0 + 3)]
obj("snowfall", fv, ff, FLAKE)

# dusk light and thin haze
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.075, .13, .22, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .75
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = .9; sun.angle = .2; sun.color = (.62, .76, 1); su = bpy.data.objects.new("sun", sun); su.rotation_euler = (1.05, .15, -.7); C.objects.link(su)
hz = bpy.data.materials.new("haze"); hz.use_nodes = True; hz.node_tree.nodes.clear(); vo = hz.node_tree.nodes.new("ShaderNodeVolumeScatter"); vo.inputs["Density"].default_value = .0075; vo.inputs["Color"].default_value = (.8, .88, 1, 1)
mo = hz.node_tree.nodes.new("ShaderNodeOutputMaterial"); hz.node_tree.links.new(vo.outputs[0], mo.inputs["Volume"]); prim(cu, hz, size=1, location=(0, 20, 24)).scale = (260, 240, 60)

VIEW = {"hero": ((8.5, -24, 3.0), (.2, 2, 6.0), 28), "top": ((-9, -6, 52), (-9, 1.5, 0), 32), "low": ((-5.5, -9.5, .75), (.6, 1.8, 2.2), 26)}
loc, tgt, lens = VIEW[a.view]
cam = bpy.data.cameras.new("cam"); cam.lens = lens; cam.dof.use_dof = a.view != "top"; cam.dof.focus_distance = (Vector(tgt) - Vector(loc)).length; cam.dof.aperture_fstop = 1.4 if a.view == "low" else 2.8
co = bpy.data.objects.new("cam", cam); co.location = loc; co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); C.objects.link(co); S.camera = co
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = a.samples; S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.cycles.volume_bounces = 0
S.render.threads_mode = "FIXED"; S.render.threads = a.threads; S.render.resolution_x = a.w; S.render.resolution_y = a.w * 9 // 16
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .25
S.render.image_settings.file_format = "PNG"; S.render.filepath = a.out
bpy.ops.render.render(write_still=True)
print("DONE", a.out)
