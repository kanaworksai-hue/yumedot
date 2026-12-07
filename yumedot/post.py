# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""YumeDot compositor (Blender 5.x node-group compositor).

One chain for both sources:

    RENDER  the 3D render (film transparent): alpha = silhouette, AOV R = crystal objects
    VIDEO   any movie clip (an AI video, a phone clip...): matte from a green/blue key, the
            clip's own alpha, or the whole frame

    straight colour -> pastel grade -> frosted inner rim -> LED dot screen -> twinkle stars
    -> over a pastel gradient (or the original background) -> soft white halo -> bloom
    -> a touch of chromatic fringe

Every tunable is a named Value / RGB node ("P:<prop>", "C:<prop>") set by apply_post_settings, so the
graph is built once. Pixel sizes are authored for a 1920 px long edge and rescaled inside the graph.
"""
import bpy
from .util import TAG, POST_GROUP, AOV_FX, AOV_KEEP, sock, new, iface, menu, mix, mix_io, math, vmath, maprange, srgb, ensure_aov

VER = 16

# float settings mirrored into the graph: prop -> default
FLOATS = {
    "crystal": 0.0, "grade": 0.0, "grade_sat": 0.6, "grade_lift": 0.35, "grade_tint": 0.3,
    "rim": 0.35, "rim_px": 4.0,
    "dot_px": 8.5, "dot_min": 0.2, "dot_max": 0.72, "dot_opacity": 0.72, "dot_palette": 0.7,
    "dot_gap": 0.15, "dot_twinkle": 0.35, "dot_speed": 1.0, "dot_fade_lo": 0.62, "dot_fade_hi": 0.86,
    "dot_soft": 0.0, "posterize": 0.0, "dot_hex": 0.0, "dot_scatter": 0.0, "dot_rainbow": 0.0, "scanline": 0.0,
    "shape_circle": 1.0, "shape_square": 0.0, "shape_diamond": 0.0, "shape_star": 0.0, "shape_heart": 0.0,
    "shape_ring": 0.0, "shape_flower": 0.0, "shape_hexagon": 0.0,
    "spark": 1.0, "spark_px": 26.0, "spark_density": 0.28, "spark_len": 16.0, "spark_speed": 1.0, "spark_glow": 2.5, "spark_glow_px": 6.0,
    "glitter": 0.8, "glitter_density": 0.004,
    "halo": 0.35, "halo_px": 10.0,
    "bloom": 0.5, "fringe": 0.012,
    "bg_keep": 0.0, "transparent": 0.0, "bg_sunburst": 0.0, "bg_clouds": 0.0, "bg_night": 0.0, "bg_checker": 0.0,
    "bg_stripes": 0.0, "bg_bokeh": 0.0,
    "key_green": 1.0, "key_alpha": 0.0, "key_none": 0.0, "matte_clean": 0.0,
    "seed": 0.0,
}
COLORS = {
    "bg_top": "#F8EC6A", "bg_mid": "#F7C6CF", "bg_bottom": "#E6A6F0",
    "tint_color": "#CDBDFF", "frost_color": "#F7F3FF", "shadow_color": "#6F5FE3",
    "key_color": "#19D93A",
}


def _is_post(ng):
    return ng is not None and ng.bl_idname == "CompositorNodeTree" and ng.get(TAG + "_ver") is not None


def scene_post(scene):
    ng = scene.compositing_node_group
    return ng if _is_post(ng) else None


def build_post(scene, source="RENDER", clip=None, rebuild=False):
    if source == "RENDER":
        for vl in scene.view_layers:
            ensure_aov(vl, AOV_FX, "COLOR")
            ensure_aov(vl, AOV_KEEP, "VALUE")
    if scene.compositing_node_group and not _is_post(scene.compositing_node_group) \
            and TAG + "_prev_comp" not in scene:
        scene[TAG + "_prev_comp"] = scene.compositing_node_group.name
    ng = scene_post(scene)
    if ng is None or rebuild or ng.get(TAG + "_ver") != VER or ng.get(TAG + "_source") != source:
        if ng is None:
            ng = bpy.data.node_groups.new(POST_GROUP, "CompositorNodeTree")
        _build(ng, scene, source, clip)
    elif source == "VIDEO" and clip is not None:
        n = ng.nodes.get("Source Clip")
        if n is not None:
            n.clip = clip
    scene.compositing_node_group = ng
    scene.render.use_compositing = True
    sync_canvas(scene)
    return ng


def sync_canvas(scene):
    """Keep the video canvas at the scene's output resolution."""
    ng = scene_post(scene)
    n = ng.nodes.get("Canvas") if ng else None
    if n is None:
        return
    r = scene.render
    k = r.resolution_percentage / 100.0
    n.inputs["Size"].default_value = (max(1, round(r.resolution_x * k)), max(1, round(r.resolution_y * k)))


def _value(N, loc, name, v=0.0):
    n = new(N, "ShaderNodeValue", loc, name)
    n.outputs[0].default_value = v
    return n.outputs[0]


def _rgb(N, loc, name, hexs):
    n = new(N, "CompositorNodeRGB", loc, name)
    n.outputs[0].default_value = (*srgb(hexs), 1.0)
    return n.outputs[0]


def _build(ng, scene, source, clip):
    ng.nodes.clear()
    ng.interface.clear()
    iface(ng, "Image", "OUTPUT", "NodeSocketColor")
    ng[TAG + "_ver"] = VER
    ng[TAG + "_source"] = source
    N, L = ng.nodes, ng.links
    X = -4200

    P = {}
    y = 3000
    for k, v in FLOATS.items():
        P[k] = _value(N, (X - 600, y), "P:" + k, v)
        y -= 90
    C = {}
    for k, h in COLORS.items():
        C[k] = _rgb(N, (X - 600, y), "C:" + k, h)
        y -= 200

    def m(op, a, b=None, loc=(0, 0), c=None, clamp=False):
        n = math(N, loc, op, clamp=clamp)
        for i, s in enumerate((a, b, c)):
            if s is None:
                continue
            if isinstance(s, (int, float)):
                n.inputs[i].default_value = s
            else:
                L.new(s, n.inputs[i])
        return n.outputs[0]

    def mixc(blend, fac, a, b, loc):
        n = mix(N, loc, blend)
        f, A, B, R = mix_io(n)
        for sk, val in ((f, fac), (A, a), (B, b)):
            if isinstance(val, (int, float)):
                sk.default_value = val
            elif isinstance(val, tuple):
                sk.default_value = val
            else:
                L.new(val, sk)
        return R

    def sep(col, loc):
        s = new(N, "CompositorNodeSeparateColor", loc); L.new(col, s.inputs[0])
        return s.outputs

    def grey(v, loc):
        c = new(N, "CompositorNodeCombineColor", loc)
        for i in range(3):
            L.new(v, c.inputs[i])
        return c.outputs[0]

    def blur(img, size, loc):
        b = new(N, "CompositorNodeBlur", loc)
        menu(b.inputs["Type"], "Gaussian", "GAUSS")
        v = new(N, "ShaderNodeCombineXYZ", (loc[0] - 160, loc[1] - 160))
        L.new(size, v.inputs[0]); L.new(size, v.inputs[1])
        L.new(v.outputs[0], b.inputs["Size"]); L.new(img, b.inputs["Image"])
        return b.outputs[0]

    def smooth(v, lo, hi, loc, invert=False):
        r = maprange(N, loc, 0.0, 1.0, 1.0 if invert else 0.0, 0.0 if invert else 1.0, smooth=True)
        L.new(v, r.inputs["Value"])
        for name, s in (("From Min", lo), ("From Max", hi)):
            if isinstance(s, (int, float)):
                r.inputs[name].default_value = s
            else:
                L.new(s, r.inputs[name])
        return r.outputs[0]

    # ------------------------------------------------------------------ source
    if source == "RENDER":
        rl = new(N, "CompositorNodeRLayers", (X, 0), "Render")
        rl.scene = scene
        src = rl.outputs["Image"]
        A = rl.outputs["Alpha"]
        fx = next((o for o in rl.outputs if o.name == AOV_FX), None)
        if fx is not None:
            fxs = sep(fx, (X + 200, -200))
            MFX, CORE = fxs[0], fxs[1]
        else:
            MFX, CORE = A, A
        KEEPM = next((o for o in rl.outputs if o.name == AOV_KEEP), None)
        un = new(N, "CompositorNodePremulKey", (X + 200, 0))
        menu(un.inputs["Type"], "To Straight", "Premultiplied to Straight", "PREMUL_TO_KEY") if "Type" in un.inputs else None
        if hasattr(un, "mapping"):
            try:
                un.mapping = "PREMUL_TO_KEY"
            except Exception:
                pass
        L.new(src, un.inputs[0])
        STR = un.outputs[0]
        ORIG_BG = C["bg_mid"]
        KEEP_A = A
    else:
        mc = new(N, "CompositorNodeMovieClip", (X, 0), "Source Clip")
        if clip is not None:
            mc.clip = clip
        sc_ = new(N, "CompositorNodeScale", (X + 120, 0), "Fit To Render")
        menu(sc_.inputs["Type"], "Render Size"); menu(sc_.inputs["Frame Type"], "Fit")
        menu(sc_.inputs["Interpolation"], "Bicubic")
        L.new(mc.outputs["Image"], sc_.inputs["Image"])
        # Scale only changes the transform: lay it over a render-sized canvas so the rest of the
        # graph really runs at render resolution (crisp dots on small AI clips)
        cv = new(N, "CompositorNodeBlankImage", (X + 120, 250), "Canvas")
        cv.inputs["Color"].default_value = (0.0, 0.0, 0.0, 0.0)
        ao = new(N, "CompositorNodeAlphaOver", (X + 250, 0), "On Canvas")
        L.new(cv.outputs[0], ao.inputs["Background"]); L.new(sc_.outputs[0], ao.inputs["Foreground"])
        src = ao.outputs[0]
        clip_alpha = sep(src, (X + 250, -150))[3]
        inf0 = new(N, "CompositorNodeImageInfo", (X + 250, 600)); L.new(src, inf0.inputs[0])
        r0 = new(N, "ShaderNodeSeparateXYZ", (X + 400, 600))
        L.new(next(o for o in inf0.outputs if o.name in ("Resolution", "Size")), r0.inputs[0])
        RS0 = m("DIVIDE", m("MAXIMUM", r0.outputs[0], r0.outputs[1], (X + 550, 600)), 1920.0, (X + 700, 600))
        ky = new(N, "CompositorNodeKeying", (X + 250, 300), "Key")
        L.new(src, ky.inputs["Image"]); L.new(C["key_color"], ky.inputs["Key Color"])
        ky.inputs["Black Level"].default_value = 0.1     # clip faint junk (compression noise, watermarks)
        ky.inputs["White Level"].default_value = 0.92
        mk = ky.outputs["Matte"]
        a1 = m("MULTIPLY", mk, P["key_green"], (X + 500, 300))
        a2 = m("MULTIPLY_ADD", clip_alpha, P["key_alpha"], (X + 650, 300), c=a1)
        A = m("ADD", a2, P["key_none"], (X + 800, 300), clamp=True)
        # small AI clips are upscaled: soften the stair-stepped matte edge, then firm it up again
        ab = sep(blur(grey(A, (X + 850, 450)), m("MULTIPLY", RS0, 1.5, (X + 850, 550)), (X + 950, 450)), (X + 1050, 450))[0]
        A = m("MULTIPLY_ADD", m("SUBTRACT", ab, 0.5, (X + 1100, 450)), 2.6, (X + 1150, 450), c=0.5, clamp=True)
        # optional: drop specks and thin text (islands that vanish under a 3 px blur)
        ab3 = sep(blur(grey(A, (X + 1200, 550)), m("MULTIPLY", RS0, 3.0, (X + 1200, 650)), (X + 1300, 550)), (X + 1400, 550))[0]
        keep = smooth(ab3, 0.3, 0.45, (X + 1450, 550))
        A = m("MULTIPLY", A, m("MULTIPLY_ADD", m("SUBTRACT", keep, 1.0, (X + 1500, 600)), P["matte_clean"], (X + 1550, 600), c=1.0), (X + 1600, 450))
        A.node.name = "Subject Matte"
        MFX = CORE = A
        KEEPM = None
        A_OVER = smooth(A, 0.3, 1.0, (X + 1650, 350))      # ~1 px choke: no grey key fringe outside the rim
        # despilled straight colour from the keyer where keyed, the raw clip elsewhere
        STR = mixc("MIX", P["key_green"], src, ky.outputs["Image"], (X + 800, 0))
        ORIG_BG = src
        KEEP_A = A_OVER

    def cramp(name, stops, fac, loc, interp="LINEAR"):
        rp = new(N, "ShaderNodeValToRGB", loc, name)
        rp.color_ramp.interpolation = interp
        els_ = rp.color_ramp.elements
        while len(els_) < len(stops):
            els_.new(0.5)
        for e, (p_, h) in zip(els_, stops):
            e.position = p_
            e.color = (*srgb(h), 1.0)
        L.new(fac, rp.inputs[0])
        return rp.outputs[0]

    def xyz(vec, loc):
        n = new(N, "ShaderNodeSeparateXYZ", loc); L.new(vec, n.inputs[0])
        return n.outputs

    def vec(x, y, z, loc):
        n = new(N, "ShaderNodeCombineXYZ", loc)
        for i, c in enumerate((x, y, z)):
            if isinstance(c, (int, float)):
                n.inputs[i].default_value = c
            else:
                L.new(c, n.inputs[i])
        return n.outputs[0]

    def lighten(col, k, loc):
        return mixc("MIX", k, col, (1.0, 1.0, 1.0, 1.0), loc)

    # ------------------------------------------------------------------ geometry helpers
    ic = new(N, "CompositorNodeImageCoordinates", (X, -1200)); L.new(src, ic.inputs[0])
    info = new(N, "CompositorNodeImageInfo", (X, -1500)); L.new(src, info.inputs[0])
    res = next(o for o in info.outputs if o.name in ("Resolution", "Size"))
    rs_xyz = new(N, "ShaderNodeSeparateXYZ", (X + 200, -1500)); L.new(res, rs_xyz.inputs[0])
    RESV = new(N, "ShaderNodeCombineXYZ", (X + 400, -1600))
    L.new(rs_xyz.outputs[0], RESV.inputs[0]); L.new(rs_xyz.outputs[1], RESV.inputs[1]); RESV.inputs[2].default_value = 1.0
    RESV = RESV.outputs[0]
    rmax = m("MAXIMUM", rs_xyz.outputs[0], rs_xyz.outputs[1], (X + 400, -1450))
    RS = m("DIVIDE", rmax, 1920.0, (X + 550, -1450))
    pa = vmath(N, (X + 200, -1200), "ADD"); L.new(ic.outputs["Pixel"], pa.inputs[0]); pa.inputs[1].default_value = (0.5, 0.5, 0.0)
    PIXF = pa.outputs[0]
    NRM = ic.outputs["Normalized"]
    tnode = new(N, "CompositorNodeSceneTime", (X, -1800))
    FRAME = tnode.outputs["Frame"]

    def px(prop, loc):
        return m("MULTIPLY", P[prop], RS, loc)

    VID = source == "VIDEO"
    CRISP = None

    Mimg = grey(MFX, (X + 1000, -400))

    # ------------------------------------------------------------------ 1 pastel grade
    # crystal gradient map: luminance -> violet / lilac / white, keeps a little of the source colour
    clum = new(N, "CompositorNodeRGBToBW", (X + 900, 250), "Source Luma"); L.new(STR, clum.inputs[0])
    # stretch the clip's tones first so soft AI footage still gets deep shadows and clean whites
    cst = maprange(N, (X + 950, 400), 0.08, 0.92, smooth=True, label="Crystal Contrast")
    cmi = clum.outputs[0]
    if source == "VIDEO":
        cmi = sep(blur(grey(cmi, (X + 850, 450)), m("MULTIPLY", RS0, 1.5, (X + 850, 500)), (X + 900, 450)), (X + 920, 450))[0]
    L.new(cmi, cst.inputs["Value"])
    # lift: the map starts at a milky periwinkle, so dark hair / fur never turns into a night-sky silhouette
    cgam = m("POWER", cst.outputs[0], 0.8, (X + 1000, 500))
    cgam = smooth(cgam, 0.04, 0.96, (X + 1020, 550))         # S-curve: mid-tone contrast
    cgam = m("MULTIPLY", cgam, 0.92, (X + 1040, 550))         # soft top: highlights stay tinted frost, not paper white
    gmap = new(N, "ShaderNodeValToRGB", (X + 1050, 250), "Crystal Map")
    els = gmap.color_ramp.elements
    # brightness bands in different hues = the holographic look (violet, pink, lilac, cyan, frost, white)
    stops = [(0.0, "#9C8CF0"), (0.16, "#B4A8F6"), (0.34, "#FF9EDB"), (0.5, "#B9A6FF"), (0.64, "#CDEBFF"),
             (0.8, "#F3EEFF"), (1.0, "#FFFFFF")]
    while len(els) < len(stops):
        els.new(0.5)
    for e, (p_, h) in zip(els, stops):
        e.position = p_
        e.color = (*srgb(h), 1.0)
    L.new(cgam, gmap.inputs[0])
    cf = m("MULTIPLY", P["crystal"], MFX, (X + 1050, 400))
    STR = mixc("MIX", cf, STR, gmap.outputs[0], (X + 1250, 250))
    hs = new(N, "CompositorNodeHueSat", (X + 1200, 0)); L.new(STR, hs.inputs["Image"])
    L.new(m("MULTIPLY", P["grade_sat"], 0.85, (X + 1150, -100)) if VID else P["grade_sat"], hs.inputs["Saturation"])
    g1 = mixc("MIX", P["grade_tint"], hs.outputs[0], C["tint_color"], (X + 1400, 0))
    g2 = mixc("SCREEN", P["grade_lift"], g1, C["frost_color"], (X + 1600, 0))
    gf = m("MULTIPLY", P["grade"], MFX, (X + 1600, -200))
    COL = mixc("MIX", gf, STR, g2, (X + 1800, 0))
    if VID:
        # footage has no shading of its own here: give back its local contrast (hair strands, eyes, folds)
        cl = clum.outputs[0]
        cb = sep(blur(grey(cl, (X + 1300, 650)), m("MULTIPLY", RS, 6.0, (X + 1300, 750)), (X + 1450, 650)), (X + 1600, 650))[0]
        det = m("MULTIPLY", m("SUBTRACT", cl, cb, (X + 1700, 650)), 1.45, (X + 1800, 650))
        det = m("MULTIPLY", det, cf, (X + 1900, 650))
        COL = mixc("ADD", 1.0, COL, grey(det, (X + 2000, 650)), (X + 2050, 100))
        # and slow pink / cyan nebula clouds, like the crystal core of the 3D shader
        nv = vmath(N, (X + 1300, 900), "MULTIPLY"); L.new(NRM, nv.inputs[0])
        L.new(RESV, nv.inputs[1])
        nv2 = vmath(N, (X + 1450, 900), "SCALE"); L.new(nv.outputs[0], nv2.inputs[0])
        L.new(m("DIVIDE", 2.6, rmax, (X + 1300, 1000)), nv2.inputs["Scale"])
        vn = new(N, "ShaderNodeTexNoise", (X + 1600, 900)); vn.noise_dimensions = "4D"
        L.new(nv2.outputs[0], vn.inputs["Vector"])
        vn.inputs["Detail"].default_value = 2.0
        vn.inputs["Distortion"].default_value = 0.5
        L.new(m("MULTIPLY_ADD", FRAME, 0.006, (X + 1450, 1050), c=P["seed"]), vn.inputs["W"])
        vr = new(N, "ShaderNodeValToRGB", (X + 1800, 900), "Video Nebula")
        els = vr.color_ramp.elements
        for e, (p_, h) in zip([els[0], els[1], els.new(0.5)], ((0.35, "#FFB8E6"), (0.65, "#BDEBFF"), (0.5, "#C9BEFF"))):
            e.position = p_
            e.color = (*srgb(h), 1.0)
        L.new(vn.outputs["Factor"], vr.inputs[0])
        nfac = m("MULTIPLY", cf, 0.55, (X + 1950, 950))
        COL = mixc("SOFT_LIGHT", nfac, COL, vr.outputs[0], (X + 2150, 100))

    # ------------------------------------------------------------------ 2 frosted inner rim
    rpx_ = px("rim_px", (X + 1000, -650))
    if VID:
        rpx_ = m("MULTIPLY", rpx_, 1.6, (X + 1100, -700))
    mb = sep(blur(Mimg, rpx_, (X + 1300, -600)), (X + 1500, -600))[0]
    rimv = m("SUBTRACT", MFX, mb, (X + 1700, -600))
    rimv = m("MULTIPLY", rimv, 2.5, (X + 1850, -600), clamp=True)
    rimv = m("MULTIPLY", rimv, P["rim"], (X + 2000, -600))
    if VID:
        rimv = m("MULTIPLY", rimv, 1.6, (X + 2100, -650), clamp=True)
        # crisp 3-4 px white edge (sticker look), not blurred
        mb2 = sep(blur(grey(KEEP_A, (X + 1000, -850)), m("MULTIPLY", RS, 4.0, (X + 1100, -850)), (X + 1300, -850)), (X + 1500, -850))[0]
        crisp = m("MULTIPLY", m("SUBTRACT", KEEP_A, mb2, (X + 1700, -850)), 3.0, (X + 1850, -850), clamp=True)
        crisp = smooth(crisp, 0.12, 0.4, (X + 1950, -850))      # ~3 px band on the outer edge
        CRISP = m("MULTIPLY", m("MULTIPLY", crisp, 0.9, (X + 2000, -800)), m("MINIMUM", m("MULTIPLY", P["rim"], 2.5, (X + 1900, -800)), 1.0, (X + 1950, -800)), (X + 2050, -800))
        rimv = m("MAXIMUM", rimv, m("MULTIPLY", m("MULTIPLY", crisp, 0.9, (X + 2050, -900)), m("MINIMUM", m("MULTIPLY", P["rim"], 2.5, (X + 1950, -950)), 1.0, (X + 2000, -950)), (X + 2100, -900)), (X + 2150, -700))
        # fake form from the matte: the side facing the light (top-left) goes frosted
        ofs = new(N, "CompositorNodeTranslate", (X + 1300, -1050))
        L.new(sep(blur(Mimg, m("MULTIPLY", RS, 48.0, (X + 1000, -1050)), (X + 1150, -1050)), (X + 1250, -1100))[0], ofs.inputs[0])
        L.new(m("MULTIPLY", RS, 14.0, (X + 1150, -1150)), ofs.inputs["X"])
        L.new(m("MULTIPLY", RS, -14.0, (X + 1150, -1200)), ofs.inputs["Y"])
        mbig = sep(blur(Mimg, m("MULTIPLY", RS, 48.0, (X + 1000, -1250)), (X + 1150, -1250)), (X + 1250, -1250))[0]
        face = m("SUBTRACT", mbig, sep(ofs.outputs[0], (X + 1450, -1100))[0], (X + 1600, -1100))
        face = smooth(face, 0.02, 0.12, (X + 1750, -1100))
        # the same at the subject's own scale (set per clip from the matte size), so big subjects get a cap too
        fpx = new(N, "ShaderNodeValue", (X + 850, -1400), "Form Size"); fpx.outputs[0].default_value = 48.0
        fr_ = m("MULTIPLY", fpx.outputs[0], RS, (X + 1000, -1400))
        ofs2 = new(N, "CompositorNodeTranslate", (X + 1300, -1400))
        L.new(sep(blur(Mimg, fr_, (X + 1150, -1450)), (X + 1250, -1450))[0], ofs2.inputs[0])
        L.new(m("MULTIPLY", fr_, 0.3, (X + 1150, -1500)), ofs2.inputs["X"])
        L.new(m("MULTIPLY", fr_, -0.3, (X + 1150, -1550)), ofs2.inputs["Y"])
        mb3 = sep(blur(Mimg, fr_, (X + 1150, -1600)), (X + 1250, -1600))[0]
        face2 = smooth(m("SUBTRACT", mb3, sep(ofs2.outputs[0], (X + 1450, -1450))[0], (X + 1600, -1450)), 0.03, 0.2, (X + 1750, -1450))
        face = m("MULTIPLY", m("MAXIMUM", face, face2, (X + 1800, -1300)), MFX, (X + 1850, -1100))
        COL = mixc("MIX", m("MULTIPLY", m("MULTIPLY", face, 0.6, (X + 1950, -1100)), P["crystal"], (X + 2050, -1100)), COL, C["frost_color"], (X + 2150, -50))
    COL = mixc("MIX", rimv, COL, C["frost_color"], (X + 2200, 0))

    # ------------------------------------------------------------------ 3 LED dot screen
    DX = X + 2400
    Cpx = px("dot_px", (DX, -900))
    inv = m("DIVIDE", 1.0, Cpx, (DX + 150, -900))
    q0 = vmath(N, (DX + 300, -600), "SCALE"); L.new(PIXF, q0.inputs[0]); L.new(inv, q0.inputs["Scale"])
    # honeycomb rows sit 0.866 apart so hexagons tile with even gaps
    rowp = m("MULTIPLY_ADD", P["dot_hex"], -0.134, (DX + 150, -500), c=1.0)
    QS = vec(1.0, m("DIVIDE", 1.0, rowp, (DX + 200, -500)), 1.0, (DX + 250, -550))
    QI = vec(1.0, rowp, 1.0, (DX + 250, -600))
    q0b = vmath(N, (DX + 300, -650), "MULTIPLY"); L.new(q0.outputs[0], q0b.inputs[0]); L.new(QS, q0b.inputs[1])
    q0 = q0b
    # honeycomb: every other row shifted by half a cell
    qrow = m("FLOOR", xyz(q0.outputs[0], (DX + 300, -500))[1], loc=(DX + 400, -500))
    shift = m("MULTIPLY", m("FRACT", m("MULTIPLY", qrow, 0.5, (DX + 450, -500)), loc=(DX + 500, -500)), P["dot_hex"], (DX + 550, -500))
    shv = vec(shift, 0.0, 0.0, (DX + 600, -500))
    q = vmath(N, (DX + 300, -800), "SUBTRACT"); L.new(q0.outputs[0], q.inputs[0]); L.new(shv, q.inputs[1])
    cell = vmath(N, (DX + 450, -800), "FLOOR"); L.new(q.outputs[0], cell.inputs[0])
    ch = vmath(N, (DX + 600, -800), "ADD"); L.new(cell.outputs[0], ch.inputs[0]); ch.inputs[1].default_value = (0.5, 0.5, 0.0)
    ch2 = vmath(N, (DX + 650, -800), "ADD"); L.new(ch.outputs[0], ch2.inputs[0]); L.new(shv, ch2.inputs[1])
    # stardust: every dot jumps to a random spot in its cell and gets a random size
    jn = new(N, "ShaderNodeTexWhiteNoise", (DX + 450, -650)); jn.noise_dimensions = "4D"
    L.new(cell.outputs[0], jn.inputs["Vector"]); L.new(m("ADD", P["seed"], 3.7, (DX + 400, -700)), jn.inputs["W"])
    JN = xyz(jn.outputs["Color"], (DX + 550, -650))
    # random size first (never above 1, so a dot can't outgrow its cell), then move it only as far as it still fits
    smul = m("MULTIPLY_ADD", m("MULTIPLY", P["dot_scatter"], m("SUBTRACT", JN[2], 1.0, (DX + 500, -760)), (DX + 550, -760)),
             0.85, (DX + 600, -760), c=1.0)
    room = m("SUBTRACT", 0.46, m("MULTIPLY", m("MULTIPLY", P["dot_max"], 0.5, (DX + 500, -800)), smul, (DX + 550, -800)),
             (DX + 600, -800))
    sc_ = m("MULTIPLY", m("MULTIPLY", P["dot_scatter"], 2.0, (DX + 550, -700)), m("MAXIMUM", room, 0.0, (DX + 600, -840)),
            (DX + 600, -700))
    jo = vec(m("MULTIPLY", m("SUBTRACT", JN[0], 0.5, (DX + 650, -620)), sc_, (DX + 700, -620)),
             m("MULTIPLY", m("SUBTRACT", JN[1], 0.5, (DX + 650, -680)), sc_, (DX + 700, -680)), 0.0, (DX + 750, -650))
    ch3 = vmath(N, (DX + 700, -800), "ADD"); L.new(ch2.outputs[0], ch3.inputs[0]); L.new(jo, ch3.inputs[1])
    ch4 = vmath(N, (DX + 720, -800), "MULTIPLY"); L.new(ch3.outputs[0], ch4.inputs[0]); L.new(QI, ch4.inputs[1])
    cen = vmath(N, (DX + 750, -800), "SCALE"); L.new(ch4.outputs[0], cen.inputs[0]); L.new(Cpx, cen.inputs["Scale"])
    loc_ = vmath(N, (DX + 900, -800), "SUBTRACT"); L.new(PIXF, loc_.inputs[0]); L.new(cen.outputs[0], loc_.inputs[1])
    uv = vmath(N, (DX + 900, -1000), "DIVIDE", label="Dot UV"); L.new(cen.outputs[0], uv.inputs[0]); L.new(RESV, uv.inputs[1])
    pre = blur(COL, m("MULTIPLY", Cpx, 0.5, (DX + 900, -1150)), (DX + 1050, -1150))
    pz = new(N, "CompositorNodePosterize", (DX + 1100, -1300), "Posterize")
    pz.inputs["Steps"].default_value = 10.0
    L.new(pre, pz.inputs["Image"])
    pre = mixc("MIX", P["posterize"], pre, pz.outputs[0], (DX + 1150, -1150))
    uvz = vmath(N, (DX + 1050, -1000), "ADD"); L.new(uv.outputs[0], uvz.inputs[0])
    uvz.inputs[1].default_value = (0.0, 0.0, 1.0)      # Map UV reads Z as the sample's alpha
    smp = new(N, "CompositorNodeMapUV", (DX + 1250, -1050), "Dot Sample"); L.new(pre, smp.inputs["Image"]); L.new(uvz.outputs[0], smp.inputs["UV"])
    smm = new(N, "CompositorNodeMapUV", (DX + 1250, -1250), "Dot Mask Sample"); L.new(Mimg, smm.inputs["Image"]); L.new(uvz.outputs[0], smm.inputs["UV"])
    S = smp.outputs[0]
    Mc = sep(smm.outputs[0], (DX + 1450, -1250))[0]
    lum = new(N, "CompositorNodeRGBToBW", (DX + 1450, -1050)); L.new(S, lum.inputs[0])
    span = m("SUBTRACT", P["dot_max"], P["dot_min"], (DX + 1450, -900))
    # biggest dots in the mid-tones, small in deep shadow, gone in the highlights (fade below)
    bell = m("ABSOLUTE", m("SUBTRACT", lum.outputs[0], 0.5, (DX + 1500, -980)), loc=(DX + 1550, -980))
    bell = m("MULTIPLY_ADD", bell, -1.8, (DX + 1580, -980), c=1.0, clamp=True)
    r = m("MULTIPLY_ADD", bell, span, (DX + 1600, -950), c=P["dot_min"])
    r = m("MULTIPLY", r, smul, (DX + 1700, -950), clamp=True)                       # stardust / bubbles: random size
    r = m("MULTIPLY", r, 0.5, (DX + 1750, -950))
    # shape test in units of the dot radius: u = local / (cell * r)
    rpx = m("MAXIMUM", m("MULTIPLY", r, Cpx, (DX + 1750, -1000)), 0.35, (DX + 1850, -1000))
    rinv = m("DIVIDE", 1.0, rpx, (DX + 1950, -1000))
    uv_ = vmath(N, (DX + 2050, -800), "SCALE"); L.new(loc_.outputs[0], uv_.inputs[0]); L.new(rinv, uv_.inputs["Scale"])
    us = new(N, "ShaderNodeSeparateXYZ", (DX + 2200, -800)); L.new(uv_.outputs[0], us.inputs[0])
    ux, uy = us.outputs[0], us.outputs[1]
    ax = m("ABSOLUTE", ux, loc=(DX + 2350, -750)); ay = m("ABSOLUTE", uy, loc=(DX + 2350, -850))
    ulen = vmath(N, (DX + 2350, -950), "LENGTH"); L.new(uv_.outputs[0], ulen.inputs[0])
    d_circle = sock(ulen.outputs, "Value")
    d_square = m("MULTIPLY", m("MAXIMUM", ax, ay, (DX + 2500, -750)), 1.12, (DX + 2650, -750))
    d_diamond = m("MULTIPLY", m("ADD", ax, ay, (DX + 2500, -850)), 0.78, (DX + 2650, -850))
    sq = m("ADD", m("SQRT", ax, loc=(DX + 2500, -950)), m("SQRT", ay, loc=(DX + 2500, -1050)), (DX + 2650, -950))
    d_star = m("MULTIPLY", m("MULTIPLY", sq, sq, (DX + 2800, -950)), 0.8, (DX + 2950, -950))
    # heart: lift the sides by sqrt|x| -> two lobes on top, a point at the bottom
    hy = m("MULTIPLY_ADD", uy, 1.15, (DX + 2500, -1150), c=0.28)
    hy = m("SUBTRACT", hy, m("MULTIPLY", m("SQRT", ax, loc=(DX + 2350, -1250)), 0.62, (DX + 2500, -1250)), (DX + 2650, -1150))
    hv = new(N, "ShaderNodeCombineXYZ", (DX + 2800, -1150)); L.new(m("MULTIPLY", ux, 1.05, (DX + 2650, -1300)), hv.inputs[0]); L.new(hy, hv.inputs[1])
    hl = vmath(N, (DX + 2950, -1150), "LENGTH"); L.new(hv.outputs[0], hl.inputs[0])
    d_heart = m("MULTIPLY", sock(hl.outputs, "Value"), 1.05, (DX + 3100, -1150))
    # ring (soap bubble): a band between 0.43 and 1.0 of the radius
    d_ring = m("MULTIPLY", m("ABSOLUTE", m("SUBTRACT", d_circle, 0.72, (DX + 2500, -1400)), loc=(DX + 2650, -1400)), 3.5, (DX + 2800, -1400))
    # five-petal flower: radius swings with |cos(2.5 angle)|, one petal pointing up
    ang = m("ARCTAN2", uy, ux, (DX + 2500, -1550))
    ang = m("MULTIPLY_ADD", JN[0], 1.2566, (DX + 2550, -1600), c=ang)                 # each flower turned at random
    pet = m("ABSOLUTE", m("COSINE", m("MULTIPLY_ADD", ang, 2.5, (DX + 2650, -1550), c=-3.926991), loc=(DX + 2800, -1550)), loc=(DX + 2950, -1550))
    pet = m("MULTIPLY_ADD", m("SQRT", pet, loc=(DX + 3100, -1550)), 0.55, (DX + 3250, -1550), c=0.45)
    d_flower = m("DIVIDE", d_circle, pet, (DX + 3400, -1550))
    # pointy-top hexagon (tiles with the honeycomb rows)
    d_hexagon = m("MULTIPLY", m("MAXIMUM", m("MULTIPLY_ADD", ay, 0.866, (DX + 2500, -1700), c=m("MULTIPLY", ax, 0.5, (DX + 2350, -1700))),
                                  ax, (DX + 2650, -1700)), 1.04, (DX + 2800, -1700))
    dsh = m("MULTIPLY", d_circle, P["shape_circle"], (DX + 3100, -700))
    for i, (dd, key) in enumerate(((d_square, "shape_square"), (d_diamond, "shape_diamond"),
                                   (d_star, "shape_star"), (d_heart, "shape_heart"), (d_ring, "shape_ring"),
                                   (d_flower, "shape_flower"), (d_hexagon, "shape_hexagon"))):
        dsh = m("MULTIPLY_ADD", dd, P[key], (DX + 3250 + i * 120, -700), c=dsh)
    aa = m("MULTIPLY_ADD", P["dot_soft"], 0.9, (DX + 2050, -1050), c=m("MULTIPLY", 0.8, rinv, (DX + 1950, -1100)))
    # ring and petal valleys have steeper distance fields: widen their edge band so small ones don't shimmer
    aak = m("MULTIPLY_ADD", P["shape_ring"], 2.5, (DX + 2050, -1150), c=m("MULTIPLY_ADD", P["shape_flower"], 1.2, (DX + 1950, -1150), c=1.0))
    aa = m("MULTIPLY", aa, aak, (DX + 2150, -1100))
    r0 = m("SUBTRACT", 1.0, aa, (DX + 4400, -950))
    r1 = m("ADD", 1.0, aa, (DX + 4400, -1100))
    dot = smooth(dsh, r0, r1, (DX + 3950, -900), invert=True)
    dot.node.name = dot.node.label = "Dot Shape"
    wn = new(N, "ShaderNodeTexWhiteNoise", (DX + 600, -1400)); wn.noise_dimensions = "4D"
    L.new(cell.outputs[0], wn.inputs["Vector"]); L.new(P["seed"], wn.inputs["W"])
    ramp = new(N, "ShaderNodeValToRGB", (DX + 800, -1400), "Dot Palette")
    ramp.color_ramp.interpolation = "CONSTANT"
    els = ramp.color_ramp.elements
    stops = [(0.0, "#FFFFFF"), (0.45, "#FF8FD8"), (0.7, "#7FE3FF"), (0.88, "#B98CFF")]
    while len(els) < len(stops):
        els.new(0.5)
    for e, (p_, h) in zip(els, stops):
        e.position = p_
        e.color = (*srgb(h), 1.0)
    L.new(wn.outputs["Value"], ramp.inputs[0])
    sb = mixc("SCREEN", 0.45, S, (1.0, 1.0, 1.0, 1.0), (DX + 1600, -1300))
    dotc = mixc("MIX", P["dot_palette"], sb, ramp.outputs[0], (DX + 1800, -1300))
    # rainbow: each dot takes a pastel hue from a diagonal band that drifts over time
    duv = xyz(uv.outputs[0], (DX + 1100, -1500))
    rh = m("MULTIPLY_ADD", duv[0], 0.8, (DX + 1250, -1500), c=m("MULTIPLY", duv[1], 1.6, (DX + 1250, -1550)))
    rh = m("ADD", rh, m("MULTIPLY", m("MULTIPLY", FRAME, P["dot_speed"], (DX + 1250, -1600)), 0.004, (DX + 1350, -1600)), (DX + 1400, -1500))
    rh = m("FRACT", m("MULTIPLY_ADD", P["seed"], 0.013, (DX + 1450, -1550), c=rh), loc=(DX + 1550, -1500))
    rb = cramp("Rainbow", [(0.0, "#FF5CB0"), (0.17, "#FF9A5C"), (0.33, "#FFDC4A"), (0.5, "#52E59A"), (0.67, "#5CADFF"), (0.83, "#9A6BFF"), (1.0, "#FF5CB0")], rh, (DX + 1650, -1500))
    dotc = mixc("MIX", P["dot_rainbow"], dotc, rb, (DX + 1900, -1300))
    W1 = (1.0, 1.0, 1.0, 1.0)
    # bubble: a small white glint at the upper left of each ring (also inside it, so it reads as a sphere)
    gv = vec(m("ADD", ux, 0.36, (DX + 3600, -1800)), m("SUBTRACT", uy, 0.36, (DX + 3600, -1850)), 0.0, (DX + 3700, -1800))
    gl_ = new(N, "ShaderNodeVectorMath", (DX + 3800, -1800)); gl_.operation = "LENGTH"; L.new(gv, gl_.inputs[0])
    bgl = m("MULTIPLY", smooth(sock(gl_.outputs, "Value"), 0.24, 0.1, (DX + 3900, -1800)), P["shape_ring"], (DX + 4000, -1800))
    # flower: white centre
    fce = m("MULTIPLY", smooth(d_circle, 0.3, 0.16, (DX + 3900, -1900)), P["shape_flower"], (DX + 4000, -1900))
    # hexagon: bevel highlight along the upper-left edges
    bev = m("MULTIPLY", smooth(dsh, 0.55, 0.88, (DX + 3900, -2000)),
            smooth(m("SUBTRACT", uy, ux, (DX + 3800, -2050)), 0.05, 0.55, (DX + 3900, -2050)), (DX + 4000, -2000))
    bev = m("MULTIPLY", m("MULTIPLY", bev, P["shape_hexagon"], (DX + 4100, -2000)), 0.75, (DX + 4200, -2000))
    hil = m("MAXIMUM", m("MAXIMUM", bgl, fce, (DX + 4200, -1850)), bev, (DX + 4300, -1900))
    dotc = mixc("MIX", m("MULTIPLY", hil, 0.9, (DX + 4350, -1900)), dotc, W1, (DX + 4400, -1300))
    # the glint sits partly inside the hollow ring, so it also has to count as dot coverage
    dot = m("MAXIMUM", dot, bgl, (DX + 4450, -900))
    # LED shimmer: slow noise over (cell, time)
    nz = new(N, "ShaderNodeTexNoise", (DX + 600, -1650)); nz.noise_dimensions = "4D"
    cs = vmath(N, (DX + 450, -1650), "SCALE"); L.new(cell.outputs[0], cs.inputs[0]); cs.inputs["Scale"].default_value = 0.37
    L.new(cs.outputs[0], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 0.0
    tw_t = m("MULTIPLY", FRAME, P["dot_speed"], (DX + 300, -1750))
    tw_t = m("MULTIPLY_ADD", tw_t, 0.08, (DX + 450, -1750), c=P["seed"])
    L.new(tw_t, nz.inputs["W"])
    twc = m("SUBTRACT", nz.outputs["Factor"], 0.5, (DX + 800, -1650))
    twc = m("MULTIPLY", twc, 3.0, (DX + 950, -1650))
    tw = m("MULTIPLY_ADD", twc, P["dot_twinkle"], (DX + 1100, -1650), c=1.0)
    tw = m("MAXIMUM", tw, 0.0, (DX + 1250, -1650))
    if VID:      # footage has no lit frosted cap: start the fade lower so the brighter third stays clean
        fade = smooth(lum.outputs[0], m("MULTIPLY", P["dot_fade_lo"], 0.68, (DX + 1450, -1150)),
                      m("MULTIPLY", P["dot_fade_hi"], 0.72, (DX + 1450, -1200)), (DX + 1600, -1100), invert=True)
    else:
        fade = smooth(lum.outputs[0], P["dot_fade_lo"], P["dot_fade_hi"], (DX + 1600, -1100), invert=True)
    st = m("MULTIPLY", dot, Mc, (DX + 2200, -900))
    st = m("MULTIPLY", st, fade, (DX + 2250, -800))
    st = m("MULTIPLY", st, CORE, (DX + 2300, -800))
    st = m("MULTIPLY", st, MFX, (DX + 2350, -900))
    st = m("MULTIPLY", st, P["dot_opacity"], (DX + 2500, -900))
    if VID:
        st = m("MULTIPLY", st, 0.65, (DX + 2550, -950))
    st = m("MULTIPLY", st, tw, (DX + 2650, -900), clamp=True)
    gap = m("SUBTRACT", 1.0, dot, (DX + 2200, -700))
    gap = m("MULTIPLY", gap, Mc, (DX + 2350, -700))
    gap = m("MULTIPLY", gap, fade, (DX + 2400, -650))
    gap = m("MULTIPLY", gap, CORE, (DX + 2450, -650))
    gap = m("MULTIPLY", gap, P["dot_gap"], (DX + 2500, -700))
    gapc = mixc("MIX", 0.3, (0.82, 0.8, 0.95, 1.0), C["shadow_color"], (DX + 2600, 100))
    COL = mixc("MULTIPLY", gap, COL, gapc, (DX + 2700, 0))
    COL = mixc("SCREEN", st, COL, dotc, (DX + 2900, 0))
    # screen washes yellow / mint out on lilac: rainbow dots also paint their hue on directly
    COL = mixc("MIX", m("MULTIPLY", m("MULTIPLY", st, P["dot_rainbow"], (DX + 2900, 250)), 0.6, (DX + 3000, 250)), COL, rb,
               (DX + 3050, 0))
    # rainbow also tints the crystal body with the same drifting bands (soft-light keeps the shading)
    PXY = xyz(PIXF, (DX + 2700, 400))
    NXY = xyz(NRM, (DX + 2700, 550))
    bh = m("MULTIPLY_ADD", NXY[0], 0.8, (DX + 2800, 1000), c=m("MULTIPLY", NXY[1], 1.6, (DX + 2800, 1050)))
    bh = m("ADD", bh, m("MULTIPLY", m("MULTIPLY", FRAME, P["dot_speed"], (DX + 2850, 1100)), 0.004, (DX + 2900, 1100)), (DX + 2950, 1000))
    bh = m("FRACT", m("MULTIPLY_ADD", P["seed"], 0.013, (DX + 3000, 1050), c=bh), loc=(DX + 3050, 1000))
    brb = cramp("Rainbow Body", [(0.0, "#FF5CB0"), (0.17, "#FF9A5C"), (0.33, "#FFDC4A"), (0.5, "#52E59A"), (0.67, "#5CADFF"), (0.83, "#9A6BFF"), (1.0, "#FF5CB0")], bh, (DX + 3150, 1000))
    # surfaces under Keep Colour (e.g. a signature jacket) are left out of the body-wide recolours
    MSUB = MFX if KEEPM is None else m("MULTIPLY", MFX, m("SUBTRACT", 1.0, KEEPM, (DX + 3100, 900)), (DX + 3150, 900))
    btint = m("MULTIPLY", m("MULTIPLY", P["dot_rainbow"], MSUB, (DX + 3200, 950)), 0.35, (DX + 3300, 950))
    COL = mixc("COLOR", btint, COL, brb, (DX + 3350, 0))
    # hologram: fine scan lines, a rainbow sheen sliding through the crystal and a slow scan bar
    scm = m("MULTIPLY", P["scanline"], MSUB, (DX + 2800, 300))
    if VID:      # footage already has its own texture: a lighter hologram keeps the face readable
        scm = m("MULTIPLY", scm, 0.6, (DX + 2850, 300))
    sl = m("SINE", m("MULTIPLY", m("DIVIDE", PXY[1], m("MULTIPLY", RS, m("MAXIMUM", m("MULTIPLY", P["dot_px"], 0.6, (DX + 2650, 500)), 6.0, (DX + 2700, 500)), (DX + 2750, 450)), (DX + 2850, 450)), 6.283185, (DX + 2950, 450)), loc=(DX + 3050, 450))
    sl = m("MULTIPLY", m("MULTIPLY_ADD", sl, 0.5, (DX + 3150, 450), c=0.5), scm, (DX + 3250, 450))
    COL = mixc("MULTIPLY", m("MULTIPLY", sl, 0.38, (DX + 3350, 450)), COL, (0.55, 0.5, 0.85, 1.0), (DX + 3450, 0))
    hlum = new(N, "CompositorNodeRGBToBW", (DX + 2900, 650)); L.new(COL, hlum.inputs[0])
    # blurred, so flat cel shading (anime clips) gives smooth bands instead of hard steps
    hlb = sep(blur(grey(hlum.outputs[0], (DX + 2950, 750)), m("MULTIPLY", RS, 14.0, (DX + 2950, 800)), (DX + 3000, 750)), (DX + 3050, 750))[0]
    hh = m("MULTIPLY_ADD", NXY[1], 2.6, (DX + 3000, 650), c=m("MULTIPLY", hlb, 1.4, (DX + 3000, 700)))
    scb = scm
    if VID:      # broad bands stay off bright skin so the face doesn't wash out
        scb = m("MULTIPLY", scm, m("MULTIPLY_ADD", hlb, -0.5, (DX + 3100, 750), c=1.0), (DX + 3150, 750))
    hh = m("FRACT", m("SUBTRACT", hh, m("MULTIPLY", FRAME, 0.008, (DX + 3050, 750)), (DX + 3100, 650)), loc=(DX + 3200, 650))
    hcol = cramp("Holo Rainbow", [(0.0, "#FF7FC4"), (0.17, "#FFAE80"), (0.33, "#FFE680"), (0.5, "#80EDB4"), (0.67, "#80C4FF"), (0.83, "#AE8CFF"), (1.0, "#FF7FC4")], hh, (DX + 3300, 650))
    COL = mixc("MIX", m("MULTIPLY", scb, 0.38, (DX + 3400, 600)), COL, hcol, (DX + 3550, 0))
    COL = mixc("SCREEN", m("MULTIPLY", scb, 0.25, (DX + 3400, 550)), COL, hcol, (DX + 3600, 0))
    bar = m("FRACT", m("MULTIPLY_ADD", FRAME, -0.006, (DX + 3300, 850), c=NXY[1]), loc=(DX + 3400, 850))
    bar = m("ABSOLUTE", m("MULTIPLY_ADD", bar, 2.0, (DX + 3450, 850), c=-1.0), loc=(DX + 3500, 850))     # soft pulse, no edge
    bar = smooth(bar, 0.86, 1.0, (DX + 3550, 850))
    COL = mixc("ADD", m("MULTIPLY", m("MULTIPLY", bar, scm, (DX + 3600, 850)), 0.22, (DX + 3700, 850)), COL,
               (1.0, 1.0, 1.0, 1.0), (DX + 3650, 0))

    # ------------------------------------------------------------------ 4 twinkle stars + glitter pixels
    SX = DX + 3900
    G = px("spark_px", (SX, -900))
    ginv = m("DIVIDE", 1.0, G, (SX + 150, -900))
    v = vmath(N, (SX + 300, -900), "SCALE"); L.new(PIXF, v.inputs[0]); L.new(ginv, v.inputs["Scale"])
    vo = new(N, "ShaderNodeTexVoronoi", (SX + 450, -900)); vo.voronoi_dimensions = "3D"
    vo.inputs["Scale"].default_value = 1.0
    vo.inputs["Randomness"].default_value = 1.0
    vv = vmath(N, (SX + 400, -1100), "ADD"); L.new(v.outputs[0], vv.inputs[0])
    sz = new(N, "ShaderNodeCombineXYZ", (SX + 250, -1150)); L.new(P["seed"], sz.inputs[2])
    L.new(sz.outputs[0], vv.inputs[1])
    L.new(vv.outputs[0], vo.inputs["Vector"])
    vp = vmath(N, (SX + 650, -1000), "SUBTRACT"); L.new(vv.outputs[0], vp.inputs[0]); L.new(vo.outputs["Position"], vp.inputs[1])
    lp = vmath(N, (SX + 800, -1000), "SCALE"); L.new(vp.outputs[0], lp.inputs[0]); L.new(G, lp.inputs["Scale"])
    lxy = new(N, "ShaderNodeSeparateXYZ", (SX + 950, -1000)); L.new(lp.outputs[0], lxy.inputs[0])
    lx = m("ABSOLUTE", lxy.outputs[0], loc=(SX + 1100, -950))
    ly = m("ABSOLUTE", lxy.outputs[1], loc=(SX + 1100, -1100))
    rr = sep(vo.outputs["Color"], (SX + 650, -1300))
    sdens = m("MULTIPLY", P["spark_density"], 0.6, (SX + 700, -1350)) if VID else P["spark_density"]
    sel = m("LESS_THAN", rr[0], sdens, (SX + 850, -1300))
    rate = m("ADD", rr[2], 0.6, (SX + 850, -1450))
    ph = m("MULTIPLY", FRAME, rate, (SX + 1000, -1450))
    ph = m("MULTIPLY", ph, P["spark_speed"], (SX + 1150, -1450))
    ph = m("MULTIPLY_ADD", ph, 0.045, (SX + 1300, -1450), c=rr[1])
    ph = m("MULTIPLY", ph, 6.283185, (SX + 1450, -1450))
    stw = m("SINE", ph, loc=(SX + 1600, -1450))
    stw = m("MAXIMUM", stw, 0.0, (SX + 1750, -1450))
    stw = m("POWER", stw, 3.0, (SX + 1900, -1450))
    Lsz = px("spark_len", (SX + 1000, -1600))
    Lsz = m("MULTIPLY", Lsz, m("ADD", rr[2], 0.5, (SX + 1150, -1700)), (SX + 1300, -1600))
    hth = m("MULTIPLY_ADD", P["shape_star"], -0.13, (SX + 1000, -1850), c=0.88)     # Starry: 25 % hero glints
    hero = m("MULTIPLY_ADD", m("GREATER_THAN", rr[1], hth, (SX + 1150, -1800)), 1.4, (SX + 1300, -1800), c=1.0)
    Lsz = m("MULTIPLY", Lsz, hero, (SX + 1400, -1650))
    Lsz = m("MULTIPLY", Lsz, m("MULTIPLY_ADD", stw, 0.6, (SX + 2050, -1600), c=0.4), (SX + 2200, -1600))
    Lsz = m("MAXIMUM", Lsz, 0.5, (SX + 2350, -1600))
    W = m("MULTIPLY", RS, 1.3, (SX + 1100, -1250))

    def ray(a, b, loc):
        t = m("DIVIDE", a, Lsz, loc)
        t = m("SUBTRACT", 1.0, t, (loc[0] + 120, loc[1]), clamp=True)
        t = m("POWER", t, 2.0, (loc[0] + 240, loc[1]))
        w = m("DIVIDE", b, W, (loc[0], loc[1] - 100))
        w = m("SUBTRACT", 1.0, w, (loc[0] + 120, loc[1] - 100), clamp=True)
        return m("MULTIPLY", t, w, (loc[0] + 360, loc[1]))

    rh = ray(lx, ly, (SX + 2500, -950))
    rv = ray(ly, lx, (SX + 2500, -1150))
    lnn = vmath(N, (SX + 950, -1250), "LENGTH"); L.new(lp.outputs[0], lnn.inputs[0])
    core_r = m("MINIMUM", m("MULTIPLY", Lsz, 0.4, (SX + 2400, -1350)), m("MULTIPLY", RS, 3.0, (SX + 2400, -1400)), (SX + 2500, -1350))
    core = m("DIVIDE", sock(lnn.outputs, "Value"), core_r, (SX + 2650, -1350))
    core = m("SUBTRACT", 1.0, core, (SX + 2800, -1350), clamp=True)
    core = m("POWER", core, 1.5, (SX + 2950, -1350))
    star = m("MAXIMUM", rh, rv, (SX + 3000, -1000))
    star = m("MAXIMUM", star, core, (SX + 3150, -1000))
    star = m("MULTIPLY", star, stw, (SX + 3300, -1000))
    star = m("MULTIPLY", star, sel, (SX + 3450, -1000))
    star = m("MULTIPLY", star, MFX, (SX + 3600, -1000))
    star = m("MULTIPLY", star, P["spark"], (SX + 3750, -1000))
    # single-pixel glitter, re-rolled every second frame
    gp = m("MAXIMUM", m("MULTIPLY", RS, 2.0, (SX + 150, -1900)), 1.5, (SX + 300, -1900))
    gq = vmath(N, (SX + 450, -1900), "SCALE"); L.new(PIXF, gq.inputs[0]); L.new(m("DIVIDE", 1.0, gp, (SX + 300, -2000)), gq.inputs["Scale"])
    gfl = vmath(N, (SX + 600, -1900), "FLOOR"); L.new(gq.outputs[0], gfl.inputs[0])
    gwn = new(N, "ShaderNodeTexWhiteNoise", (SX + 800, -1900)); gwn.noise_dimensions = "4D"
    L.new(gfl.outputs[0], gwn.inputs["Vector"])
    gw = m("FLOOR", m("MULTIPLY", FRAME, 0.5, (SX + 600, -2100)), loc=(SX + 750, -2100))
    L.new(m("ADD", gw, P["seed"], (SX + 900, -2100)), gwn.inputs["W"])
    gth = m("SUBTRACT", 1.0, P["glitter_density"], (SX + 900, -2000))
    gsel = m("GREATER_THAN", gwn.outputs["Value"], gth, (SX + 1050, -1900))
    gl = m("MULTIPLY", gsel, MFX, (SX + 1200, -1900))
    glum = new(N, "CompositorNodeRGBToBW", (SX + 1050, -2200)); L.new(COL, glum.inputs[0])
    gl = m("MULTIPLY", gl, smooth(glum.outputs[0], 0.45, 0.7, (SX + 1200, -2200)), (SX + 1300, -2000))
    gl = m("MULTIPLY", gl, P["glitter"], (SX + 1350, -1900))
    gls = sep(blur(grey(gl, (SX + 1450, -2000)), m("MULTIPLY", RS, 0.7, (SX + 1450, -2100)), (SX + 1600, -2000)), (SX + 1750, -2000))[0]
    gl = m("MULTIPLY", gls, 1.6, (SX + 1900, -2000))
    spk = m("ADD", star, gl, (SX + 3900, -1000))
    # soft bokeh glow around every glint
    sg_in = m("MULTIPLY_ADD", gl, 0.5, (SX + 3800, -1250), c=star)
    sg = sep(blur(grey(sg_in, (SX + 3900, -1200)), px("spark_glow_px", (SX + 3750, -1300)), (SX + 4050, -1200)), (SX + 4200, -1200))[0]
    sg = m("MULTIPLY", sg, P["spark_glow"], (SX + 4350, -1200))
    spk = m("ADD", spk, sg, (SX + 4350, -1000))
    COL = mixc("ADD", spk, COL, (1.25, 1.25, 1.3, 1.0), (SX + 4500, 0))

    # ------------------------------------------------------------------ 5 over the background
    BX = SX + 4300
    nrm = new(N, "ShaderNodeSeparateXYZ", (BX - 400, 600)); L.new(NRM, nrm.inputs[0])
    lo = mixc("MIX", m("MULTIPLY", nrm.outputs[1], 2.0, (BX - 200, 800), clamp=True), C["bg_bottom"], C["bg_mid"], (BX, 700))
    hi = mixc("MIX", m("MULTIPLY_ADD", nrm.outputs[1], 2.0, (BX - 200, 600), c=-1.0, clamp=True), lo, C["bg_top"], (BX + 200, 700))
    hiy = m("GREATER_THAN", nrm.outputs[1], 0.5, (BX, 900))
    GRAD = mixc("MIX", hiy, lo, hi, (BX + 400, 700))
    BG = _backdrop(N, L, m, mixc, sep, smooth, cramp, xyz, vec, lighten, P, C, PIXF, NRM, RS, rs_xyz, rmax, FRAME,
                   GRAD, nrm, (BX - 3000, 3000))
    BG = mixc("MIX", P["bg_keep"], BG, ORIG_BG, (BX + 600, 700))
    OUT = mixc("MIX", KEEP_A, BG, COL, (BX + 800, 0))

    # ------------------------------------------------------------------ 6 soft white halo
    Aimg = grey(KEEP_A, (BX, -400))
    hpx = px("halo_px", (BX, -600))
    if VID:
        hpx = m("MULTIPLY", hpx, 1.2, (BX + 100, -650))
    hb = sep(blur(Aimg, hpx, (BX + 250, -400)), (BX + 450, -400))[0]
    out_a = m("SUBTRACT", 1.0, KEEP_A, (BX + 450, -600))
    halo = m("MULTIPLY", hb, out_a, (BX + 650, -400))
    halo = m("MULTIPLY", halo, 1.6, (BX + 800, -400), clamp=True)
    busy = m("MULTIPLY", m("ADD", P["bg_checker"], P["bg_stripes"], (BX + 800, -550)), 0.55, (BX + 850, -550))
    halo = m("MULTIPLY", halo, m("MAXIMUM", P["halo"], busy, (BX + 900, -550)), (BX + 950, -400))
    OUT = mixc("SCREEN", halo, OUT, C["frost_color"], (BX + 1100, 0))

    # ------------------------------------------------------------------ 7 bloom + fringe
    gla = new(N, "CompositorNodeGlare", (BX + 1300, 0), "Bloom")
    menu(gla.inputs["Type"], "Bloom")
    gla.inputs["Threshold"].default_value = 0.9
    gla.inputs["Size"].default_value = 0.6
    L.new(OUT, gla.inputs["Image"]); L.new(P["bloom"], gla.inputs["Strength"])
    ld = new(N, "CompositorNodeLensdist", (BX + 1550, 0), "Fringe")
    L.new(gla.outputs["Image"], ld.inputs["Image"]); L.new(P["fringe"], ld.inputs["Dispersion"])
    if "Fit" in ld.inputs:
        ld.inputs["Fit"].default_value = True
    # fringe only on the subject and its halo: background stars / stripes stay clean
    fm = sep(blur(grey(m("MAXIMUM", KEEP_A, halo, (BX + 1500, -250)), (BX + 1550, -250)), m("MULTIPLY", RS, 6.0, (BX + 1550, -300)),
                  (BX + 1600, -250)), (BX + 1650, -250))[0]
    fin = mixc("MIX", fm, gla.outputs["Image"], ld.outputs[0], (BX + 1650, 0))
    if CRISP is not None:      # the white sticker edge goes on last, so dots / bloom / halo can't dim it
        fin = mixc("MIX", CRISP, fin, (1.0, 1.0, 1.0, 1.0), (BX + 1700, 0))

    # transparent output: alpha = silhouette + halo
    ta = m("MAXIMUM", KEEP_A, halo, (BX + 1550, -400))
    ta = m("MAXIMUM", ta, m("SUBTRACT", 1.0, P["transparent"], (BX + 1400, -600)), (BX + 1700, -400))
    sa = new(N, "CompositorNodeSetAlpha", (BX + 1850, 0)); L.new(fin, sa.inputs["Image"]); L.new(ta, sa.inputs["Alpha"])
    menu(sa.inputs["Type"], "Replace Alpha", "REPLACE_ALPHA")
    go = new(N, "NodeGroupOutput", (BX + 2100, 0))
    L.new(sa.outputs[0], go.inputs[0])
    return ng



def _backdrop(N, L, m, mixc, sep, smooth, cramp, xyz, vec, lighten, P, C, PIXF, NRM, RS, rs_xyz, rmax, FRAME, GRAD,
              nrm, at):
    """Six patterned skies built from the palette's sky colours. Every pattern is computed; the P:bg_* weights
    (1 for the chosen backdrop, 0 otherwise) pick one. Sizes are pixels at 1920 px; patterns drift slowly."""
    X, Y = at
    pos = [X, Y]

    def at_():
        pos[1] -= 140
        if pos[1] < Y - 2800:
            pos[0] += 180
            pos[1] = Y
        return tuple(pos)

    def M(op, a, b=None, c=None, clamp=False):
        return m(op, a, b, at_(), c=c, clamp=clamp)

    WHITE = (1.0, 1.0, 1.0, 1.0)
    P_ = xyz(PIXF, at_())
    PX, PY = P_[0], P_[1]
    NY = nrm.outputs[1]

    def vgrad(top, mid, bot):
        lo = mixc("MIX", M("MULTIPLY", NY, 2.0, clamp=True), bot, mid, at_())
        hi = mixc("MIX", M("MULTIPLY_ADD", NY, 2.0, -1.0, clamp=True), lo, top, at_())
        return mixc("MIX", M("GREATER_THAN", NY, 0.5), lo, hi, at_())

    # 1 Sunburst: radial glow from the centre with soft slowly turning rays
    dx = M("DIVIDE", M("SUBTRACT", PX, M("MULTIPLY", rs_xyz.outputs[0], 0.5)), rmax)
    dy = M("DIVIDE", M("SUBTRACT", PY, M("MULTIPLY", rs_xyz.outputs[1], 0.5)), rmax)
    dl = new(N, "ShaderNodeVectorMath", at_()); dl.operation = "LENGTH"; L.new(vec(dx, dy, 0.0, at_()), dl.inputs[0])
    d = M("MULTIPLY", sock(dl.outputs, "Value"), 2.0)
    rad = mixc("MIX", smooth(d, 0.05, 0.8, at_()), lighten(C["bg_top"], 0.5, at_()), C["bg_mid"], at_())
    rad = mixc("MIX", smooth(d, 0.55, 1.3, at_()), rad, C["bg_bottom"], at_())
    ang = M("ARCTAN2", dy, dx)
    rays = M("SINE", M("ADD", M("MULTIPLY", ang, 12.0), M("MULTIPLY", FRAME, 0.006)))
    rays = M("MULTIPLY", smooth(rays, -0.1, 0.35, at_()), M("SUBTRACT", 1.0, smooth(d, 0.0, 1.4, at_())))
    rad = lighten(rad, M("MULTIPLY", rays, 0.2), at_())
    base = mixc("MIX", P["bg_sunburst"], GRAD, rad, at_())
    base.node.name = "BGSel:sunburst"

    # 2 Starry night: deep violet sky from the shadow tint + twinkling dots and a few four-point glints
    dark = mixc("MULTIPLY", 1.0, C["shadow_color"], (0.4, 0.4, 0.45, 1.0), at_())      # night even on light palettes
    sky = vgrad(mixc("MIX", 0.5, dark, (0.02, 0.015, 0.09, 1.0), at_()),
                mixc("MIX", 0.3, mixc("MULTIPLY", 1.0, C["shadow_color"], (0.75, 0.75, 0.8, 1.0), at_()), C["bg_mid"], at_()),
                lighten(C["bg_bottom"], 0.1, at_()))
    base = mixc("MIX", P["bg_night"], base, sky, at_())
    base.node.name = "BGSel:night"

    def cells(size_px, drift, layer):
        Gs = M("MULTIPLY", RS, size_px)
        v = new(N, "ShaderNodeVectorMath", at_()); v.operation = "SCALE"
        L.new(PIXF, v.inputs[0]); L.new(M("DIVIDE", 1.0, Gs), v.inputs["Scale"])
        off = vec(M("MULTIPLY_ADD", P["seed"], 0.37, layer * 11.3),
                  M("MULTIPLY_ADD", FRAME, drift, M("MULTIPLY", P["seed"], 0.61)), 0.0, at_())
        vv = new(N, "ShaderNodeVectorMath", at_()); vv.operation = "ADD"
        L.new(v.outputs[0], vv.inputs[0]); L.new(off, vv.inputs[1])
        vo = new(N, "ShaderNodeTexVoronoi", at_()); vo.voronoi_dimensions = "2D"
        vo.inputs["Scale"].default_value = 1.0
        vo.inputs["Randomness"].default_value = 0.6
        L.new(vv.outputs[0], vo.inputs["Vector"])
        rc = sep(vo.outputs["Color"], at_())
        return Gs, vv, vo, rc

    def glints(size_px, dens, layer):
        Gs, vv, vo, rc = cells(size_px, 0.0, layer)
        dpx = M("MULTIPLY", vo.outputs["Distance"], Gs)
        rr = M("MULTIPLY", M("MULTIPLY_ADD", rc[2], 1.4, 0.5), RS)
        dot = smooth(dpx, M("ADD", rr, RS), M("MULTIPLY", rr, 0.2), at_())
        vp = new(N, "ShaderNodeVectorMath", at_()); vp.operation = "SUBTRACT"
        L.new(vv.outputs[0], vp.inputs[0]); L.new(vo.outputs["Position"], vp.inputs[1])
        lxy = xyz(vp.outputs[0], at_())
        lx = M("ABSOLUTE", M("MULTIPLY", lxy[0], Gs)); ly = M("ABSOLUTE", M("MULTIPLY", lxy[1], Gs))
        Lr = M("MULTIPLY", RS, M("MULTIPLY_ADD", rc[2], 9.0, 6.0))
        W = M("MULTIPLY", RS, 1.1)

        def ray(a, b):
            t = M("POWER", M("SUBTRACT", 1.0, M("DIVIDE", a, Lr), clamp=True), 2.0)
            return M("MULTIPLY", t, M("SUBTRACT", 1.0, M("DIVIDE", b, W), clamp=True))
        hero = M("GREATER_THAN", rc[1], 0.86)
        st = M("MAXIMUM", dot, M("MULTIPLY", M("MAXIMUM", ray(lx, ly), ray(ly, lx)), hero))
        tw = M("SINE", M("MULTIPLY_ADD", FRAME, M("MULTIPLY_ADD", rc[2], 0.12, 0.05), M("MULTIPLY", rc[1], 6.283185)))
        tw = M("MULTIPLY_ADD", M("MAXIMUM", tw, 0.0), 0.65, 0.35)
        return M("MULTIPLY", M("MULTIPLY", st, tw), M("LESS_THAN", rc[0], dens))

    stars = M("MAXIMUM", glints(42.0, 0.55, 1.0), M("MULTIPLY", glints(19.0, 0.3, 2.0), 0.6))
    stars = M("MULTIPLY", stars, M("MULTIPLY_ADD", NY, 0.6, 0.4))          # fewer stars near the horizon
    base = mixc("ADD", M("MULTIPLY", stars, P["bg_night"]), base, (1.0, 0.97, 1.0, 1.0), at_())
    base.node.name = "BGSel:night2"

    # 3 Dreamy clouds: two-tone fbm clouds drifting sideways
    cv = new(N, "ShaderNodeVectorMath", at_()); cv.operation = "SCALE"
    L.new(PIXF, cv.inputs[0]); L.new(M("DIVIDE", 1.0, M("MULTIPLY", RS, 520.0)), cv.inputs["Scale"])
    cva = new(N, "ShaderNodeVectorMath", at_()); cva.operation = "ADD"
    L.new(cv.outputs[0], cva.inputs[0]); L.new(vec(M("MULTIPLY", FRAME, 0.0016), 0.0, 0.0, at_()), cva.inputs[1])
    nz = new(N, "ShaderNodeTexNoise", at_()); nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 3.0
    nz.inputs["Roughness"].default_value = 0.55
    L.new(cva.outputs[0], nz.inputs["Vector"]); L.new(M("MULTIPLY_ADD", P["seed"], 0.1, M("MULTIPLY", FRAME, 0.0008)), nz.inputs["W"])
    f = nz.outputs["Factor"]
    shade_ = lighten(mixc("MIX", 0.25, C["bg_mid"], C["shadow_color"], at_()), 0.2, at_())
    cl = mixc("MIX", M("MULTIPLY", smooth(f, 0.46, 0.58, at_()), 0.3), base, shade_, at_())
    cl = mixc("MIX", M("MULTIPLY", smooth(f, 0.5, 0.66, at_()), 0.92), cl, lighten(C["frost_color"], 0.5, at_()), at_())
    base = mixc("MIX", P["bg_clouds"], base, cl, at_())
    base.node.name = "BGSel:clouds"

    # 4 Y2K checker (64 px squares, alternate squares lifted towards white)
    s = M("MULTIPLY", RS, 96.0)
    ca = M("DIVIDE", 0.5, s)                                             # 1 px edge
    qx = smooth(M("ABSOLUTE", M("SUBTRACT", M("FRACT", M("DIVIDE", PX, s)), 0.5)), M("SUBTRACT", 0.25, ca), M("ADD", 0.25, ca), at_())
    qy = smooth(M("ABSOLUTE", M("SUBTRACT", M("FRACT", M("DIVIDE", PY, s)), 0.5)), M("SUBTRACT", 0.25, ca), M("ADD", 0.25, ca), at_())
    chk = M("SUBTRACT", M("ADD", qx, qy), M("MULTIPLY", M("MULTIPLY", qx, qy), 2.0))   # xor
    base = lighten(base, M("MULTIPLY", M("MULTIPLY", chk, 0.22), P["bg_checker"]), at_())
    base.node.name = "BGSel:checker"

    # 5 Candy stripes: diagonal, scrolling slowly
    t = M("SUBTRACT", M("DIVIDE", M("ADD", PX, PY), M("MULTIPLY", RS, 64.0)), M("MULTIPLY", FRAME, 0.01))
    tri = M("MULTIPLY", M("ABSOLUTE", M("SUBTRACT", M("FRACT", t), 0.5)), 2.0)
    aa = M("DIVIDE", 0.045, RS)
    stp = smooth(tri, M("SUBTRACT", 0.5, aa), M("ADD", 0.5, aa), at_())
    base = lighten(base, M("MULTIPLY", M("MULTIPLY", stp, 0.22), P["bg_stripes"]), at_())
    base.node.name = "BGSel:stripes"

    # 6 Bokeh lights: soft palette-coloured discs with a brighter rim, rising slowly (two depths)
    def bokeh(size_px, rise, layer, gain):
        Gs, vv, vo, rc = cells(size_px, rise, layer)
        dd = vo.outputs["Distance"]
        r = M("MULTIPLY_ADD", rc[0], 0.14, 0.13)
        disc = smooth(dd, r, M("SUBTRACT", r, 0.05), at_())
        rim = smooth(M("ABSOLUTE", M("SUBTRACT", dd, M("SUBTRACT", r, 0.03))), 0.035, 0.0, at_())
        shp = M("MULTIPLY", M("MULTIPLY_ADD", disc, 0.55, M("MULTIPLY", rim, 0.45)), M("LESS_THAN", rc[1], 0.6))
        col = lighten(cramp("BG Palette" if layer < 4 else "BG Palette 2",
                            [(0.0, "#FFFFFF"), (0.3, "#FF8FD8"), (0.6, "#7FE3FF"), (0.85, "#B98CFF")],
                            rc[2], at_(), "CONSTANT"), 0.35, at_())
        return M("MULTIPLY", shp, gain), col

    b1, c1 = bokeh(190.0, 0.0012, 3.0, 0.55)
    b2, c2 = bokeh(90.0, 0.0024, 4.0, 0.4)
    base = mixc("SCREEN", M("MULTIPLY", b1, P["bg_bokeh"]), base, c1, at_())
    base.node.name = "BGSel:bokeh"
    base = mixc("SCREEN", M("MULTIPLY", b2, P["bg_bokeh"]), base, c2, at_())
    base.node.name = "BGSel:bokeh2"
    return base


def apply_post_settings(scene, values=None):
    """Write settings (dict prop -> value, colours as linear RGB tuples) into the graph."""
    ng = scene_post(scene)
    if ng is None:
        return
    sync_canvas(scene)
    values = values or {}
    # a muted mix passes its first input through, so the backdrops not in use cost nothing to render
    for n in ng.nodes:
        if n.name.startswith("BGSel:"):
            key = "bg_" + n.name[6:].rstrip("2")
            if key in values:
                n.mute = values[key] < 0.5
    for k, v in values.items():
        n = ng.nodes.get("P:" + k) or ng.nodes.get("C:" + k)
        if n is None:
            continue
        if n.bl_idname == "CompositorNodeRGB":
            n.outputs[0].default_value = (*v[:3], 1.0)
        else:
            n.outputs[0].default_value = float(v)

def apply_palette(scene, cols, shadow=None, tint=None, frost=None):
    """Dot colours 1-4 into the dot ramp (constant interpolation keeps them crisp); the video crystal map
    follows the palette too: deep shadow -> shadow -> tint -> frost -> white."""
    ng = scene_post(scene)
    if ng is None:
        return
    for name in ("Dot Palette", "BG Palette", "BG Palette 2"):
        ramp = ng.nodes.get(name)
        if ramp is not None:
            for e, c in zip(ramp.color_ramp.elements, cols):
                e.color = (*c[:3], 1.0)
    def lift(c, k):
        return tuple(a + (1.0 - a) * k for a in tuple(c)[:3])
    cm = ng.nodes.get("Crystal Map")
    if cm is not None and shadow is not None:
        # starts at a milky shadow tint (never dark), holographic bands in the middle, frost -> white on top
        lilac = (0.456, 0.392, 0.871)                      # #B4A8F0: darks always separate from a pink sky
        sh2 = tuple(a * 0.5 + b * 0.5 for a, b in zip(tuple(shadow)[:3], lilac))
        for e, c in zip(cm.color_ramp.elements, (lift(sh2, 0.15), lift(sh2, 0.45), lift(cols[1], 0.3), tint,
                                                 lift(cols[2], 0.45), lift(tint, 0.65), lift(frost, 0.3))):
            e.color = (*tuple(c)[:3], 1.0)
    vn = ng.nodes.get("Video Nebula")
    if vn is not None and tint is not None:
        els = sorted(vn.color_ramp.elements, key=lambda e: e.position)
        for e, c in zip(els, (lift(cols[1], 0.35), tint, lift(cols[2], 0.35))):
            e.color = (*tuple(c)[:3], 1.0)


def apply_levels(scene):
    """Per-clip levels measured once at setup (no per-frame flicker): source black / white point and subject
    size for the fake lighting."""
    ng = scene_post(scene)
    lv = scene.get(TAG + "_levels")
    if ng is None or lv is None:
        return
    lo, hi, form = (float(x) for x in lv)
    n = ng.nodes.get("Crystal Contrast")
    if n is not None:
        n.inputs["From Min"].default_value = lo
        n.inputs["From Max"].default_value = hi
    n = ng.nodes.get("Form Size")
    if n is not None:
        n.outputs[0].default_value = form


def link_drivers(scene, names):
    """Drive the graph's Value nodes from scene.yumedot so keyframed settings animate in the compositor
    (plain single-property drivers: no Python needed, and the file still renders without the add-on)."""
    ng = scene_post(scene)
    if ng is None:
        return
    for k in names:
        n = ng.nodes.get("P:" + k)
        if n is None:
            continue
        path = f'nodes["P:{k}"].outputs[0].default_value'
        try:
            ng.driver_remove(path)
        except TypeError:
            pass
        fc = ng.driver_add(path)
        drv = fc.driver
        drv.type = "AVERAGE"
        v = drv.variables.new()
        v.type = "SINGLE_PROP"
        v.targets[0].id_type = "SCENE"
        v.targets[0].id = scene
        v.targets[0].data_path = f"{TAG}.{k}"


def revert_post(scene):
    ng = scene_post(scene)
    prev = scene.get(TAG + "_prev_comp")
    scene.compositing_node_group = bpy.data.node_groups.get(prev) if prev else None
    if TAG + "_prev_comp" in scene:
        del scene[TAG + "_prev_comp"]
    if ng is not None and ng.users <= 1:
        bpy.data.node_groups.remove(ng)
