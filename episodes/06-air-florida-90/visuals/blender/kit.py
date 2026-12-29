"""Shared pieces for the episode 06 Blender sets (river.py, cabin.py, runway.py, gauge.py). Units: metres, seconds, 30 fps.
Every set is a drawn MODEL, tagged on screen, never shown as real footage. No airline colours, letters or logos.
  blender -b --factory-startup -P river.py -- OUT --shot reveal [--still 2.0] [--w 960] [--samples 32] [--step 1] [--gpu]
--still SECONDS renders one frame to OUT.png; without it every --step-th frame goes to the folder OUT (finished frames are skipped).
"""
import argparse, math, os, random, sys
import bpy
from mathutils import Matrix, Quaternion, Vector, noise

FPS = 30
S = C = None


def args(shots):
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--shot", choices=list(shots), required=True); ap.add_argument("--still", type=float, default=-1)
    ap.add_argument("--w", type=int, default=960); ap.add_argument("--samples", type=int, default=32); ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--step", type=int, default=1); ap.add_argument("--first", type=int, default=0); ap.add_argument("--last", type=int, default=10 ** 6)
    ap.add_argument("--gpu", action="store_true"); ap.add_argument("--secs", type=float, default=0); ap.add_argument("--h", type=int, default=0); ap.add_argument("--zoom", type=float, default=1.); a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if a.secs: shots[a.shot] = a.secs   # a longer or shorter version of the same shot
    return a


def reset(seed=90):
    global S, C
    random.seed(seed); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection; S.render.fps = FPS; return S, C


def mat(name, color, rough=.6, metal=0., emit=0., bump=None, bump_scale=1., alpha=1., flow=0., trans=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; b = n.nodes.get("Principled BSDF"); I = b.inputs
    I["Base Color"].default_value = (*color, 1); I["Roughness"].default_value = rough; I["Metallic"].default_value = metal; I["Alpha"].default_value = alpha
    I["Transmission Weight"].default_value = trans
    if emit: I["Emission Color"].default_value = (*color, 1); I["Emission Strength"].default_value = emit
    if bump:
        t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = bump_scale; t.inputs["Detail"].default_value = 5
        g = n.nodes.new("ShaderNodeTexCoord"); u = n.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .25
        if flow:   # moving water: the noise drifts through its fourth dimension
            t.noise_dimensions = "4D"; w = t.inputs["W"]; w.default_value = 0; w.keyframe_insert("default_value", frame=0); w.default_value = flow * 20; w.keyframe_insert("default_value", frame=20 * FPS); linear(n)
        n.links.new(g.outputs["Object"], t.inputs["Vector"]); n.links.new(t.outputs["Fac"], u.inputs["Height"]); n.links.new(u.outputs["Normal"], I["Normal"])
    return m


def curves(owner):
    act = owner.animation_data.action
    try: return list(act.fcurves)
    except AttributeError: return [f for l in act.layers for s in l.strips for b in s.channelbags for f in b.fcurves]


def linear(owner):
    for f in curves(owner):
        for k in f.keyframe_points: k.interpolation = "LINEAR"


def link(o, parent=None):
    C.objects.link(o)
    if parent: o.parent = parent
    return o


def empty(name, parent=None): return link(bpy.data.objects.new(name, None), parent)


def obj(name, verts, faces, m, smooth=False, parent=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    return link(bpy.data.objects.new(name, me), parent)


def prim(kind, m, scale=None, rot=None, parent=None, **k):
    getattr(bpy.ops.mesh, f"primitive_{kind}_add")(**k); o = bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = kind != "cube"
    if scale: o.scale = scale
    if rot: o.rotation_euler = rot
    if parent: o.parent = parent
    return o


def line(name, pts, r, m, parent=None):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; s = cu.splines.new("NURBS"); s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_endpoint_u = True; s.order_u = 3; cu.materials.append(m); return link(bpy.data.objects.new(name, cu), parent)


def light(kind, loc, energy, color, parent=None, **k):
    d = bpy.data.lights.new(kind, kind); d.energy = energy; d.color = color
    for a, v in k.items(): setattr(d, a, v)
    o = link(bpy.data.objects.new(kind, d), parent); o.location = loc; o.visible_camera = False; o.visible_transmission = False; o.visible_glossy = kind == "SPOT"; return o


def aim(o, tgt): o.rotation_euler = (Vector(tgt) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()


def person(p, m, parent=None, r=.17, energy=60):
    """One life: a small warm light. Returns the empty that moves it."""
    e = empty("life", parent); e.location = p; prim("uv_sphere", m, parent=e, radius=r); light("POINT", (0, 0, r * 2.6), energy, (1, .5, .2), e, shadow_soft_size=r * 1.5); return e


def glow(e, secs, fn, base=None):
    """Brightness of a person's light over time: 1 = normal, 0 = out."""
    lamp = next(c for c in e.children if c.type == "LIGHT"); en = base or lamp.data.energy
    for f in range(int(secs * FPS) + 2):
        s = max(.001, fn(f / FPS)); e.scale = (s ** .5,) * 3; e.keyframe_insert("scale", frame=f); lamp.data.energy = en * s; lamp.data.keyframe_insert("energy", frame=f)


def stretch(m, r, secs, a, b, parent=None):
    """A straight rope of radius r between two moving points a(t) and b(t)."""
    o = prim("cylinder", m, radius=1, depth=1, vertices=10); o.rotation_mode = "QUATERNION"
    if parent: o.parent = parent
    for f in range(int(secs * FPS) + 2):
        p, q = Vector(a(f / FPS)), Vector(b(f / FPS)); d = q - p; o.location = (p + q) / 2; o.rotation_quaternion = d.to_track_quat("Z", "Y"); o.scale = (r, r, max(d.length, .001))
        for c in ("location", "rotation_quaternion", "scale"): o.keyframe_insert(c, frame=f)
    return o


def step(t, t0, t1): return ease(min(1, max(0, (t - t0) / (t1 - t0))))


def sheet(name, m, nx, ny, at, parent=None):
    """A grid surface: at(u, v) gives the point for u, v in 0..1."""
    V = [at(i / nx, j / ny) for i in range(nx + 1) for j in range(ny + 1)]; k = ny + 1
    return obj(name, V, [(i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1) for i in range(nx) for j in range(ny)], m, True, parent)


def snow(m, box, n, secs, wind=(.5, -.25, -1.), speed=3.2, avoid=(), gust=None):
    """Falling flakes: one mesh, moved as a whole. The box is made taller up-wind so it never runs out during the shot."""
    v = Vector(wind).normalized() * speed; (x0, x1), (y0, y1), (z0, z1) = box; ex = v * secs; V, F = [], []
    n = int(n * (z1 - z0 + abs(ex.z)) / (z1 - z0))
    for _ in range(n):
        p = Vector((random.uniform(min(x0, x0 - ex.x), max(x1, x1 - ex.x)), random.uniform(min(y0, y0 - ex.y), max(y1, y1 - ex.y)), random.uniform(z0, z1 - ex.z)))
        if any((p - Vector(q)).length < r for q, r in avoid): continue
        s = random.uniform(.014, .038); st = v.normalized() * s * random.uniform(1.1, 2.2); k = len(V)
        V += [p + st, p + Vector((s, 0, 0)), p + Vector((0, s, 0)), p + Vector((-s, -s, 0)), p - st]; F += [(k, k + 1, k + 2), (k, k + 2, k + 3), (k, k + 3, k + 1), (k + 4, k + 2, k + 1), (k + 4, k + 3, k + 2), (k + 4, k + 1, k + 3)]
    o = obj("snow", V, F, m); f = int(secs * FPS) + 2
    if gust:   # gust(t) = extra sideways metres
        move(o, secs, lambda t: v * t + Vector(gust(t))); return o
    o.keyframe_insert("location", frame=0); o.location = v * f / FPS; o.keyframe_insert("location", frame=f); linear(o); return o


def world(color, strength, haze=0., box=None):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = (*color, 1); b.inputs[1].default_value = strength
    if haze:
        h = bpy.data.materials.new("haze"); h.use_nodes = True; h.node_tree.nodes.clear(); v = h.node_tree.nodes.new("ShaderNodeVolumeScatter"); v.inputs["Density"].default_value = haze
        v.inputs["Color"].default_value = (.8, .88, 1, 1); o = h.node_tree.nodes.new("ShaderNodeOutputMaterial"); h.node_tree.links.new(v.outputs[0], o.inputs["Volume"]); prim("cube", h, scale=box[1], size=1, location=box[0])


ease = lambda u: u * u * (3 - 2 * u)


def path(keys, t):
    """Smooth value along [(time, vector)...]."""
    if t <= keys[0][0]: return Vector(keys[0][1])
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1: return Vector(a).lerp(Vector(b), ease((t - t0) / (t1 - t0)))
    return Vector(keys[-1][1])


def move(o, secs, fn, prop="location"):
    """Key an object's property on every frame from fn(seconds)."""
    for f in range(int(secs * FPS) + 2): setattr(o, prop, fn(f / FPS)); o.keyframe_insert(prop, frame=f)


def camera(secs, loc, tgt, lens=28., fstop=2.8, focus=None, shake=0., roll=None):
    """loc, tgt: functions of seconds. focus: function giving the point that stays sharp (default: the target)."""
    d = bpy.data.cameras.new("cam"); d.lens = lens; d.clip_start = .02; d.clip_end = 2000; d.dof.use_dof = fstop > 0; d.dof.aperture_fstop = fstop or 8
    o = link(bpy.data.objects.new("cam", d)); o.rotation_mode = "QUATERNION"; S.camera = o; last = None
    for f in range(int(secs * FPS) + 2):
        t = f / FPS; j = Vector((noise.noise(Vector((t * 2.1, 0, 5))), noise.noise(Vector((0, t * 2.3, 9))), noise.noise(Vector((t * 1.9, 3, 0))))) * shake
        p, q = Vector(loc(t)) + j, Vector(tgt(t)) + j * .4; r = (q - p).to_track_quat("-Z", "Y")
        if roll: r = r @ Quaternion((0, 0, 1), roll(t))
        if last and last.dot(r) < 0: r = -r
        last = r; o.location = p; o.rotation_quaternion = r; d.dof.focus_distance = max(.05, (Vector(focus(t) if focus else q) - p).length)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_quaternion", frame=f); d.dof.keyframe_insert("focus_distance", frame=f)
    return o


def helicopter(body, dark, blur, parent=None, secs=5.):
    """A small generic 1970s light helicopter on skids. Nose along +X. Seen from a distance only."""
    h = empty("heli", parent); P = lambda k, m, sc=None, ro=None, **kw: prim(k, m, sc, ro, h, **kw)
    P("uv_sphere", body, (2.5, .82, .95), radius=1); P("uv_sphere", dark, (1.15, .78, .72), radius=1, location=(1.42, 0, .1)); P("uv_sphere", body, (1.35, .5, .42), radius=1, location=(-.5, 0, .95))
    P("cone", body, None, (0, -math.pi / 2, 0), radius1=.42, radius2=.13, depth=5.2, location=(-4.4, 0, .35)); P("cube", body, (.75, .07, 1.7), (0, .45, 0), size=1, location=(-7, 0, .75)); P("cube", body, (.6, 1.9, .06), size=1, location=(-5.4, 0, .4))
    P("cylinder", blur, None, radius=5.6, depth=.03, location=(-.2, 0, 1.62)); P("cylinder", dark, None, radius=.08, depth=.7, location=(-.2, 0, 1.35))
    r = empty("rotor", h); r.location = (-.2, 0, 1.66)
    for sg in (1, -1):
        prim("cube", dark, (5.5, .2, .04), parent=r, size=1, location=(2.75 * sg, 0, 0)); P("cylinder", dark, None, (0, math.pi / 2, 0), radius=.06, depth=4.2, location=(.1, sg * 1.05, -1.55))
        for x in (-.9, 1.): P("cylinder", dark, None, (sg * .28, 0, 0), radius=.045, depth=1., location=(x, sg * .92, -1.1))
    r.keyframe_insert("rotation_euler", frame=0); r.rotation_euler = (0, 0, 41 * secs); r.keyframe_insert("rotation_euler", frame=int(secs * FPS)); linear(r); return h


def airliner(skin, metal, glass, parent=None, windows=True, rear=False):
    """A plain 1980s twin-jet, engines under the wings, about 30 m long. Nose along +Y, wheels at z = 0. No markings."""
    j = empty("jet", parent); prof = [(-15, .16, 1.15), (-13, .62, .95), (-10, 1.25, .5), (-7, 1.72, .12), (-5, 1.88, 0), (9, 1.88, 0), (11.5, 1.80, -.03), (13, 1.5, -.14), (14.2, 1.02, -.3), (15, .5, -.45), (15.3, .05, -.5)]
    V, F, n = [], [], 32
    for y, r, dz in prof: V += [(r * math.cos(2 * math.pi * q / n), y, 3.1 + dz + r * 1.06 * math.sin(2 * math.pi * q / n)) for q in range(n)]
    for i in range(len(prof) - 1): F += [(i * n + q, i * n + (q + 1) % n, (i + 1) * n + (q + 1) % n, (i + 1) * n + q) for q in range(n)]
    obj("fus", V, F, skin, True, j)
    def plate(name, p, th, m):
        o = obj(name, p, [(0, 1, 2, 3)], m, parent=j); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = th; s.offset = 0; b = o.modifiers.new("b", "BEVEL"); b.width = th * .45; b.segments = 3
    for s in (1, -1):
        plate("wing", [(1.4 * s, 4.6, 2.05), (1.4 * s, -2.4, 2.05), (14.2 * s, -4.3, 3.25), (14.2 * s, -2.6, 3.25)], .34, metal); plate("stab", [(.5 * s, -10.6, 3.95), (.5 * s, -13.9, 3.95), (5.4 * s, -15.2, 4.4), (5.4 * s, -13.8, 4.4)], .2, metal)
        ex, ey, ez = (2.35 * s, -8.6, 3.6) if rear else (4.85 * s, .6, 1.62)   # rear: a jet with its engines at the tail
        prim("cylinder", metal, None, (math.pi / 2, 0, 0), j, radius=.58, depth=5.6, location=(ex, ey, ez))
        for e in (2.82, -2.82): prim("cylinder", glass, None, (math.pi / 2, 0, 0), j, radius=.47, depth=.05, location=(ex, ey + e, ez))
        for y in (-.2, .75): prim("cylinder", glass, None, (0, math.pi / 2, 0), j, radius=.5, depth=.6, location=(2.6 * s, y - 1.2, .5))
        prim("cylinder", glass, None, (0, math.pi / 2, 0), j, radius=.3, depth=.2, location=(.2 * s, 10.6, .3)); prim("cylinder", metal, None, None, j, radius=.1, depth=1.8, location=(2.6 * s, -.9, 1.3))
    prim("cylinder", metal, None, None, j, radius=.08, depth=1.6, location=(0, 10.6, .9))
    plate("fin", [(0, -8.6, 4.4), (0, -13.6, 4.3), (0, -15.8, 10.2), (0, -13.6, 10.2)], .3, skin)
    if windows:
        lit = mat("cabinlight", (1, .72, .42), emit=5)
        for s in (1, -1):
            for k in range(26): prim("cube", lit, (.03, .24, .34), None, j, size=1, location=(1.845 * s, 9.4 - k * .74, 3.5))
        prim("cube", glass, (1.7, .5, .42), (.62, 0, 0), j, size=1, location=(0, 13.25, 4.0))
    return j


def clear_lens(secs, r, inside=0.):
    """Drop every flake that comes within r metres of the lens at any frame (or nearer than `inside` in front of it: indoors). The others do not move."""
    import numpy as np
    def track(o, prop, n):
        c = {f.array_index: f for f in curves(o) if f.data_path == prop} if o.animation_data else {}; v = getattr(o, prop)
        return lambda f: [c[i].evaluate(f) if i in c else v[i] for i in range(n)]
    cam = S.camera; cl, cq = track(cam, "location", 3), track(cam, "rotation_quaternion", 4)
    for o in [x for x in S.objects if x.name.startswith("snow") and x.type == "MESH"]:
        V = np.array([v.co for v in o.data.vertices]).reshape(-1, 5, 3); mid = V.mean(axis=1); ol = track(o, "location", 3); bad = np.zeros(len(mid), bool)
        for f in range(int(secs * FPS) + 2):
            e = mid + np.array(ol(f)) - np.array(cl(f)); dist = np.linalg.norm(e, axis=1); bad |= dist < r
            if inside: ahead = e @ np.array(Quaternion(cq(f)) @ Vector((0, 0, -1))); bad |= (ahead > -.3) & (ahead < inside) & (dist < 4)
        K = V[~bad]; m = o.data.materials[0]; me = bpy.data.meshes.new("snow"); b = ((0, 1, 2), (0, 2, 3), (0, 3, 1), (4, 2, 1), (4, 3, 2), (4, 1, 3))
        me.from_pydata(K.reshape(-1, 3).tolist(), [], [tuple(5 * k + i for i in q) for k in range(len(K)) for q in b]); me.materials.append(m); o.data = me; print("SNOW", len(V), "removed", int(bad.sum()), flush=True)


def finish(a, secs, exposure=.25, bounces=5, blur=True, contrast="AgX - Medium High Contrast", lens_clear=1.3, inside=0.):
    if lens_clear: clear_lens(secs, lens_clear, inside)
    r = S.render; r.engine = "CYCLES"; c = S.cycles; c.samples = a.samples; c.use_denoising = True; c.max_bounces = bounces; c.volume_bounces = 0; c.transparent_max_bounces = 12; c.sample_clamp_indirect = 4; c.device = "CPU"
    if a.gpu:
        pr = bpy.context.preferences.addons["cycles"].preferences
        for t in os.environ.get("CYCLES_GPU", "OPTIX,CUDA").split(","):   # CYCLES_GPU=CUDA for an older driver
            try: pr.compute_device_type = t; pr.get_devices()
            except TypeError: continue
            g = [d for d in pr.devices if d.type == t]
            if g:
                for d in pr.devices: d.use = d.type == t
                c.device = "GPU"; c.denoising_use_gpu = True; break
        print("DEVICE", c.device, pr.compute_device_type, flush=True)
    if a.threads: r.threads_mode = "FIXED"; r.threads = a.threads
    r.use_motion_blur = blur; r.motion_blur_shutter = .5; r.use_persistent_data = True; r.resolution_x = a.w; r.resolution_y = a.h or a.w * 9 // 16
    if a.zoom != 1: S.camera.data.lens *= a.zoom   # tall Shorts: --w 1080 --h 1920; the lens width then counts for the height
    S.view_settings.view_transform = "AgX"; S.view_settings.look = contrast; S.view_settings.exposure = exposure; r.image_settings.file_format = "PNG"
    if a.still >= 0:
        S.frame_set(int(a.still * FPS)); r.filepath = a.out; bpy.ops.render.render(write_still=True); print("DONE", a.out); return
    os.makedirs(a.out, exist_ok=True); done = 0
    for f in range(a.first, min(int(secs * FPS), a.last + 1), a.step):
        p = os.path.join(a.out, f"{f:05d}.png")
        if os.path.exists(p): continue
        S.frame_set(f); r.filepath = p + ".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(p + ".tmp.png", p); done += 1
    print("DONE", a.out, done, "frames")
