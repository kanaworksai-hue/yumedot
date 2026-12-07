# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Headless test of the YumeDot add-on on scenes it was never tuned for.

blender -b --factory-startup --python tests/test_generic.py -- <out_dir> [video.mp4]
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = os.path.abspath(argv[0] if argv else os.path.join(HERE, "out"))
VIDEO = argv[1] if len(argv) > 1 else None
os.makedirs(OUT, exist_ok=True)

import yumedot  # noqa: E402
from yumedot import i18n, presets, shade, post  # noqa: E402

yumedot.register()
FAILS = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def render(path, pct=50):
    sc = bpy.context.scene
    sc.render.resolution_percentage = pct
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


# ------------------------------------------------------------------ scene: mixed objects, no light
sc = bpy.context.scene
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.mesh.primitive_monkey_add(size=1.6, location=(-0.9, 0, 0.2))
mk = bpy.context.active_object
mk.modifiers.new("s", "SUBSURF").levels = 2
bpy.ops.object.shade_smooth()
mk.rotation_euler = (0, 0, math.radians(20))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.6, location=(1.0, 0.3, -0.2))     # no material
sp = bpy.context.active_object
bpy.ops.object.shade_smooth()
m = bpy.data.materials.new("Emissive")                                         # emission-only material
m.use_nodes = True
nt = m.node_tree
nt.nodes.clear()
e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (1, 0.4, 0.2, 1)
o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
mk.data.materials.append(m)
bpy.ops.object.text_add(location=(-0.6, -0.4, -1.1)); txt = bpy.context.active_object
txt.data.body = "YUME"; txt.data.extrude = 0.05; txt.rotation_euler = (math.radians(90), 0, 0)
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 50
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -7, 0.3); cam.rotation_euler = (math.radians(90), 0, 0)
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350

print("== one click (scene)")
r = bpy.ops.yumedot.apply()
check(r == {"FINISHED"}, "apply finished")
check(any(ob.get("yumedot_added") for ob in sc.objects), "key light added in an unlit scene")
check(shade.is_crystal(m), "emission material converted")
check(sp.data.materials and shade.is_crystal(sp.data.materials[0]), "material-less object got a crystal")
check(post.scene_post(sc) is not None, "compositor built")
check(sc.render.film_transparent and sc.view_settings.view_transform == "Standard", "render setup")
s = sc.yumedot
render(os.path.join(OUT, "scene_default.png"))

print("== palettes x styles")
for pal in presets.PALETTES:
    s.palette = pal
    for k in presets.PALETTE_KEYS:
        want = yumedot.srgb(presets.PALETTES[pal][k])
        check(all(abs(a - b) < 1e-4 for a, b in zip(getattr(s, k), want)), f"{pal}.{k}") if k == "bg_top" else None
    render(os.path.join(OUT, f"pal_{pal}.png"), 30)
s.palette = "YUMEKAWA"
for st in presets.STYLES:
    s.style = st
    check(s.dot_shape == presets.STYLES[st]["dot_shape"], f"style {st} sets shape")
    render(os.path.join(OUT, f"style_{st}.png"), 30)
for bg, *_ in yumedot.BACKGROUNDS:
    s.background = bg
    ng = post.scene_post(sc)
    on = [k for k in yumedot.PATTERNS if ng.nodes["P:bg_" + k.lower()].outputs[0].default_value > 0.5]
    check(on == ([bg] if bg in yumedot.PATTERNS else []), f"backdrop {bg} weights {on}")
    render(os.path.join(OUT, f"bg_{bg}.png"), 25)
s.background = "GRADIENT"
# lossless round trip: style change keeps palette, palette change keeps style
s.palette = "MERMAID"; s.style = "HEARTS"
check(tuple(round(c, 4) for c in s.bg_top) == tuple(round(c, 4) for c in yumedot.srgb(presets.PALETTES["MERMAID"]["bg_top"])),
      "style change keeps palette colours")
s.palette = "SAKURA"
check(s.dot_shape == "HEART" and abs(s.dot_px - presets.STYLES["HEARTS"]["dot_px"]) < 1e-4, "palette change keeps style")
s.palette = "YUMEKAWA"; s.style = "LED"

print("== variation")
base_px = s.dot_px
s.variation = 42; px42 = s.dot_px
s.variation = 7
s.variation = 42
check(abs(s.dot_px - px42) < 1e-4, "variation reproducible")
s.variation = 0
check(abs(s.dot_px - base_px) < 1e-4, "variation 0 restores base")
s.variation = 42
render(os.path.join(OUT, "variation_42.png"), 30)
s.variation = 0

print("== drivers")
s.dot_px = 6.0; s.keyframe_insert("dot_px", frame=1)
s.dot_px = 26.0; s.keyframe_insert("dot_px", frame=20)
sc.frame_set(10)
ng = post.scene_post(sc)
v = ng.nodes["P:dot_px"].outputs[0].default_value
check(10.0 < v < 22.0, f"dot_px driven by keyframes at frame 10 ({v:.2f})")
sc.animation_data_clear()
s.dot_px = presets.STYLES["LED"]["dot_px"]
sc.frame_set(1)

print("== translations")
missing = []
names = set()
for p in s.bl_rna.properties:
    if p.identifier in ("rna_type", "name", "alive") or p.identifier.startswith("_"):
        continue
    names.add(p.name)
    if p.description:
        names.add(p.description)
    if p.type == "ENUM":
        for it in p.enum_items:
            names.add(it.name)
            if it.description:
                names.add(it.description)
for cls in yumedot.CLASSES[1:]:
    names.add(cls.bl_label); names.add(cls.bl_description)
from yumedot import ui  # noqa: E402
for cls in ui.CLASSES:
    if hasattr(cls, "title") and cls.title:
        names.add(cls.title)
for n in names:
    if n and n not in i18n.UI and n not in i18n.OPS and n not in ("English", "日本語", "简体中文", "한국어"):
        missing.append(n)
check(not missing, f"{len(names)} strings translated, missing: {missing[:8]}")
for loc, want in (("ja_JP", "クリスタル"), ("zh_HANS", "水晶"), ("ko_KR", "크리스탈")):
    try:
        bpy.context.preferences.view.language = loc
        bpy.context.preferences.view.use_translate_interface = True
        got = bpy.app.translations.pgettext_iface("Crystal")
        check(got == want, f"{loc}: Crystal -> {got}")
        check(i18n.report("Crystal on 3 object(s)") != "Crystal on 3 object(s)", f"{loc}: report translated")
    except TypeError as ex:
        print("  skip", loc, ex)
bpy.context.preferences.view.language = "en_US"

print("== revert")
r = bpy.ops.yumedot.revert()
check(not shade.is_crystal(m), "material reverted")
check(not any(ob.get("yumedot_added") for ob in sc.objects), "added key light removed")
check(post.scene_post(sc) is None, "compositor restored")

if VIDEO:
    print("== video")
    r = bpy.ops.yumedot.open_video(filepath=VIDEO)
    vs = bpy.context.window.scene if bpy.context.window else bpy.context.scene
    vs = next((x for x in bpy.data.scenes if x.yumedot.mode == "VIDEO"), None)
    check(r == {"FINISHED"} and vs is not None, "video opened in its own scene")
    if vs is not None:
        check(max(vs.render.resolution_x, vs.render.resolution_y) == 1920, "output long edge 1920")
        check(vs.frame_end == vs.yumedot.clip.frame_duration, "frame range = clip")
        if bpy.context.window:
            bpy.context.window.scene = vs
        ims = vs.render.image_settings
        try:
            ims.media_type = "IMAGE"
        except (AttributeError, TypeError):
            pass
        ims.file_format = "PNG"
        for i, pal in enumerate(("YUMEKAWA", "MIDNIGHT", "SODA")):
            vs.yumedot.palette = pal
            vs.frame_set(12 + i * 10)
            vs.render.resolution_percentage = 50
            vs.render.filepath = os.path.join(OUT, f"video_{pal}.png")
            with bpy.context.temp_override(scene=vs):
                bpy.ops.render.render(write_still=True, scene=vs.name)

print("== unregister")
try:
    yumedot.unregister()
    check(not hasattr(bpy.types.Scene, "yumedot"), "unregistered cleanly")
except Exception as ex:
    check(False, f"unregister: {ex}")

print("\nRESULT:", "PASS" if not FAILS else f"{len(FAILS)} FAIL(S): {FAILS}")
