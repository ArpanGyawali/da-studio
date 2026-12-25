"""Join one shot's PNG frames into a near-lossless MP4 with Blender's own encoder (no ffmpeg needed).
  blender -b --factory-startup -P encode.py -- FRAMES_DIR OUT.mp4 [EXPECTED_FRAMES]
Stops with an error if frames are missing.
"""
import os, sys
import bpy

src, out, *n = sys.argv[sys.argv.index("--") + 1:]
fs = sorted(f for f in os.listdir(src) if f.endswith(".png") and ".tmp" not in f); want = int(n[0]) if n else len(fs)
if len(fs) != want or [int(f[:5]) for f in fs] != list(range(len(fs))): sys.exit(f"MISSING FRAMES {src}: {len(fs)} of {want}")
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; img = bpy.data.images.load(os.path.join(os.path.abspath(src), fs[0])); w, h = img.size
q = s.sequence_editor_create(); st = q.strips.new_image("s", os.path.join(os.path.abspath(src), fs[0]), 1, 1)
for f in fs[1:]: st.elements.append(f)
s.frame_start = 1; s.frame_end = len(fs); st.frame_final_duration = len(fs); s.view_settings.view_transform = "Standard"
r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = w, h, 100, 30; r.filepath = os.path.abspath(out); r.use_file_extension = False
try: r.image_settings.media_type = "VIDEO"
except AttributeError: pass
r.image_settings.file_format = "FFMPEG"; r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"; r.ffmpeg.constant_rate_factor = "PERC_LOSSLESS"; r.ffmpeg.gopsize = 15
bpy.ops.render.render(animation=True); print("ENCODED", out, len(fs), "frames")
