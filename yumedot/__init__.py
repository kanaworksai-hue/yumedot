# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
# Additional term (GPLv3 section 7(b)), see NOTICE.md: if you convey this add-on or a work based on it,
# keep this attribution in its description and documentation:
#   YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
"""YumeDot — dreamy pastel crystal with an LED dot screen and twinkling stars, for 3D scenes AND videos.

  3D scene : any object becomes a milky pastel crystal (lilac shadows, frosted shell, thin-film edge,
             nebula core, white gloss), then the compositor adds the dot screen, stars, halo and sky.
  Video    : any clip (an AI video on green screen, a clip with alpha, or a whole frame) goes through
             the same compositor, with a crystal colour map, in its own scene.
"""

bl_info = {
    "name": "YumeDot",
    "author": "Tokyo AI Visuals LLC (KanaWorks_AI)",
    "version": (1, 0, 0),
    "blender": (5, 0, 0),
    "location": "3D Viewport > Sidebar (N) > YumeDot",
    "description": "Dreamy pastel crystal, LED dot screen and twinkling stars for 3D scenes and videos",
    "category": "Render",
}

import colorsys
import math as _m
import os
import random

import bpy
from bpy.props import (BoolProperty, EnumProperty, FloatProperty, FloatVectorProperty, IntProperty,
                       PointerProperty, StringProperty)

from . import shade, post, presets, i18n, ui
from .util import TAG, srgb

# --------------------------------------------------------------------------- settings spec
# name: (default, min, max, label, description, where)  where: S = shader, P = compositor
FLOAT_SPEC = {
    # crystal material (3D)
    "pastel": (0.18, 0.0, 1.0, "Pastel", "How far the object's colours are lifted towards white", "S"),
    "saturation": (0.7, 0.0, 2.0, "Colour Saturation", "Saturation of the object's own colours", "S"),
    "tint": (0.45, 0.0, 1.0, "Tint Amount", "How much the crystal takes the palette's tint colour", "S"),
    "nebula": (0.5, 0.0, 1.0, "Nebula", "Pink / cyan / violet clouds inside the crystal core", "S"),
    "nebula_scale": (2.2, 0.3, 10.0, "Nebula Scale", "Size of the nebula clouds (higher = smaller clouds)", "S"),
    "cracks": (0.12, 0.0, 1.0, "Cracks", "Thin white crystal fractures", "S"),
    "frost": (0.8, 0.0, 1.0, "Frosted Shell", "Milky white shell on the silhouette and on the side facing the light", "S"),
    "edge_line": (0.9, 0.0, 1.0, "Edge Line", "Crisp white line right at the silhouette", "S"),
    "iridescence": (0.45, 0.0, 1.0, "Iridescence", "Thin-film rainbow band along the silhouette", "S"),
    "gloss": (0.9, 0.0, 1.0, "Gloss", "Crisp white highlights", "S"),
    "keep_amount": (0.0, 0.0, 1.0, "Keep Colour", "Surfaces close to the Keep Colour keep their own colour "
                    "(e.g. a character's signature jacket)", "S"),
    "shade_soft": (0.75, 0.05, 2.0, "Shadow Softness", "Width of the soft light-to-shadow transition", "S"),
    "light_gain": (1.0, 0.0, 100.0, "Light Scale", "Set by the setup from the key light; change it if the "
                   "crystal looks too dark or burnt out", "S"),
    # video
    "crystal": (0.8, 0.0, 1.0, "Crystal Colour", "Video: map the clip's brightness onto lilac crystal "
                "colours (0 keeps the original colours)", "P"),
    "grade": (0.25, 0.0, 1.0, "Pastel Grade", "Video: pastel grade on the subject (softer saturation, tint, lift)",
              "P"),
    "matte_clean": (0.0, 0.0, 1.0, "Clean Matte", "Video: remove small specks and watermark text from the key "
                    "(try 0.5 on AI clips with a watermark; may thin out fine hair)", "P"),
    # dots
    "dot_px": (8.5, 3.0, 60.0, "Dot Spacing", "Distance between dots in pixels (at 1920 px; scales with resolution)",
               "P"),
    "dot_min": (0.2, 0.0, 1.0, "Smallest Dot", "Dot size in the darkest and brightest areas, as a share of the spacing", "P"),
    "dot_max": (0.72, 0.0, 1.0, "Largest Dot", "Dot size in the mid-tones, as a share of the spacing", "P"),
    "dot_opacity": (0.72, 0.0, 1.0, "Dot Strength", "How bright the dots shine", "P"),
    "dot_palette": (0.7, 0.0, 1.0, "Dot Colours", "0 = dots take the image colour, 1 = palette colours", "P"),
    "dot_gap": (0.15, 0.0, 1.0, "Gap Shade", "Slightly darker gaps between dots, like a real LED screen", "P"),
    "dot_fade_lo": (0.62, 0.0, 1.5, "Highlight Fade Start", "Dots start to fade out above this brightness", "P"),
    "dot_fade_hi": (0.86, 0.0, 1.5, "Highlight Fade End", "No dots above this brightness (bright areas stay clean)",
                    "P"),
    "dot_soft": (0.0, 0.0, 1.0, "Dot Softness", "Soft, blurry dot edges (bokeh)", "P"),
    "posterize": (0.0, 0.0, 1.0, "Pixel Colours", "Flatten the dot colours into a few steps, like a game screen", "P"),
    "dot_hex": (0.0, 0.0, 1.0, "Honeycomb Rows", "Shift every other row of dots by half a step (honeycomb layout)", "P"),
    "dot_scatter": (0.0, 0.0, 1.0, "Scatter", "Move every dot to a random spot and give it a random size (stardust)",
                    "P"),
    "dot_rainbow": (0.0, 0.0, 1.0, "Rainbow Dots", "Colour the dots with drifting pastel rainbow bands", "P"),
    "scanline": (0.0, 0.0, 1.0, "Hologram Lines", "Scan lines, a sliding rainbow sheen and a slow scan bar on the "
                 "crystal", "P"),
    "dot_twinkle": (0.35, 0.0, 1.0, "Dot Shimmer", "Dots flicker gently over time", "P"),
    "dot_speed": (1.0, 0.0, 5.0, "Shimmer Speed", "Speed of the dot shimmer", "P"),
    # sparkles
    "spark": (1.0, 0.0, 2.0, "Star Strength", "Strength of the twinkling four-point stars", "P"),
    "spark_px": (26.0, 8.0, 120.0, "Star Spacing", "Average distance between star slots (pixels at 1920 px)", "P"),
    "spark_density": (0.28, 0.0, 1.0, "Star Amount", "Share of star slots that hold a star", "P"),
    "spark_len": (16.0, 2.0, 80.0, "Star Size", "Length of the star rays (pixels at 1920 px)", "P"),
    "spark_speed": (1.0, 0.0, 5.0, "Twinkle Speed", "How fast the stars twinkle", "P"),
    "spark_glow": (2.5, 0.0, 8.0, "Star Glow", "Soft bokeh glow around every star", "P"),
    "glitter": (0.8, 0.0, 2.0, "Glitter", "Single-pixel glitter that re-rolls every other frame", "P"),
    "glitter_density": (0.004, 0.0, 0.2, "Glitter Amount", "How many pixels glitter", "P"),
    # glow
    "rim": (0.35, 0.0, 1.0, "Inner Rim", "Frosted white glow just inside the silhouette", "P"),
    "rim_px": (4.0, 0.5, 40.0, "Rim Width", "Width of the inner rim (pixels at 1920 px)", "P"),
    "halo": (0.35, 0.0, 1.0, "Halo", "Soft white glow around the subject", "P"),
    "halo_px": (10.0, 1.0, 80.0, "Halo Width", "Width of the halo (pixels at 1920 px)", "P"),
    "bloom": (0.5, 0.0, 3.0, "Bloom", "Glow on the brightest parts", "P"),
    "fringe": (0.012, 0.0, 0.1, "Colour Fringe", "A touch of chromatic aberration towards the corners", "P"),
}
COLOR_SPEC = {
    "bg_top": ("Sky Top", "Background gradient: top"),
    "bg_mid": ("Sky Middle", "Background gradient: middle"),
    "bg_bottom": ("Sky Bottom", "Background gradient: bottom"),
    "tint_color": ("Crystal Tint", "Main crystal colour"),
    "shadow_color": ("Shadow Tint", "Colour the crystal takes in shadow (never dark)"),
    "frost_color": ("Frost Colour", "Colour of the frosted shell, rim and halo"),
    "pal_1": ("Dot Colour 1", "Most dots"),
    "pal_2": ("Dot Colour 2", "Dot and nebula colour"),
    "pal_3": ("Dot Colour 3", "Dot and nebula colour"),
    "pal_4": ("Dot Colour 4", "Dot and nebula colour"),
    "key_color": ("Key Colour", "Screen colour removed from the video"),
    "keep_color": ("Colour to Keep", "Surfaces of about this colour keep their own colour when Keep Colour is on"),
}
COLOR_DEFAULTS = {**{k: v for k, v in presets.PALETTES["YUMEKAWA"].items() if k in presets.PALETTE_KEYS},
                  "key_color": "#19D93A", "keep_color": "#F2C230"}

SHAPES = [("CIRCLE", "Circle", "Round LED dots"), ("SQUARE", "Square", "Square pixels"),
          ("DIAMOND", "Diamond", "Diamond dots"), ("STAR", "Star", "Four-point star dots"),
          ("HEART", "Heart", "Tiny hearts"), ("RING", "Ring", "Hollow bubble rings"),
          ("FLOWER", "Flower", "Five-petal flowers"), ("HEXAGON", "Hexagon", "Hexagon tiles")]
KEYS = [("GREEN", "Green Screen", "Remove a green background"), ("BLUE", "Blue Screen", "Remove a blue background"),
        ("ALPHA", "Clip Alpha", "Use the clip's own transparency (PNG / ProRes 4444 / WebM)"),
        ("NONE", "Whole Frame", "No keying: the effect covers the whole frame")]
BACKGROUNDS = [("GRADIENT", "Pastel Gradient", "Three-colour gradient sky"),
               ("SUNBURST", "Sunburst Glow", "Radial glow from the centre with soft turning rays"),
               ("CLOUDS", "Dreamy Clouds", "Soft clouds drifting across the pastel sky"),
               ("NIGHT", "Starry Night", "Deep violet night sky with twinkling stars"),
               ("CHECKER", "Y2K Checker", "Pastel checkerboard"),
               ("STRIPES", "Candy Stripes", "Diagonal candy stripes that scroll slowly"),
               ("BOKEH", "Bokeh Lights", "Soft round lights in the dot colours, floating upwards"),
               ("ORIGINAL", "Original Background", "Video: keep the clip's own background"),
               ("TRANSPARENT", "Transparent", "Transparent background (PNG / EXR output)")]
PATTERNS = ("SUNBURST", "CLOUDS", "NIGHT", "CHECKER", "STRIPES", "BOKEH")
SIZES = [("SOURCE", "Same as Clip", "Render at the clip's own resolution"),
         ("FHD", "1080p", "Long edge 1920 px (sharp dots on small AI clips)"),
         ("UHD", "4K", "Long edge 3840 px")]
_SIZE_LONG = {"FHD": 1920, "UHD": 3840}


# --------------------------------------------------------------------------- updates
def _scene(self):
    return self.id_data if isinstance(self.id_data, bpy.types.Scene) else bpy.context.scene


def post_values(s):
    v = {k: getattr(s, k) for k, spec in FLOAT_SPEC.items() if spec[5] == "P"}
    for k in COLOR_SPEC:
        v[k] = tuple(getattr(s, k))
    for ident, *_ in SHAPES:
        v["shape_" + ident.lower()] = 1.0 if s.dot_shape == ident else 0.0
    green_blue = s.key_mode in ("GREEN", "BLUE")
    v["key_green"] = 1.0 if green_blue else 0.0
    v["key_alpha"] = 1.0 if s.key_mode == "ALPHA" else 0.0
    v["key_none"] = 1.0 if s.key_mode == "NONE" else 0.0
    v["bg_keep"] = 1.0 if s.background == "ORIGINAL" else 0.0
    v["transparent"] = 1.0 if s.background == "TRANSPARENT" else 0.0
    for ident in PATTERNS:
        v["bg_" + ident.lower()] = 1.0 if s.background == ident else 0.0
    v["seed"] = float(s.variation) * 7.31
    if s.mode == "SCENE":
        v["crystal"] = 0.0
        v["grade"] = 0.0
    return v


def apply_all(scene):
    s = scene.yumedot
    if s.get("_lock"):
        return
    shade.apply_palette(s)
    if post.scene_post(scene) is not None:
        ng = post.scene_post(scene)
        if ng.get(TAG + "_drv") != post.VER:
            post.link_drivers(scene, [k for k, sp in FLOAT_SPEC.items() if sp[5] == "P" and k not in ("crystal", "grade")])
            ng[TAG + "_drv"] = post.VER
        post.apply_post_settings(scene, post_values(s))
        post.apply_palette(scene, [tuple(getattr(s, f"pal_{i}")) for i in range(1, 5)],
                           tuple(s.shadow_color), tuple(s.tint_color), tuple(s.frost_color))
        post.apply_levels(scene)


def _upd(self, context):
    apply_all(_scene(self))


def _upd_key(self, context):
    if self.mode == "VIDEO" and self.clip is not None and isinstance(self.id_data, bpy.types.Scene):
        analyse_clip(self.id_data)
    if self.key_mode == "GREEN":
        self["key_color"] = srgb("#19D93A")
    elif self.key_mode == "BLUE":
        self["key_color"] = srgb("#1A47FF")
    _upd(self, context)


def _set_keys(s, values):
    for k, v in values.items():
        if k in ("label", "desc"):
            continue
        if isinstance(v, str) and v.startswith("#"):
            s[k] = srgb(v)
        elif k == "dot_shape":
            s.dot_shape = v
        else:
            s[k] = float(v)


def _upd_palette(self, context):
    self["_lock"] = True
    try:
        _set_keys(self, presets.PALETTES[self.palette])
        self.pop("_base", None)
        if self.variation:
            _apply_variation(self)
    finally:
        self["_lock"] = False
    _upd(self, context)


def _upd_style(self, context):
    self["_lock"] = True
    try:
        _set_keys(self, presets.STYLES[self.style])
        self.pop("_base", None)
        if self.variation:
            _apply_variation(self)
    finally:
        self["_lock"] = False
    _upd(self, context)


def _hue_shift(rgb_lin, dh):
    def to_s(c):
        return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

    def to_l(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    h, s_, v = colorsys.rgb_to_hsv(*[to_s(max(0.0, c)) for c in rgb_lin])
    r, g, b = colorsys.hsv_to_rgb((h + dh) % 1.0, s_, v)
    return tuple(to_l(c) for c in (r, g, b))


def _apply_variation(s):
    """Re-roll the jitter keys around the stored base (variation 0 = base values)."""
    keys = list(presets.JITTER) + list(presets.HUE_JITTER)
    if "_base" not in s:
        s["_base"] = {k: (list(getattr(s, k)) if k in presets.HUE_JITTER else getattr(s, k)) for k in keys}
    base = s["_base"]
    rnd = random.Random(int(s.variation) * 7919 + 17)
    for k, (lo, hi) in presets.JITTER.items():
        val = float(base[k])
        if s.variation:
            val *= rnd.uniform(lo, hi)
        mn, mx = FLOAT_SPEC[k][1], FLOAT_SPEC[k][2]
        s[k] = min(mx, max(mn, val))
    for k, amt in presets.HUE_JITTER.items():
        col = tuple(base[k])
        s[k] = _hue_shift(col, rnd.uniform(-amt, amt)) if s.variation else col


def _upd_variation(self, context):
    self["_lock"] = True
    try:
        _apply_variation(self)
    finally:
        self["_lock"] = False
    _upd(self, context)


# --------------------------------------------------------------------------- property group
def _annotations():
    ann = {
        "alive": FloatProperty(default=1.0, options={"HIDDEN"}),
        "mode": EnumProperty(name="Apply To", default="SCENE", update=_upd,
                             items=[("SCENE", "3D Scene", "Turn the objects of this scene into crystal"),
                                    ("VIDEO", "Video Clip", "Apply the effect to a video clip in its own scene")]),
        "palette": EnumProperty(name="Colour Palette", default="YUMEKAWA", update=_upd_palette,
                                items=[(k, v["label"], v["desc"]) for k, v in presets.PALETTES.items()]),
        "style": EnumProperty(name="Effect Style", default="LED", update=_upd_style,
                              items=[(k, v["label"], v["desc"]) for k, v in presets.STYLES.items()]),
        "variation": IntProperty(name="Variation", default=0, min=0, max=9999, update=_upd_variation,
                                 description="Reproducible variation of the current palette and style "
                                             "(0 = as designed). Shuffle picks a new number"),
        "dot_shape": EnumProperty(name="Dot Shape", default="CIRCLE", items=SHAPES, update=_upd),
        "background": EnumProperty(name="Backdrop", default="GRADIENT", items=BACKGROUNDS, update=_upd),
        "use_selected": BoolProperty(name="Selected Objects Only", default=False,
                                     description="Only turn the selected objects into crystal"),
        "clip": PointerProperty(name="Video File", type=bpy.types.MovieClip,
                                description="The video this scene processes"),
        "key_mode": EnumProperty(name="Background Removal", default="GREEN", items=KEYS, update=_upd_key),
        "output_size": EnumProperty(name="Output Size", default="FHD", items=SIZES,
                                    update=lambda self, ctx: fit_video_resolution(_scene(self))),
        "keep_audio": BoolProperty(name="Keep Audio", default=True,
                                   description="Add the clip's sound so the rendered MP4 keeps it"),
    }
    for k, (d, lo, hi, label, desc, _w) in FLOAT_SPEC.items():
        ann[k] = FloatProperty(name=label, description=desc, default=d, min=lo, soft_max=hi,
                               max=max(hi, 100.0), update=_upd)
    for k, (label, desc) in COLOR_SPEC.items():
        ann[k] = FloatVectorProperty(name=label, description=desc, subtype="COLOR", size=3, min=0.0, max=1.0,
                                     default=srgb(COLOR_DEFAULTS[k]), update=_upd)
    return ann


YumeDotSettings = type("YumeDotSettings", (bpy.types.PropertyGroup,), {"__annotations__": _annotations()})


# --------------------------------------------------------------------------- setup helpers
def targets(context, selected_only=False):
    objs = context.selected_objects if selected_only else context.scene.objects
    kinds = {"MESH", "CURVE", "SURFACE", "META", "FONT"}
    out = [o for o in objs if o.type in kinds and o.visible_get()]
    return out


def setup_render(scene):
    r = scene.render
    if TAG + "_prev" not in scene:
        scene[TAG + "_prev"] = {
            "engine": r.engine, "film_transparent": r.film_transparent,
            "view_transform": scene.view_settings.view_transform, "look": scene.view_settings.look,
            "use_compositing": r.use_compositing,
        }
    for e in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            r.engine = e
            break
        except TypeError:
            continue
    r.film_transparent = True
    scene.view_settings.view_transform = "Standard"
    try:
        scene.view_settings.look = "None"
    except TypeError:
        pass


def key_light(scene):
    """Strongest sun, else any light; add a soft sun if the scene has no light. Returns (light, added)."""
    lights = [o for o in scene.objects if o.type == "LIGHT" and o.visible_get()]
    suns = [o for o in lights if o.data.type == "SUN"]
    if suns:
        return max(suns, key=lambda o: o.data.energy), False
    if lights:
        return max(lights, key=lambda o: o.data.energy), False
    d = bpy.data.lights.new("YumeDot Key", "SUN")
    d.energy = 3.0
    d.angle = _m.radians(8)
    o = bpy.data.objects.new("YumeDot Key", d)
    scene.collection.objects.link(o)
    o.rotation_euler = (_m.radians(50), 0.0, _m.radians(-35))
    o[TAG + "_added"] = True
    return o, True


def light_scale(light, objs):
    """pi / irradiance of the key at the subject, so the cel split works with any light."""
    if light is None:
        return 1.0
    d = light.data
    if d.type == "SUN":
        irr = d.energy
    else:
        if objs:
            c = sum((o.matrix_world.translation for o in objs), light.matrix_world.translation * 0) / len(objs)
            dist = max(0.05, (c - light.matrix_world.translation).length)
        else:
            dist = 3.0
        # point / spot: P / (4 pi^2 d^2) in sun units (x pi), area ~ P / (pi^2 d^2) ... close enough for a soft split
        irr = d.energy / (4.0 * _m.pi * dist * dist) * (4.0 if d.type == "AREA" else 1.0)
    return min(100.0, _m.pi / max(irr, 1e-3))


def fit_video_resolution(scene):
    s = scene.yumedot
    clip = s.clip
    if clip is None:
        return
    w, h = clip.size
    if w <= 0 or h <= 0:
        return
    if s.output_size in _SIZE_LONG:
        k = _SIZE_LONG[s.output_size] / max(w, h)
        w, h = round(w * k / 2) * 2, round(h * k / 2) * 2
    r = scene.render
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
    post.sync_canvas(scene)


def setup_video_scene(scene, clip, settings_from=None):
    """Turn `scene` into a video-processing scene for `clip`."""
    s = scene.yumedot
    if settings_from is not None and settings_from != s:
        s["_lock"] = True
        try:
            for k in list(FLOAT_SPEC) + list(COLOR_SPEC) + ["palette", "style", "variation", "dot_shape",
                                                           "background", "key_mode", "output_size",
                                                           "keep_audio"]:
                try:
                    setattr(s, k, getattr(settings_from, k))
                except (AttributeError, TypeError):
                    pass
        finally:
            s["_lock"] = False
    s["_lock"] = True
    s.mode = "VIDEO"
    s.clip = clip
    s["_lock"] = False
    r = scene.render
    fps = clip.fps if clip.fps > 0 else 24
    r.fps, r.fps_base = round(fps), max(0.001, round(fps) / fps) if fps else 1.0
    scene.frame_start = 1
    scene.frame_end = max(1, clip.frame_duration)
    clip.frame_start = 1
    scene.view_settings.view_transform = "Standard"
    try:
        scene.view_settings.look = "None"
    except TypeError:
        pass
    fit_video_resolution(scene)
    base = os.path.splitext(os.path.basename(clip.filepath))[0] or "clip"
    r.filepath = f"//{base}_yumedot"
    try:
        r.image_settings.media_type = "VIDEO"
    except (AttributeError, TypeError):
        pass
    try:
        r.image_settings.file_format = "FFMPEG"
        r.ffmpeg.format = "MPEG4"
        r.ffmpeg.codec = "H264"
        r.ffmpeg.constant_rate_factor = "HIGH"
        r.ffmpeg.audio_codec = "AAC" if s.keep_audio else "NONE"
    except (AttributeError, TypeError):
        pass
    if s.keep_audio:
        add_clip_audio(scene, clip)
    post.build_post(scene, "VIDEO", clip, rebuild=True)
    analyse_clip(scene)
    apply_all(scene)


def analyse_clip(scene):
    """Measure the clip once: subject black / white point and size -> stable auto levels (no flicker).
    Samples five frames through the compositor (a temporary Viewer on luma + matte), falls back to the first
    frame read from disk, and to the fixed range when the clip is too dark or flat to measure."""
    s = scene.yumedot
    if s.clip is None:
        return
    key = f"{bpy.path.abspath(s.clip.filepath)}|{s.key_mode}|{s.matte_clean:.2f}"
    if scene.get(TAG + "_levels_key") == key and scene.get(TAG + "_levels") is not None:
        return                                          # same clip and key: keep the measured levels
    import numpy as np
    lum = sub = None
    try:
        lum, sub, shape = _sample_frames(scene, np)
    except Exception as e:
        print("[YumeDot] frame sampling unavailable, using frame 1:", e)
    try:
        if lum is None:
            lum, sub, shape = _first_frame(scene, np)
        vals = lum[sub]
        if vals.size < 50:
            raise ValueError("empty matte")
        lo, hi = float(np.percentile(vals, 5)), float(np.percentile(vals, 95))
        if hi < 0.15 or hi - lo < 0.1:                 # fade-in / black / flat frame: keep the fixed range
            raise ValueError("clip too dark or flat to measure")
        lo = min(0.3, lo)
        hi = min(1.0, max(lo + 0.25, 0.45, hi))
        hi = hi + (1.0 - hi) * 0.25                     # leave head-room: highlights roll off instead of clipping
        h, w = shape
        m2 = sub.reshape(-1, h, w).any(0)
        ys, xs = np.nonzero(m2)
        diag = float(np.hypot(xs.max() - xs.min(), ys.max() - ys.min())) / max(w, h)
        form = float(min(260.0, max(48.0, 0.12 * diag * 1920.0)))
        scene[TAG + "_levels"] = (lo, hi, form)
        scene[TAG + "_levels_key"] = key
    except Exception as e:
        print("[YumeDot] clip analysis skipped:", e)
        scene.pop(TAG + "_levels", None)


def _sample_frames(scene, np, n=5):
    """Render luma + matte for n frames at low resolution into temporary EXRs (viewers don't run in final
    renders) and read them back."""
    import tempfile
    ng = post.scene_post(scene)
    src, mat = ng.nodes.get("Source Luma"), ng.nodes.get("Subject Matte")
    go = next((n_ for n_ in ng.nodes if n_.bl_idname == "NodeGroupOutput"), None)
    if src is None or mat is None or go is None or not go.inputs[0].is_linked:
        raise RuntimeError("graph has no probe sockets")
    prev = go.inputs[0].links[0].from_socket
    cc = ng.nodes.new("CompositorNodeCombineColor")
    ng.links.new(src.outputs[0], cc.inputs[0])
    ng.links.new(mat.outputs[0], cc.inputs[1])
    ng.links.new(cc.outputs[0], go.inputs[0])
    r = scene.render
    ims = r.image_settings
    keep = dict(pct=r.resolution_percentage, frame=scene.frame_current, path=r.filepath,
                media=getattr(ims, "media_type", None), fmt=ims.file_format, depth=ims.color_depth)
    tmp = tempfile.mkdtemp(prefix="yumedot_")
    lums, subs, shape = [], [], None
    try:
        r.resolution_percentage = 20
        post.sync_canvas(scene)
        try:
            ims.media_type = "IMAGE"
        except (AttributeError, TypeError):
            pass
        ims.file_format = "OPEN_EXR"
        f0, f1 = scene.frame_start, scene.frame_end
        for i in range(n):
            scene.frame_set(round(f0 + (f1 - f0) * (i + 0.5) / n))
            print(f"[YumeDot] analysing clip {i + 1}/{n}")
            path = os.path.join(tmp, f"probe{i}.exr")
            r.filepath = path
            bpy.ops.render.render(write_still=True, scene=scene.name)
            img = bpy.data.images.load(path, check_existing=False)
            try:
                w, h = img.size
                a = np.empty(w * h * 4, np.float32)
                img.pixels.foreach_get(a)
            finally:
                bpy.data.images.remove(img)
                try:
                    os.remove(path)
                except OSError:
                    pass
            a = a.reshape(h, w, 4)
            lums.append(a[..., 0]); subs.append(a[..., 1] > 0.5); shape = (h, w)
    finally:
        ng.links.new(prev, go.inputs[0])
        ng.nodes.remove(cc)
        try:
            os.rmdir(tmp)
        except OSError:
            pass
        r.resolution_percentage, r.filepath = keep["pct"], keep["path"]
        try:
            if keep["media"] is not None:
                ims.media_type = keep["media"]
            ims.file_format = keep["fmt"]
            ims.color_depth = keep["depth"]
        except (AttributeError, TypeError):
            pass
        scene.frame_set(keep["frame"])
        post.sync_canvas(scene)
    return np.stack(lums), np.stack(subs), shape


def _first_frame(scene, np):
    s = scene.yumedot
    img = bpy.data.images.load(bpy.path.abspath(s.clip.filepath), check_existing=False)
    try:
        w, h = img.size
        a = np.empty(w * h * 4, np.float32)
        img.pixels.foreach_get(a)
    finally:
        bpy.data.images.remove(img)
    a = a.reshape(h, w, 4)
    lin = np.where(a[..., :3] <= 0.04045, a[..., :3] / 12.92, ((a[..., :3] + 0.055) / 1.055) ** 2.4)
    r, g, b = lin[..., 0], lin[..., 1], lin[..., 2]
    if s.key_mode == "GREEN":
        m = ~((g > 0.08) & (g > 1.4 * np.maximum(r, b)))
    elif s.key_mode == "BLUE":
        m = ~((b > 0.08) & (b > 1.4 * np.maximum(r, g)))
    elif s.key_mode == "ALPHA":
        m = a[..., 3] > 0.5
    else:
        m = np.ones((h, w), bool)
    return (0.2126 * r + 0.7152 * g + 0.0722 * b)[None], m[None], (h, w)


def add_clip_audio(scene, clip):
    try:
        if scene.sequence_editor is None:
            scene.sequence_editor_create()
        ed = scene.sequence_editor
        strips = ed.strips if hasattr(ed, "strips") else ed.sequences
        for st in list(strips):
            if st.get(TAG + "_audio"):
                strips.remove(st)
        path = bpy.path.abspath(clip.filepath)
        snd = strips.new_sound(name=f"{clip.name} audio", filepath=path, channel=1, frame_start=1)
        snd[TAG + "_audio"] = True
        if getattr(snd, "sound", None) is not None and snd.frame_final_duration <= 1:
            strips.remove(snd)
    except Exception as e:  # clips without sound
        print("[YumeDot] no audio:", e)


# --------------------------------------------------------------------------- operators
class YUMEDOT_OT_apply(bpy.types.Operator):
    bl_idname = "yumedot.apply"
    bl_label = "Make It Yumekawa"
    bl_description = ("Crystal material, LED dot screen, twinkling stars, halo and pastel sky in one click "
                      "(whole scene, or only the selection when 'Selected Objects Only' is on)")
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        scene = context.scene
        s = scene.yumedot
        if s.mode == "VIDEO":
            if s.clip is None:
                bpy.ops.yumedot.open_video("INVOKE_DEFAULT")
                return {"CANCELLED"}
            setup_video_scene(scene, s.clip)
            self.report({"INFO"}, i18n.report(f"Video ready: {s.clip.name}"))
            return {"FINISHED"}
        objs = targets(context, s.use_selected)
        if not objs:
            self.report({"WARNING"}, i18n.report("Nothing to turn into crystal: add or select a mesh, curve or "
                                                 "text object"))
            return {"CANCELLED"}
        setup_render(scene)
        light, added = key_light(scene)
        s["_lock"] = True
        s.light_gain = light_scale(light, objs)
        s["_lock"] = False
        n = 0
        for o in objs:
            for mat in shade.ensure_material(o):
                n += shade.apply_to_material(mat)
        post.build_post(scene, "RENDER")
        apply_all(scene)
        if added:
            self.report({"INFO"}, i18n.report("No light in the scene: added 'YumeDot Key'"))
        self.report({"INFO"}, i18n.report(f"Crystal on {len(objs)} object(s)"))
        return {"FINISHED"}


class YUMEDOT_OT_open_video(bpy.types.Operator):
    bl_idname = "yumedot.open_video"
    bl_label = "Open Video…"
    bl_description = ("Pick a video (MP4 / MOV / WebM / image sequence). A new scene is made for it, so your 3D "
                      "scene stays untouched")
    bl_options = {"REGISTER", "UNDO"}
    filepath: StringProperty(subtype="FILE_PATH", options={"SKIP_SAVE"})
    filter_glob: StringProperty(default="*.mp4;*.mov;*.webm;*.mkv;*.avi;*.m4v;*.gif;*.png;*.jpg",
                                options={"HIDDEN"})
    new_scene: BoolProperty(name="New Scene", default=True,
                            description="Make a separate scene for the video (recommended)")

    def invoke(self, context, event):
        context.window_manager.fileselect_add(self)
        return {"RUNNING_MODAL"}

    def execute(self, context):
        path = bpy.path.abspath(self.filepath)
        if not path or not os.path.isfile(path):
            self.report({"WARNING"}, i18n.report("Choose a video file"))
            return {"CANCELLED"}
        try:
            clip = bpy.data.movieclips.load(path, check_existing=True)
        except RuntimeError as e:
            self.report({"ERROR"}, str(e))
            return {"CANCELLED"}
        src = context.scene
        if self.new_scene and src.yumedot.mode != "VIDEO":
            scene = bpy.data.scenes.new(f"YumeDot {clip.name}")
            context.window.scene = scene
        else:
            scene = src
        setup_video_scene(scene, clip, settings_from=src.yumedot)
        self.report({"INFO"}, i18n.report(f"Video ready: {clip.name}"))
        return {"FINISHED"}


class YUMEDOT_OT_raise_halo(bpy.types.Operator):
    bl_idname = "yumedot.raise_halo"
    bl_label = "Raise Halo"
    bl_description = "Stronger white halo and rim so the subject stands out from a similar-coloured background"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        s = context.scene.yumedot
        s.halo = max(s.halo, 0.6)
        s.rim = min(1.0, s.rim * 1.5)
        return {"FINISHED"}


class YUMEDOT_OT_render_video(bpy.types.Operator):
    bl_idname = "yumedot.render_video"
    bl_label = "Render Video"
    bl_description = "Render the whole clip to an MP4 next to the .blend file (Render > Render Animation)"

    def execute(self, context):
        if not bpy.data.filepath and context.scene.render.filepath.startswith("//"):
            context.scene.render.filepath = os.path.join(os.path.expanduser("~"), os.path.basename(
                context.scene.render.filepath[2:]) or "yumedot")
        bpy.ops.render.render("INVOKE_DEFAULT", animation=True)
        return {"FINISHED"}


class YUMEDOT_OT_shuffle(bpy.types.Operator):
    bl_idname = "yumedot.shuffle"
    bl_label = "Shuffle"
    bl_description = ("New variation: dot spacing, star layout, nebula and sky hues are re-rolled around the "
                      "current palette and style")
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        s = context.scene.yumedot
        s.variation = random.randint(1, 9999)
        self.report({"INFO"}, i18n.report(f"Variation {s.variation}"))
        return {"FINISHED"}


class YUMEDOT_OT_revert(bpy.types.Operator):
    bl_idname = "yumedot.revert"
    bl_label = "Revert"
    bl_description = "Restore the original materials, compositor and render settings"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        scene = context.scene
        s = scene.yumedot
        n = 0
        for o in targets(context, s.use_selected) if s.use_selected else scene.objects:
            if o.type in {"MESH", "CURVE", "SURFACE", "META", "FONT"}:
                for slot in o.material_slots:
                    n += shade.revert_material(slot.material)
        if not s.use_selected:
            post.revert_post(scene)
            prev = scene.get(TAG + "_prev")
            if prev:
                r = scene.render
                for key, fn in (("engine", lambda v: setattr(r, "engine", v)),
                                ("film_transparent", lambda v: setattr(r, "film_transparent", bool(v))),
                                ("view_transform", lambda v: setattr(scene.view_settings, "view_transform", v)),
                                ("look", lambda v: setattr(scene.view_settings, "look", v)),
                                ("use_compositing", lambda v: setattr(r, "use_compositing", bool(v)))):
                    try:
                        fn(prev[key])
                    except (KeyError, TypeError, ValueError):
                        pass
                del scene[TAG + "_prev"]
            for o in list(scene.objects):
                if o.get(TAG + "_added"):
                    bpy.data.objects.remove(o, do_unlink=True)
        self.report({"INFO"}, i18n.report(f"Reverted {n} material(s)"))
        return {"FINISHED"}


class YUMEDOT_OT_reset(bpy.types.Operator):
    bl_idname = "yumedot.reset"
    bl_label = "Reset to Defaults"
    bl_description = "Every setting back to its default (Yumekawa palette, LED Dots style)"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        s = context.scene.yumedot
        s["_lock"] = True
        try:
            for k, spec in FLOAT_SPEC.items():
                if k != "light_gain":
                    s[k] = spec[0]
            for k in COLOR_SPEC:
                s[k] = srgb(COLOR_DEFAULTS[k])
            for k in ("palette", "style", "dot_shape", "background", "key_mode", "output_size"):
                s.property_unset(k)
            s.variation = 0
            s.pop("_base", None)
        finally:
            s["_lock"] = False
        apply_all(context.scene)
        return {"FINISHED"}


CLASSES = (YumeDotSettings, YUMEDOT_OT_apply, YUMEDOT_OT_open_video, YUMEDOT_OT_render_video,
           YUMEDOT_OT_shuffle, YUMEDOT_OT_revert, YUMEDOT_OT_reset, YUMEDOT_OT_raise_halo)


def register():
    i18n.register()
    for c in CLASSES:
        bpy.utils.register_class(c)
    bpy.types.Scene.yumedot = PointerProperty(type=YumeDotSettings)
    ui.register()


def unregister():
    ui.unregister()
    del bpy.types.Scene.yumedot
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
    i18n.unregister()
