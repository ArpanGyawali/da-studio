"""The James Caird and the second boat as a drawn 3D MODEL (tag on screen: "Model"): the parts. The scenes are in scenes.py.
Size: 6.9 m long, 2 m wide, double-ended, smooth planking, the sides raised by about a foot (S3: Worsley, 22 ft 6 in).
Bow along +X, up = Z, metres. The few figures are plain hooded shapes seen from far off: no faces, nobody is named.
"""
import math, random
import bpy
import numpy as np
from mathutils import Vector
import kit as K


def grain(name, base, dark, scale=(1.2, 14, 14), rough=.75, amount=.5, worn=None):
    """Wood or old paint: long noise along the plank; `worn` shows through in patches."""
    m = K.mat(name, base, rough); n = m.node_tree; b = n.nodes["Principled BSDF"]; tc = n.nodes.new("ShaderNodeTexCoord")
    def noise(sc, detail=6):
        mp = n.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = sc; t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Detail"].default_value = detail; t.inputs["Scale"].default_value = 2.2
        n.links.new(tc.outputs["Object"], mp.inputs[0]); n.links.new(mp.outputs[0], t.inputs["Vector"]); return t.outputs["Fac"]
    def ramp(fac, p0, p1, c0, c1):
        r = n.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = p0, p1; e[0].color, e[1].color = (*c0, 1), (*c1, 1); n.links.new(fac, r.inputs[0]); return r.outputs[0]
    f = noise(scale); col = ramp(f, .5 - amount / 2, .5 + amount / 2, dark, base)
    if worn:
        g = noise((1.6, 7, 9), 9); mx = n.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; n.links.new(ramp(g, .52, .60, (0, 0, 0), (1, 1, 1)), mx.inputs[0]); n.links.new(col, mx.inputs[6]); mx.inputs[7].default_value = (*worn, 1); col = mx.outputs[2]
    n.links.new(col, b.inputs["Base Color"]); bp = n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .35; bp.inputs["Distance"].default_value = .01; n.links.new(f, bp.inputs["Height"]); n.links.new(bp.outputs[0], b.inputs["Normal"]); return m


def fine(m, d):
    """kit.mat makes bumps 25 cm deep, right for the sea; small things need far less."""
    for n in m.node_tree.nodes:
        if n.type == "BUMP": n.inputs["Distance"].default_value = d
    return m


def frosted(m, lo=.52, hi=.60, scale=1.7, color=(.74, .79, .85)):
    """Snow caught in patches on a surface: part of the material, so it cannot float above it."""
    n = m.node_tree; b = n.nodes["Principled BSDF"]; tc = n.nodes.new("ShaderNodeTexCoord"); t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 10; t.inputs["Roughness"].default_value = .68; r = n.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = lo, hi
    x = n.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; I = b.inputs["Base Color"]; n.links.new(tc.outputs["Object"], t.inputs["Vector"]); n.links.new(t.outputs["Fac"], r.inputs[0]); n.links.new(r.outputs[0], x.inputs[0]); x.inputs[7].default_value = (*color, 1)
    if I.is_linked: n.links.new(I.links[0].from_socket, x.inputs[6])
    else: x.inputs[6].default_value = I.default_value
    n.links.new(x.outputs[2], I); return m


def stones():
    """A shingle beach: round stones of mixed greys, with old snow lying in patches."""
    m = K.mat("shingle", (.1, .1, .1), .8); n = m.node_tree; b = n.nodes["Principled BSDF"]; tc = n.nodes.new("ShaderNodeTexCoord"); last = None; cols = []
    for sc, depth in ((3.2, .10), (9.5, .035)):
        v = n.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = sc; n.links.new(tc.outputs["Object"], v.inputs["Vector"]); sp = n.nodes.new("ShaderNodeSeparateColor"); n.links.new(v.outputs["Color"], sp.inputs[0]); cols.append(sp.outputs[0])
        u = n.nodes.new("ShaderNodeBump"); u.invert = True; u.inputs["Strength"].default_value = .8; u.inputs["Distance"].default_value = depth; n.links.new(v.outputs["Distance"], u.inputs["Height"])
        if last: n.links.new(last, u.inputs["Normal"])
        last = u.outputs["Normal"]
    a = n.nodes.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = .4; md = n.nodes.new("ShaderNodeMath"); md.operation = "MULTIPLY"; md.inputs[1].default_value = .6; n.links.new(cols[0], a.inputs[0]); n.links.new(cols[1], md.inputs[0]); n.links.new(md.outputs[0], a.inputs[2])
    r = n.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = .15, .85; e[0].color, e[1].color = (.022, .024, .028, 1), (.150, .148, .142, 1); n.links.new(a.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Base Color"]); n.links.new(last, b.inputs["Normal"]); return frosted(m, .54, .62, .55, (.56, .61, .68))


PAINT = lambda: grain("paint", (.50, .52, .50), (.36, .38, .37), rough=.6, worn=(.20, .13, .075))
NEW = lambda: grain("newwood", (.46, .29, .14), (.24, .13, .055))
OLD = lambda: grain("oldwood", (.26, .17, .10), (.12, .075, .042))
DARK = lambda: K.mat("tar", (.012, .011, .010), .9)

L2, BEAM, RAISE = 3.45, 1.0, .30     # half length, half width, the added sides
beam = lambda s: BEAM * max(0, 1 - abs(s) ** 2.5) ** .82
sheer = lambda s: .92 + .30 * s * s
keel = lambda s: .16 * abs(s) ** 5


def point(s, v, up=0.):
    """s = -1 stern .. 1 bow; v = 0 keel .. 1 the first top edge; up = metres above it (the raised sides)."""
    b, zt, zk = beam(s), sheer(s), keel(s); fine = 1 + 1.5 * abs(s) ** 3   # the ends are sharper
    q = v * math.pi / 2; y = b * math.sin(q) ** (.72 * fine); z = zk + (zt - zk) * (1 - math.cos(q) ** (1.05 / fine ** .3))
    return Vector((s * L2 * (1 + .045 * v + .05 * up), y * (1 + .10 * up), z + up))


def strake(name, m, v0, v1, up0=0., up1=0., side=1, parent=None, inset=0., n=64, th=.022, s0=-1., s1=1.):
    P = []
    for i in range(n + 1):
        s = s0 + (s1 - s0) * i / n
        for j in range(4):
            u = j / 3; p = point(s, v0 + (v1 - v0) * u, up0 + (up1 - up0) * u); P.append(Vector((p.x * (1 - inset * .02), side * max(0, p.y - inset * .02), p.z)))
    F = [(i * 4 + j, (i + 1) * 4 + j, (i + 1) * 4 + j + 1, i * 4 + j + 1) for i in range(n) for j in range(3)]
    o = K.obj(name, P, F if side < 0 else [f[::-1] for f in F], m, True, parent); d = o.modifiers.new("s", "SOLIDIFY"); d.thickness = th; d.offset = -1; b = o.modifiers.new("b", "BEVEL"); b.width = .004; b.segments = 2; return o


def boat(raised=True, parent=None, name="boat", gear=True, shell=True, gap=.0035, skin=None, floor=False):
    e = K.empty(name, parent); paint, new, old, dark = skin or PAINT(), skin or NEW(), OLD(), DARK(); N = 10
    for sd in (1, -1):
        for k in range(N): strake(f"plank{k}", paint, k / N + gap, (k + 1) / N - gap, side=sd, parent=e)
        if shell: strake("dark", dark, 0, 1, side=sd, parent=e, inset=.9, th=.006)
        if raised:
            for k in range(2): strake(f"new{k}", new, 1, 1, .012 + k * RAISE / 2, (k + 1) * RAISE / 2, sd, e)
            if shell: strake("dark2", dark, 1, 1, 0, RAISE, sd, e, inset=.9, th=.006)
        top = RAISE if raised else 0
        K.line("rail", [point(-1 + 2 * i / 40, 1, top + .015) * 1 if sd > 0 else Vector((point(-1 + 2 * i / 40, 1, top).x, -point(-1 + 2 * i / 40, 1, top).y, point(-1 + 2 * i / 40, 1, top).z + .015)) for i in range(41)], .034, new if raised else old, e)
        for i in range(17):   # ribs
            s = -.86 + 1.72 * i / 16; K.line("rib", [Vector((point(s, v / 8).x, sd * max(0, point(s, v / 8).y - .045), point(s, v / 8).z + .02)) for v in range(9)], .016, old, e)
    for sg in (1, -1):   # stem and stern posts
        K.line("post", [Vector((sg * L2 * f, 0, z)) for f, z in ((.93, .02), (.985, .12), (1.015, .5), (1.05, 1.24 + (RAISE if raised else 0)), (1.06, 1.36 + (RAISE if raised else 0)))], .05, old, e)
    K.prim("cube", old, (L2 * 1.88, .07, .10), None, e, size=1, location=(0, 0, -.02))
    for s in (-.62, -.22, .2, .6): K.prim("cube", old, (.24, 2 * beam(s) * .95, .035), None, e, size=1, location=(s * L2, 0, .66 + .2 * s * s))
    if floor:   # bottom boards, above the waterline: without them the sea shows inside the boat
        def side(s, z=.58): return max([point(s, v / 60).y for v in range(61) if point(s, v / 60).z <= z] or [.01])
        K.sheet("floor", old, 40, 8, lambda u, v: Vector(((-.93 + 1.86 * u) * L2, (v * 2 - 1) * side(-.93 + 1.86 * u), .58)), e)
    if gear:   # masts, oars and a rolled sail lying in her
        for y, l, r in ((.18, 4.6, .05), (-.12, 3.9, .042), (.42, 4.2, .026), (-.42, 4.2, .026), (-.5, 4.1, .026)): K.prim("cylinder", old, None, (0, math.pi / 2, random.uniform(-.03, .03)), e, radius=r, depth=l, location=(random.uniform(-.2, .2), y, .78 + r))
        K.prim("cylinder", fine(K.mat("canvas", (.42, .38, .30), .95, bump=.6, bump_scale=9), .05), None, (0, math.pi / 2, .06), e, radius=.13, depth=2.3, location=(.3, .05, .97))
    return e


def sledge(parent):
    e = K.empty("sledge", parent); w = OLD()
    for sd in (1, -1):
        K.line("runner", [Vector((x, sd * .36, z)) for x, z in ((-2.3, .03), (-1, .03), (1.2, .03), (2.0, .05), (2.35, .16), (2.5, .36))], .035, w, e)
        for x in (-1.8, -.9, 0, .9, 1.8): K.prim("cylinder", w, None, None, e, radius=.026, depth=.24, location=(x, sd * .36, .14))
    for x in (-1.8, -.9, 0, .9, 1.8): K.prim("cube", w, (.10, 1.0, .045), None, e, size=1, location=(x, 0, .27))
    rope = K.mat("rope", (.30, .22, .12), .95)
    for x in (-1.35, 1.35):   # lashings over the boat
        s = x / L2; K.line("lash", [Vector((x, sd * (point(s, v).y + .02), point(s, v).z + .28)) for sd, v in ((-1, .35), (-1, .7), (-1, 1.0))] + [Vector((x, 0, 1.34))] + [Vector((x, sd * (point(s, v).y + .02), point(s, v).z + .28)) for sd, v in ((1, 1.0), (1, .7), (1, .35))], .014, rope, e)
    return e


SNOW = lambda: K.mat("snow", (.80, .85, .92), .72, bump=.35, bump_scale=3.2)


def figure(parent=None, at=(0, 0, 0), turn=0., legs=False, walk=None, coat=(.085, .070, .052)):
    """A person in a long hooded coat, seen from far off: one solid outline from hem to hood, no face. Looks along +X. walk = seconds of walking."""
    m = fine(K.mat("coat", coat, .9, bump=.6, bump_scale=9), .03); hide = K.mat("shade", (.008, .008, .009), 1); e = K.empty("figure", parent); e.location = at; e.rotation_euler = (0, 0, turn)
    R = [(.40, .20, .25, 0), (.70, .18, .225, 0), (.95, .165, .205, 0), (1.16, .165, .235, .01), (1.30, .155, .245, .01), (1.385, .125, .185, .02), (1.44, .105, .115, .03), (1.52, .125, .115, .045), (1.61, .130, .118, .045), (1.69, .105, .095, .03), (1.745, .055, .05, .01), (1.76, .004, .004, 0)]; n = 20
    V = [Vector((x + rx * (1 + .05 * math.sin(q * 5 + z * 7) * (z < 1.3)) * math.cos(q), ry * (1 + .05 * math.sin(q * 5 + z * 7) * (z < 1.3)) * math.sin(q), z)) for z, rx, ry, x in R for q in [2 * math.pi * k / n for k in range(n)]]
    o = K.obj("body", V, [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(R) - 1) for k in range(n)], m, True, e); s = o.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = 1
    K.prim("uv_sphere", hide, (.05, .072, .088), None, e, radius=1, location=(.135, 0, 1.565))
    for sd in (1, -1):
        K.line("arm", [Vector(p) for p in ((0, sd * .20, 1.31), (.02, sd * .275, 1.18), (.05, sd * .275, 1.02), (.17, sd * .20, .95), (.25, sd * .12, .97))], .062, m, e)
        if legs:
            h = K.empty("hip", e); h.location = (0, sd * .10, .80); K.prim("cylinder", hide, None, None, h, radius=.075, depth=.74, location=(0, 0, -.40)); K.prim("uv_sphere", hide, (.15, .07, .06), None, h, radius=1, location=(.05, 0, -.75))
            if walk: K.move(h, walk, lambda t, sd=sd: (0, .38 * sd * math.sin(t * 5), 0), "rotation_euler")
    return e


def snowfield(size=60, n=220, hole=None):
    def h(x, y):
        v = Vector((x, y, 0)); z = .10 * K.noise.noise(v * .35) + .05 * K.noise.noise(v * 1.3) + .018 * K.noise.noise(v * 5)
        far = max(0, math.hypot(x, y) - 9) / 20; z += far * (.9 * abs(K.noise.noise(v * .22 + Vector((7, 3, 1)))) + .35 * abs(K.noise.noise(v * .7)))
        flat = min(1, max(0, (math.hypot(x / 1.7, y) - 2.2) / 3)); return z * flat - .02
    return K.sheet("ground", SNOW(), n, n,   # not "snow...": kit.clear_lens takes those for falling flakes
 lambda u, v: Vector(((u - .5) * size, (v - .5) * size, h((u - .5) * size, (v - .5) * size))))


def boots(at, turn=0.):
    """A pair of tall soft boots, for scale."""
    e = K.empty("boots"); e.location = at; e.rotation_euler = (0, 0, turn); m = K.mat("leather", (.055, .036, .022), .7, bump=.4, bump_scale=14)
    for sd in (1, -1):
        K.prim("uv_sphere", m, (.155, .062, .058), (0, 0, sd * .12), e, radius=1, location=(.05, sd * .11, .055)); K.prim("cone", m, None, None, e, radius1=.062, radius2=.078, depth=.36, location=(-.05, sd * .105, .23)); K.prim("uv_sphere", m, (.066, .064, .06), None, e, radius=1, location=(-.05, sd * .105, .06))
        K.prim("torus", K.mat("fur", (.30, .24, .17), 1, bump=1, bump_scale=40), None, None, e, major_radius=.074, minor_radius=.02, location=(-.05, sd * .105, .405))
    return e


def sun(rot, power, color, angle=.03):
    d = bpy.data.lights.new("sun", "SUN"); d.energy = power; d.color = color; d.angle = angle; o = K.link(bpy.data.objects.new("sun", d)); o.rotation_euler = rot; return o


# ---------- the sea: a sum of rolling waves, worked out frame by frame, so the boat sits on the same water that is drawn ----------
class Sea:
    def __init__(s, size=90, n=300, height=1., seed=3, ridge=None, color=(.006, .016, .024)):
        r = np.random.default_rng(seed); k = 46; lam = 1.1 * (34 / 1.1) ** r.random(k); s.k = 2 * np.pi / lam; s.w = np.sqrt(9.81 * s.k); d = .5 + r.normal(0, .55, k); s.dx, s.dy = np.cos(d), np.sin(d); s.p = r.random(k) * 6.283; s.a = height * .017 * lam ** .92; s.ridge = ridge
        g = (np.linspace(-1, 1, n)); g = np.sign(g) * np.abs(g) ** 1.6 * size / 2; s.X, s.Y = [q.ravel() for q in np.meshgrid(g, g, indexing="ij")]
        m = K.mat("sea", color, .07, bump=.22, bump_scale=2.6, flow=.5); t = m.node_tree; b = t.nodes["Principled BSDF"]; b.inputs["IOR"].default_value = 1.33
        N = lambda kind, **k: [t.nodes.new("ShaderNode" + kind)] and s._set(t.nodes[-1], k); lk = t.links.new
        at = N("Attribute"); at.attribute_name = "foam"; tc = N("TexCoord"); mp = N("Mapping"); mp.inputs["Rotation"].default_value = (0, 0, -.5); mp.inputs["Scale"].default_value = (.55, 1.25, .8); lk(tc.outputs["Object"], mp.inputs[0])   # foam is drawn out along the way the waves run
        big = N("TexNoise", Scale=1.1, Detail=12, Roughness=.74, Distortion=.6); lace = N("TexVoronoi", Scale=1.5); lace.feature = "DISTANCE_TO_EDGE"; small = N("TexNoise", Scale=9, Detail=8, Roughness=.7)
        for q in (big, lace, small): lk(mp.outputs[0], q.inputs["Vector"])
        def math_(op, a, b, c=None):
            q = N("Math"); q.operation = op
            for i, v in enumerate((a, b, c)):
                if v is None: continue
                if isinstance(v, (int, float)): q.inputs[i].default_value = v
                else: lk(v, q.inputs[i])
            return q.outputs[0]
        # how white: where the water breaks, eaten away by torn, lacy holes; nothing at all where it does not break
        f = math_("ADD", math_("MULTIPLY_ADD", at.outputs["Fac"], 1.0, -.30), math_("MULTIPLY", math_("SUBTRACT", big.outputs["Fac"], .5), 2.1)); f = math_("SUBTRACT", f, math_("MULTIPLY", lace.outputs["Distance"], .55)); f = math_("MULTIPLY", f, math_("MINIMUM", math_("MULTIPLY", at.outputs["Fac"], 4.0), 1.0))
        rp = N("ValToRGB"); rp.color_ramp.elements[0].position = .06; rp.color_ramp.elements[1].position = .34; lk(f, rp.inputs[0]); white = math_("MULTIPLY", rp.outputs[0], math_("MULTIPLY_ADD", small.outputs["Fac"], .9, .40)); white = math_("MINIMUM", white, 1.0)
        mx = N("Mix"); mx.data_type = "RGBA"; lk(white, mx.inputs[0]); mx.inputs[6].default_value = (*color, 1); mx.inputs[7].default_value = (.60, .66, .70, 1); lk(mx.outputs[2], b.inputs["Base Color"]); lk(math_("MULTIPLY_ADD", white, .70, .17), b.inputs["Roughness"])   # .17: a mirror-smooth sea sparkles like salt
        old = b.inputs["Normal"].links[0].from_socket; chop = N("TexNoise", Scale=.75, Detail=4); lk(tc.outputs["Object"], chop.inputs["Vector"]); b1 = N("Bump", Strength=.35, Distance=.45); lk(chop.outputs["Fac"], b1.inputs["Height"]); lk(old, b1.inputs["Normal"]); b2 = N("Bump", Strength=.8, Distance=.10); lk(math_("MULTIPLY", white, small.outputs["Fac"]), b2.inputs["Height"]); lk(b1.outputs["Normal"], b2.inputs["Normal"]); lk(b2.outputs["Normal"], b.inputs["Normal"])
        s.o = K.obj("sea", np.stack([s.X, s.Y, 0 * s.X], 1), [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], m, True); s.o.data.attributes.new("foam", "FLOAT", "POINT")

    @staticmethod
    def _set(node, values):
        for k, v in values.items(): node.inputs[k].default_value = v
        return node

    def over(s, loc, clear=1.8):
        """A camera path that never goes under: lifted smoothly when a wave comes up to it."""
        def go(t):
            x, y, z = loc(t); w = max(float(s.at(np.full(3, x) + (-1.5, 0, 1.5), np.full(3, y), u)[2].max()) for u in (max(0, t - .25), t, t + .25)) + clear; d = z - w; return x, y, w + .5 * (d + math.sqrt(d * d + .6))
        return go

    def at(s, x, y, t):
        x, y = np.atleast_1d(x).astype(float), np.atleast_1d(y).astype(float); q = s.k * (np.outer(x, s.dx) + np.outer(y, s.dy)) - s.w * t + s.p; z = (s.a * np.sin(q)).sum(1); c = s.a * np.cos(q); hx, hy = -.75 * (c * s.dx).sum(1), -.75 * (c * s.dy).sum(1); f = np.clip((s.a * s.k * np.sin(q)).sum(1) * 1.5 - .72, 0, 1)
        if s.ridge: rz, rf, rx = s.ridge(x, y, t); z = z * (1 - .35 * (rz > 1)) + rz; f = np.maximum(f, rf); hx = hx + rx
        return x + hx, y + hy, z, f

    def pose(s, x, y, t):
        """Height and tilt of the water under a 5 m boat."""
        px, py = np.array([2., -2., 0, 0, 0]), np.array([0, 0, .7, -.7, 0]); z = s.at(x + px, y + py, t)[2]; return float(z.mean()), math.atan2(z[0] - z[1], 4), math.atan2(z[2] - z[3], 1.4)

    def play(s):
        def go(sc, *_):
            t = sc.frame_current / K.FPS; x, y, z, f = s.at(s.X, s.Y, t); s.o.data.vertices.foreach_set("co", np.stack([x, y, z], 1).ravel().astype("f4")); s.o.data.attributes["foam"].data.foreach_set("value", f.astype("f4")); s.o.data.update()
        bpy.app.handlers.frame_change_pre.append(go); go(K.S)


def decked(e):
    """The canvas deck, two short masts and small sails, as she went to sea."""
    canvas = fine(K.mat("deckcanvas", (.36, .33, .27), .9, bump=.7, bump_scale=6), .05); old = OLD()
    K.sheet("deck", canvas, 60, 14, lambda u, v: (lambda s, w: Vector((point(s, 1, RAISE).x, w * (point(s, 1, RAISE).y + .03), point(s, 1, RAISE).z + .03 + .10 * (1 - w * w) - .012 * abs(math.sin(u * 60)))))(-.62 + 1.6 * u, v * 2 - 1), e)
    sail = fine(K.mat("sail", (.47, .42, .33), .95, bump=.5, bump_scale=3), .06); n = sail.node_tree; t = n.nodes.new("ShaderNodeBsdfTranslucent"); t.inputs[0].default_value = (.50, .44, .33, 1); x_ = n.nodes.new("ShaderNodeMixShader"); x_.inputs[0].default_value = .45   # daylight comes through the cloth
    n.links.new(n.nodes["Principled BSDF"].outputs[0], x_.inputs[1]); n.links.new(t.outputs[0], x_.inputs[2]); n.links.new(x_.outputs[0], n.nodes["Material Output"].inputs[0])
    for x, h, w in ((1.1, 3.1, 1.9), (-1.75, 2.0, 1.2)):
        K.prim("cylinder", old, None, None, e, radius=.045, depth=h, location=(x, 0, 1.2 + h / 2)); K.sheet("sail", sail, 14, 14, lambda u, v: Vector((x - .08 - w * u * (1 - .35 * v), .32 * math.sin(math.pi * u) * math.sin(math.pi * (.15 + .7 * v)), 1.6 + (h - .5) * v + .18 * u)), e)
    for x, y, r in ((-2.35, .16, .25), (-2.75, -.18, -.2)): figure(e, (x, y, .16), r)   # two hooded figures in the open stern, no faces
