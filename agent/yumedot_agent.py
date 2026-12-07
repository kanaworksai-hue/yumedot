# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""YumeDot in one command. Written for AI agents; humans just ask their agent.

Install (once, permanent):
  blender -b --python yumedot_agent.py -- --install yumedot-x.y.z.zip
  (never add --factory-startup here: the install is saved into the user's preferences)

3D: crystal-ify a .blend:
  blender -b scene.blend --python yumedot_agent.py -- --palette MIDNIGHT --style LED --save out.blend --render preview.png
3D: a model file straight away (.glb .gltf .fbx .obj); a camera (and a key light, if needed) is added:
  blender -b --python yumedot_agent.py -- --model ghost.glb --style HEARTS --render preview.png
Video: a clip (green / blue screen, alpha, or whole frame) -> MP4 (keeps the audio):
  blender -b --python yumedot_agent.py -- --video clip.mp4 --key GREEN --palette YUMEKAWA --render-video out.mp4
  blender -b --python yumedot_agent.py -- --video clip.mp4 --frame 24 --render still.png

Options:
  --install ZIP         install + enable the extension from a zip (saved to user preferences)
  --model PATH          import this model into an empty scene first
  --video PATH          process this video clip (a new scene is made for it)
  --key MODE            video background removal: GREEN BLUE ALPHA NONE (default GREEN)
  --size SIZE           video output size: SOURCE FHD UHD (default FHD = long edge 1920)
  --palette NAME        colours: YUMEKAWA MERMAID SAKURA MIDNIGHT SODA CHRISTMAS PEARL
  --style NAME          effect: LED DREAMY PIXEL HEARTS STARRY CLEAR BUBBLES PETALS HONEYCOMB
                        HOLOGRAM RAINBOW STARDUST
  --background MODE     GRADIENT SUNBURST CLOUDS NIGHT CHECKER STRIPES BOKEH ORIGINAL TRANSPARENT
  --variation N         re-roll dot spacing / star layout / nebula / sky hue (0 = off)
  --shuffle             pick a random variation (printed, so it can be repeated with --variation N)
  --set KEY=VALUE       any setting, repeatable, e.g. --set dot_px=14 --set spark_density=0.6
  --objects A,B         only these objects (default: every visible object)
  --frame-camera        add a "YumeDot Camera" aimed at the objects (the user's camera is left alone)
  --frame N             frame to render for --render
  --preview-size PCT    render size in % of the scene resolution, e.g. 50 for quick previews
  --save PATH           save the .blend here (default: do not save)
  --render PATH         render a PNG (adds a camera if the scene has none)
  --render-video PATH   render the whole scene / clip to an MP4
  --revert              take YumeDot out of the scene again
  --ui-language L       panel language AUTO EN JA ZH KO (saved to user preferences)
  --list                print palettes, styles and settings, then exit
Exit code 0 on success; the last line printed starts with "YUMEDOT OK" or "YUMEDOT ERROR".
"""

import math
import os
import random
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None, flag=False):
    if name not in argv:
        return default
    if flag:
        return True
    i = argv.index(name)
    return argv[i + 1] if i + 1 < len(argv) else default


def args(name):
    return [argv[i + 1] for i, a in enumerate(argv) if a == name and i + 1 < len(argv)]


def fail(msg):
    print("YUMEDOT ERROR", msg)
    sys.exit(1)


def installed():
    return "yumedot" in bpy.types.Scene.bl_rna.properties


def install(zip_path):
    zip_path = os.path.abspath(zip_path)
    if not os.path.isfile(zip_path):
        fail(f"zip not found: {zip_path}")
    if bpy.app.factory_startup:
        fail("do not use --factory-startup when installing; it would overwrite the user's preferences")
    bpy.ops.extensions.package_install_files(filepath=zip_path, repo="user_default", enable_on_install=True)
    if not installed():
        import addon_utils
        addon_utils.enable("bl_ext.user_default.yumedot", default_set=True, persistent=True)
    bpy.ops.wm.save_userpref()
    if not installed():
        fail("install finished but the add-on did not load")
    print("YumeDot installed:", zip_path)


def import_model(path):
    path = os.path.abspath(path)
    if not os.path.isfile(path):
        fail(f"model not found: {path}")
    for ob in list(bpy.context.scene.objects):
        if ob.type != "CAMERA":
            bpy.data.objects.remove(ob)
    ext = os.path.splitext(path)[1].lower()
    if ext in (".glb", ".gltf"):
        bpy.ops.import_scene.gltf(filepath=path, merge_vertices=True)
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=path)
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=path)
    else:
        fail(f"unsupported model type {ext} (use .glb .gltf .fbx .obj)")


def targets(scene, names):
    if names:
        objs = [scene.objects.get(n) for n in names]
        missing = [n for n, o in zip(names, objs) if o is None]
        if missing:
            fail(f"objects not found: {', '.join(missing)}")
        return objs
    return [o for o in scene.objects if o.type in {"MESH", "CURVE", "FONT", "SURFACE"} and o.visible_get()]


def aim_camera(scene, objs, name="YumeDot Camera"):
    cam = scene.objects.get(name)
    if cam is None:
        cam = bpy.data.objects.new(name, bpy.data.cameras.new(name))
        scene.collection.objects.link(cam)
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box] or [Vector((0, 0, 0))]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    ctr, size = (lo + hi) / 2, max(max(hi - lo), 1e-3)
    cam.data.lens = 50
    view = Vector((0.62, -0.78, 0.38)).normalized()
    cam.rotation_euler = (-view).to_track_quat("-Z", "Y").to_euler()
    cam.location = ctr + view * size * 2.3
    bpy.context.view_layer.update()
    # fit the bounding box exactly, then step back so the subject fills about 80 % of the frame
    try:
        coords = [c for p in pts for c in p]
        loc, _ = cam.camera_fit_coords(bpy.context.evaluated_depsgraph_get(), coords)
        d = (Vector(loc) - ctr).dot(view)
        cam.location = ctr + view * d / 0.8
    except Exception:
        pass
    cam.data.clip_end = max(100.0, size * 50)
    scene.camera = cam
    return cam


def parse_value(prop, text):
    rna = bpy.types.Scene.bl_rna.properties["yumedot"].fixed_type.bl_rna.properties[prop]
    if rna.type == "BOOLEAN":
        return text.lower() in ("1", "true", "yes", "on")
    if rna.type == "INT":
        return int(float(text))
    if rna.type == "ENUM":
        return text.upper()
    if getattr(rna, "is_array", False):
        if text.startswith("#"):          # hex colour -> linear RGB
            h = text.lstrip("#")
            c = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
            return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)
        return tuple(float(x) for x in text.split(","))
    return float(text)


def frame_to(scene, objs):
    """Portrait-friendly camera on the objects when the scene has none."""
    return aim_camera(scene, objs)


def set_look(s, S):
    if arg("--palette"):
        s.palette = arg("--palette").upper()
    if arg("--style"):
        s.style = arg("--style").upper()
    if arg("--background"):
        s.background = arg("--background").upper()
    if arg("--shuffle", flag=True):
        s.variation = random.randint(1, 9999)
    elif arg("--variation") is not None:
        s.variation = int(arg("--variation"))
    for kv in args("--set"):
        k, _, v = kv.partition("=")
        if k not in S.keys():
            fail(f"unknown setting {k!r} (see --list)")
        setattr(s, k, parse_value(k, v))


def render_video(scene, path):
    path = os.path.abspath(path)
    base, ext = os.path.splitext(path)
    r = scene.render
    try:
        r.image_settings.media_type = "VIDEO"
    except (AttributeError, TypeError):
        pass
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "MPEG4"
    r.ffmpeg.codec = "H264"
    r.filepath = base
    r.use_file_extension = True
    folder = os.path.dirname(base) or "."
    before = set(os.listdir(folder)) if os.path.isdir(folder) else set()
    bpy.ops.render.render(animation=True, scene=scene.name)
    want = base + (ext or ".mp4")
    made = [f for f in os.listdir(folder) if f not in before and f.startswith(os.path.basename(base))]
    if made and not os.path.exists(want):
        os.replace(os.path.join(folder, made[0]), want)      # Blender appends the frame range: drop it
    print("video:", want)


def main():
    zip_path = arg("--install")
    if zip_path:
        install(zip_path)        # also updates an older copy (same version number, newer build)
    if not installed():
        fail("YumeDot is not installed (run with --install yumedot-x.y.z.zip)")
    S = bpy.types.Scene.bl_rna.properties["yumedot"].fixed_type.bl_rna.properties

    lang = arg("--ui-language")
    if lang:
        lang = lang.upper()
        if lang not in ("AUTO", "EN", "JA", "ZH", "KO"):
            fail("--ui-language must be AUTO, EN, JA, ZH or KO")
        if bpy.app.factory_startup:
            fail("do not use --factory-startup with --ui-language; it is saved into the user's preferences")
        addon = next((a for k, a in bpy.context.preferences.addons.items() if k.endswith("yumedot")), None)
        if addon is None or addon.preferences is None:
            fail("YumeDot preferences not found")
        addon.preferences.ui_language = lang
        bpy.ops.wm.save_userpref()
        print("panel language:", lang)

    if arg("--list", flag=True):
        for key in ("palette", "style", "dot_shape", "background", "key_mode", "output_size"):
            for it in S[key].enum_items:
                print(f"{key:12s} {it.identifier:12s} {it.name:22s} {it.description}")
        print("settings:", " ".join(k for k in S.keys() if k not in ("rna_type", "alive", "clip", "mode")))
        print("YUMEDOT OK listed")
        return

    scene = bpy.context.scene
    try:
        if arg("--video"):
            path = os.path.abspath(arg("--video"))
            if not os.path.isfile(path):
                fail(f"video not found: {path}")
            s0 = scene.yumedot
            if arg("--key"):
                s0.key_mode = arg("--key").upper()
            if arg("--size"):
                s0.output_size = arg("--size").upper()
            set_look(s0, S)
            r = bpy.ops.yumedot.open_video(filepath=path)
            if r != {"FINISHED"}:
                fail("could not open the video")
            scene = next(sc for sc in bpy.data.scenes if sc.yumedot.mode == "VIDEO" and sc.yumedot.clip
                         and os.path.abspath(bpy.path.abspath(sc.yumedot.clip.filepath)) == path)
            if bpy.context.window:
                bpy.context.window.scene = scene
            report = (f"video {os.path.basename(path)}, palette {scene.yumedot.palette}, style {scene.yumedot.style}, "
                      f"{scene.render.resolution_x}x{scene.render.resolution_y}, frames {scene.frame_end}")
        else:
            if arg("--model"):
                import_model(arg("--model"))
                scene = bpy.context.scene
            if arg("--revert", flag=True):
                scene.yumedot.use_selected = False
                bpy.ops.yumedot.revert()
                report = "reverted"
            else:
                job = ("--palette", "--style", "--variation", "--shuffle", "--set", "--model", "--objects", "--save",
                       "--render", "--render-video", "--background")
                if not any(a in argv for a in job):
                    print("YUMEDOT OK", "installed" if zip_path else "nothing to do")
                    return
                names = arg("--objects")
                objs = targets(scene, names.split(",") if names else None)
                if not objs:
                    fail("nothing to turn into crystal: the scene has no visible mesh, curve or text objects")
                if arg("--frame-camera", flag=True) or arg("--model") or scene.camera is None:
                    frame_to(scene, objs)
                s = scene.yumedot
                bpy.ops.object.select_all(action="DESELECT")
                for o in objs:
                    o.select_set(True)
                s.use_selected = bool(names)
                r = bpy.ops.yumedot.apply()
                if r != {"FINISHED"}:
                    fail("Make It Yumekawa did not finish")
                set_look(s, S)
                report = f"palette {s.palette}, style {s.style}, variation {s.variation}, {len(objs)} object(s)"
    except TypeError as err:
        fail(f"{err} (see --list for valid names)")
    print(report)

    if arg("--frame"):
        scene.frame_set(int(arg("--frame")))
    render = arg("--render")
    if render:
        if scene.camera is None and scene.yumedot.mode == "SCENE":
            aim_camera(scene, targets(scene, None))
        if arg("--preview-size"):
            scene.render.resolution_percentage = int(float(arg("--preview-size")))
        ims = scene.render.image_settings
        try:
            ims.media_type = "IMAGE"
        except (AttributeError, TypeError):
            pass
        ims.file_format = "PNG"
        scene.render.filepath = os.path.abspath(render)
        bpy.ops.render.render(write_still=True, scene=scene.name)
        print("preview:", scene.render.filepath)
    if arg("--render-video"):
        render_video(scene, arg("--render-video"))
    save = arg("--save")
    if save:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(save))
        print("saved:", os.path.abspath(save))
    print("YUMEDOT OK", report)


main()
