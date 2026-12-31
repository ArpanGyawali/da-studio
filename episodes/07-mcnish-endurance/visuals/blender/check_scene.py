# build a scene and run the REAL finish(); the render call only measures: is the boat seen, is the camera above the water
import sys, os, bpy
p, shot = sys.argv[sys.argv.index("--") + 1:][:2]
src = open(p, encoding="utf-8").read(); os.chdir(os.path.dirname(p)); sys.path.insert(0, os.getcwd())
sys.argv = ["x", "--", os.path.join(os.environ["TEMP"], "none"), "--shot", shot, "--w", "1280", "--samples", "48"]
os.environ["STILLS"] = os.environ.get("AT", "1.2,3.1")
import kit
from mathutils import Vector


def look():
    S = kit.S; cam = S.camera; dg = bpy.context.evaluated_depsgraph_get(); o = cam.matrix_world.translation
    down = S.ray_cast(dg, o, Vector((0, 0, -1))); up = S.ray_cast(dg, o, Vector((0, 0, 1)))
    sea = S.objects.get("sea"); boats = [e for e in S.objects if e.type == "EMPTY" and e.name.startswith(("caird", "second"))]
    msg = f"f{S.frame_current:4d} cam z {o.z:5.1f} ground {down[1].z if down[0] else float('nan'):5.1f}" + (" UNDER " + up[4].name if up[0] else "")
    from bpy_extras.object_utils import world_to_camera_view as w
    for e in boats:
        own = {q.name for q in e.children_recursive}; n = seen = 0; X = []
        for x in (-3.2, -2.2, -1.1, 0, 1.1, 2.2, 3.2):
            for z in (.7, 1.3) + ((2.6, 3.8) if x == 1.1 and "sail" in own else ()):
                for y in (-.6, 0, .6):
                    q = e.matrix_world @ Vector((x, y * (abs(x) < 3), z)); v = w(S, cam, q); X.append(v); n += 1; d = q - o
                    if not (0 < v.x < 1 and 0 < v.y < 1 and v.z > 0): continue
                    h = S.ray_cast(dg, o, d.normalized(), distance=d.length + .3); seen += (not h[0]) or h[4].name in own
        msg += f" | {e.name} seen {seen}/{n} x {min(v.x for v in X):.2f}..{max(v.x for v in X):.2f} y {min(v.y for v in X):.2f}..{max(v.y for v in X):.2f}"
    print("LOOK", shot, msg)


class Render:
    def render(self, **k): look()


class Ops:
    render = Render()
    def __getattr__(self, n): return getattr(bpy.ops, n)


class Bpy:
    ops = Ops()
    def __getattr__(self, n): return getattr(bpy, n)


kit.bpy = Bpy()
exec(compile(src, "scenes.py", "exec"), {"__name__": "__main__", "__file__": p})
print("FULL OK", shot, kit.__file__)
