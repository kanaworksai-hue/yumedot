# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""YumeDot crystal material (EEVEE).

A milky, pastel "candy crystal" look: the object's own colour is pastelised and tinted, shadows turn
cool lilac instead of dark, facing-away edges go frosted white, a thin-film band runs along the
silhouette, faint crystal cells and cracks sit inside, and a crisp white gloss catches the light.
Everything is an emission colour so the compositor sees exactly what the shader decided.

Settings are read inside the shader from the scene (Attribute node, VIEW_LAYER "yumedot.<prop>") with
baked fallbacks, so shared materials stay correct and files render the same without the add-on.
"""
import math as _m
import bpy
from .util import (TAG, CRYSTAL_GROUP, AOV_FX, AOV_KEEP, sock, new, iface, mix, mix_io, math, maprange, srgb)

VER = 6

# (name, default) — floats read from scene.yumedot.<name>
FLOATS = {
    "light_gain": 1.0,      # pi / key-light strength, set by the auto setup
    "shade_soft": 0.75,     # width of the soft light -> shadow transition
    "shadow_floor": 0.0,    # unused in v1, kept for presets
    "pastel": 0.18,          # how far colours are lifted towards white
    "saturation": 0.7,     # saturation multiplier of the object's colour
    "tint": 0.45,           # mix towards the tint colour
    "nebula": 0.5,         # pink / cyan / violet clouds inside the crystal core
    "nebula_scale": 2.2,
    "cracks": 0.12,         # thin white crystal fractures
    "frost": 0.8,           # milky white shell on faces turned away from the camera
    "edge_line": 0.9,       # crisp white line right at the silhouette
    "iridescence": 0.45,    # thin-film band along the silhouette
    "gloss": 0.9,           # crisp white highlight
    "keep_amount": 0.0,     # surfaces near keep_color keep their own colour (e.g. a character's signature jacket)
}
COLORS = {
    "tint_color": "#A99CFF",
    "shadow_color": "#6F5FE3",
    "frost_color": "#F7F3FF",
    "keep_color": "#F2C230",
}


def _attr(N, L, loc, name):
    a = new(N, "ShaderNodeAttribute", loc)
    a.attribute_type = "VIEW_LAYER"
    a.attribute_name = f"{TAG}.{name}"
    return a


def _build(ng):
    ng.nodes.clear()
    ng.interface.clear()
    iface(ng, "Albedo", "INPUT", "NodeSocketColor", (0.8, 0.8, 0.8, 1.0))
    iface(ng, "Shader", "OUTPUT", "NodeSocketShader")
    ng[TAG + "_ver"] = VER
    N, L = ng.nodes, ng.links
    gi = new(N, "NodeGroupInput", (-2600, 0))
    go = new(N, "NodeGroupOutput", (1800, 0))
    alb = gi.outputs["Albedo"]

    alive = _attr(N, L, (-2600, 900), "alive").outputs["Fac"]
    P = {}
    y = 1600
    for name, d in FLOATS.items():
        a = _attr(N, L, (-2400, y), name)
        m = math(N, (-2200, y), "SUBTRACT", b=d)
        L.new(a.outputs["Fac"], m.inputs[0])
        k = math(N, (-2050, y), "MULTIPLY_ADD", c=d)       # (attr - d) * alive + d
        L.new(m.outputs[0], k.inputs[0]); L.new(alive, k.inputs[1])
        P[name] = k.outputs[0]
        y -= 120
    C = {}
    for name, hexs in COLORS.items():
        a = _attr(N, L, (-2400, y), name)
        mx = mix(N, (-2200, y))
        f, A, B, R = mix_io(mx)
        L.new(alive, f)
        A.default_value = (*srgb(hexs), 1.0)
        L.new(a.outputs["Color"], B)
        C[name] = R
        y -= 160

    # ---------------------------------------------------------------- light
    dif = new(N, "ShaderNodeBsdfDiffuse", (-1900, -200))
    dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = new(N, "ShaderNodeShaderToRGB", (-1700, -200)); L.new(dif.outputs[0], s2r.inputs[0])
    bw = new(N, "ShaderNodeRGBToBW", (-1500, -200)); L.new(s2r.outputs["Color"], bw.inputs[0])
    dn = math(N, (-1350, -200), "MULTIPLY"); L.new(bw.outputs[0], dn.inputs[0]); L.new(P["light_gain"], dn.inputs[1])
    sh = maprange(N, (-1150, -200), 0.02, 0.77, smooth=True, label="Light")
    L.new(dn.outputs[0], sh.inputs["Value"])
    hi = math(N, (-1350, -350), "ADD", a=0.02); L.new(P["shade_soft"], hi.inputs[1])
    L.new(hi.outputs[0], sh.inputs["From Max"])
    SH = sh.outputs[0]

    # ---------------------------------------------------------------- pastel albedo
    sep = new(N, "ShaderNodeSeparateColor", (-1900, 300)); sep.mode = "HSV"; L.new(alb, sep.inputs[0])
    hd = math(N, (-1900, 500), "SUBTRACT", b=0.33); L.new(sep.outputs[0], hd.inputs[0])
    hda = math(N, (-1800, 500), "ABSOLUTE"); L.new(hd.outputs[0], hda.inputs[0])
    gh = maprange(N, (-1700, 550), 0.13, 0.05, smooth=True, label="Green Hue"); L.new(hda.outputs[0], gh.inputs["Value"])
    gs_ = maprange(N, (-1700, 650), 0.1, 0.28, smooth=True, label="Green Sat"); L.new(sep.outputs[1], gs_.inputs["Value"])
    GM = math(N, (-1550, 600), "MULTIPLY"); L.new(gh.outputs[0], GM.inputs[0]); L.new(gs_.outputs[0], GM.inputs[1])
    GM = GM.outputs[0]                       # 1 on clearly green surfaces (leaves, stems)
    # keep-colour mask: 1 where the albedo hue is close to keep_color (circular hue distance) and clearly coloured
    ksep = new(N, "ShaderNodeSeparateColor", (-2100, 900)); ksep.mode = "HSV"; L.new(C["keep_color"], ksep.inputs[0])
    KD0 = math(N, (-1900, 950), "SUBTRACT"); L.new(sep.outputs[0], KD0.inputs[0]); L.new(ksep.outputs[0], KD0.inputs[1])
    KD1 = math(N, (-1800, 950), "ADD", b=0.5); L.new(KD0.outputs[0], KD1.inputs[0])
    KD2 = math(N, (-1700, 950), "FRACT"); L.new(KD1.outputs[0], KD2.inputs[0])
    KD3 = math(N, (-1600, 950), "SUBTRACT", b=0.5); L.new(KD2.outputs[0], KD3.inputs[0])
    KD4 = math(N, (-1500, 950), "ABSOLUTE"); L.new(KD3.outputs[0], KD4.inputs[0])
    kh = maprange(N, (-1400, 950), 0.07, 0.035, smooth=True, label="Keep Hue"); L.new(KD4.outputs[0], kh.inputs["Value"])
    ks = maprange(N, (-1400, 1050), 0.25, 0.45, smooth=True, label="Keep Sat"); L.new(sep.outputs[1], ks.inputs["Value"])
    kv = maprange(N, (-1400, 1150), 0.2, 0.4, smooth=True, label="Keep Val"); L.new(sep.outputs[2], kv.inputs["Value"])
    KM = math(N, (-1250, 1000), "MULTIPLY"); L.new(kh.outputs[0], KM.inputs[0]); L.new(ks.outputs[0], KM.inputs[1])
    KM2 = math(N, (-1150, 1000), "MULTIPLY"); L.new(KM.outputs[0], KM2.inputs[0]); L.new(kv.outputs[0], KM2.inputs[1])
    KM3 = math(N, (-1050, 1000), "MULTIPLY", label="Keep Mask"); L.new(KM2.outputs[0], KM3.inputs[0]); L.new(P["keep_amount"], KM3.inputs[1])
    KM = KM3.outputs[0]
    KINV = math(N, (-950, 1000), "MULTIPLY_ADD", b=-1.0, c=1.0); L.new(KM, KINV.inputs[0]); KINV = KINV.outputs[0]
    hue = mix(N, (-1550, 450), dtype="FLOAT")
    hf_, hA, hB, HUE = mix_io(hue)
    hf2 = math(N, (-1650, 420), "MULTIPLY", b=0.6); L.new(GM, hf2.inputs[0]); L.new(hf2.outputs[0], hf_)
    L.new(sep.outputs[0], hA); hB.default_value = 0.44
    sat = math(N, (-1700, 300), "MULTIPLY"); L.new(sep.outputs[1], sat.inputs[0]); L.new(P["saturation"], sat.inputs[1])
    gsb = math(N, (-1600, 300), "MULTIPLY_ADD", b=0.6, c=1.0); L.new(GM, gsb.inputs[0])
    sat2 = math(N, (-1550, 300), "MULTIPLY"); L.new(sat.outputs[0], sat2.inputs[0]); L.new(gsb.outputs[0], sat2.inputs[1])
    ksat = mix(N, (-1500, 250), dtype="FLOAT")
    kf, kA, kB, KSAT = mix_io(ksat); L.new(KM, kf); L.new(sat2.outputs[0], kA); L.new(sep.outputs[1], kB)
    sat = ksat                                # mix node whose result is KSAT
    val = mix(N, (-1700, 150), dtype="FLOAT")
    vf, vA, vB, vR = mix_io(val); L.new(sep.outputs[2], vA); vB.default_value = 1.0
    kpa = math(N, (-1800, 100), "MULTIPLY_ADD", b=-0.7, c=1.0); L.new(KM, kpa.inputs[0])
    kpb = math(N, (-1750, 100), "MULTIPLY"); L.new(P["pastel"], kpb.inputs[0]); L.new(kpa.outputs[0], kpb.inputs[1])
    L.new(kpb.outputs[0], vf)
    comb = new(N, "ShaderNodeCombineColor", (-1500, 300)); comb.mode = "HSV"
    L.new(HUE, comb.inputs[0]); L.new(KSAT, comb.inputs[1]); L.new(vR, comb.inputs[2])
    tm = mix(N, (-1300, 300), label="Tint")
    tg = math(N, (-1400, 420), "MULTIPLY_ADD", b=-0.7, c=1.0); L.new(GM, tg.inputs[0])
    tf0 = math(N, (-1350, 470), "MULTIPLY"); L.new(P["tint"], tf0.inputs[0]); L.new(tg.outputs[0], tf0.inputs[1])
    tf = math(N, (-1350, 420), "MULTIPLY"); L.new(tf0.outputs[0], tf.inputs[0]); L.new(KINV, tf.inputs[1])
    f, A, B, PAST = mix_io(tm); L.new(tf.outputs[0], f); L.new(comb.outputs[0], A); L.new(C["tint_color"], B)

    # shadows go cool lilac, never dark
    shc = mix(N, (-1100, 400), "MULTIPLY", label="Shadow Colour")
    f, A, B, SHC = mix_io(shc); L.new(PAST, A); L.new(C["shadow_color"], B)
    ksh = math(N, (-1200, 500), "MULTIPLY_ADD", b=-0.65, c=1.0); L.new(KM, ksh.inputs[0]); L.new(ksh.outputs[0], f)
    lit = mix(N, (-900, 300), label="Lit")
    f, A, B, BASE0 = mix_io(lit); L.new(SH, f); L.new(SHC, A); L.new(PAST, B)
    # frosted cap: the part facing the key light goes milky white (clean area, the dots fade there)
    capm = maprange(N, (-1150, -50), 0.9, 1.06, smooth=True, label="Frost Cap"); L.new(dn.outputs[0], capm.inputs["Value"])
    capf = math(N, (-1000, -50), "MULTIPLY", b=0.35); L.new(capm.outputs[0], capf.inputs[0])
    capf2 = math(N, (-900, -50), "MULTIPLY"); L.new(capf.outputs[0], capf2.inputs[0]); L.new(P["frost"], capf2.inputs[1])
    cap = mix(N, (-800, 300), label="Frost Cap Mix")
    f, A, B, BASE = mix_io(cap); L.new(capf2.outputs[0], f); L.new(BASE0, A); L.new(C["frost_color"], B)

    # ---------------------------------------------------------------- nebula core and cracks
    tc = new(N, "ShaderNodeTexCoord", (-1900, -700))
    lw = new(N, "ShaderNodeLayerWeight", (-1900, -1300)); lw.inputs["Blend"].default_value = 0.5
    FAC = lw.outputs["Facing"]
    core = maprange(N, (-1250, -1150), 0.3, 0.75, 1.0, 0.0, smooth=True, label="Core")
    L.new(FAC, core.inputs["Value"])
    CORE = core.outputs[0]
    gsc = new(N, "ShaderNodeVectorMath", (-1700, -700)); gsc.operation = "SCALE"
    L.new(tc.outputs["Generated"], gsc.inputs[0]); L.new(P["nebula_scale"], gsc.inputs["Scale"])
    neb = new(N, "ShaderNodeTexNoise", (-1500, -700)); L.new(gsc.outputs[0], neb.inputs["Vector"])
    neb.inputs["Detail"].default_value = 3.0
    neb.inputs["Roughness"].default_value = 0.55
    neb.inputs["Distortion"].default_value = 0.6
    cr = new(N, "ShaderNodeValToRGB", (-1250, -650), "Nebula Colours")
    els = cr.color_ramp.elements
    stops = [(0.3, "#8C78F0"), (0.42, "#F5B8E8"), (0.52, "#C9B8FF"), (0.62, "#7FD8FF"), (0.72, "#F3EEFF")]
    while len(els) < len(stops):
        els.new(0.5)
    for e, (p_, h) in zip(els, stops):
        e.position = p_
        e.color = (*srgb(h), 1.0)
    L.new(neb.outputs["Factor"], cr.inputs[0])
    nf0 = math(N, (-1100, -800), "MULTIPLY"); L.new(P["nebula"], nf0.inputs[0]); L.new(CORE, nf0.inputs[1])
    knb = math(N, (-1100, -850), "MULTIPLY_ADD", b=-0.8, c=1.0); L.new(KM, knb.inputs[0])
    nf = math(N, (-1050, -800), "MULTIPLY"); L.new(nf0.outputs[0], nf.inputs[0]); L.new(knb.outputs[0], nf.inputs[1])
    fm = mix(N, (-700, 200), "OVERLAY", label="Nebula")
    f, A, B, B2 = mix_io(fm); L.new(nf.outputs[0], f); L.new(BASE, A); L.new(cr.outputs[0], B)
    csc = new(N, "ShaderNodeVectorMath", (-1700, -1000)); csc.operation = "SCALE"
    L.new(tc.outputs["Generated"], csc.inputs[0]); csc.inputs["Scale"].default_value = 6.0
    vor_e = new(N, "ShaderNodeTexVoronoi", (-1500, -1000)); vor_e.feature = "DISTANCE_TO_EDGE"
    L.new(csc.outputs[0], vor_e.inputs["Vector"]); vor_e.inputs["Randomness"].default_value = 0.9
    crk = maprange(N, (-1250, -1000), 0.0, 0.03, 1.0, 0.0, smooth=True, label="Cracks")
    L.new(vor_e.outputs["Distance"], crk.inputs["Value"])
    crk2 = math(N, (-1050, -1000), "MULTIPLY"); L.new(crk.outputs[0], crk2.inputs[0]); L.new(P["cracks"], crk2.inputs[1])
    cm = mix(N, (-500, 200), "SCREEN", label="Crack Lines")
    f, A, B, B3 = mix_io(cm); L.new(crk2.outputs[0], f); L.new(B2, A); B.default_value = (1, 1, 1, 1)

    # ---------------------------------------------------------------- frosted silhouette + thin film
    fr = maprange(N, (-1250, -1300), 0.45, 0.9, smooth=True, label="Frost Mask"); L.new(FAC, fr.inputs["Value"])
    fr2 = math(N, (-1050, -1300), "MULTIPLY"); L.new(fr.outputs[0], fr2.inputs[0]); L.new(P["frost"], fr2.inputs[1])
    frm = mix(N, (-300, 200), label="Frost")
    f, A, B, B4 = mix_io(frm); L.new(fr2.outputs[0], f); L.new(B3, A); L.new(C["frost_color"], B)

    obj = new(N, "ShaderNodeVectorMath", (-1700, -1550)); obj.operation = "SCALE"
    L.new(tc.outputs["Generated"], obj.inputs[0]); obj.inputs["Scale"].default_value = 2.5
    nz = new(N, "ShaderNodeTexNoise", (-1500, -1550)); L.new(obj.outputs[0], nz.inputs["Vector"])
    nz.inputs["Detail"].default_value = 1.0
    band = math(N, (-1250, -1450), "MULTIPLY_ADD", b=1.8); L.new(FAC, band.inputs[0])
    L.new(nz.outputs["Factor"], band.inputs[2])
    bfr = math(N, (-1100, -1450), "FRACT"); L.new(band.outputs[0], bfr.inputs[0])
    ir = new(N, "ShaderNodeValToRGB", (-900, -1450), "Thin Film")
    els = ir.color_ramp.elements
    stops = [(0.0, "#FFB6E6"), (0.22, "#FFE2C4"), (0.45, "#C4FFEE"), (0.68, "#AEE2FF"), (0.86, "#D9BBFF"), (1.0, "#FFB6E6")]
    while len(els) < len(stops):
        els.new(0.5)
    for e, (p, h) in zip(els, stops):
        e.position = p
        e.color = (*srgb(h), 1.0)
    L.new(bfr.outputs[0], ir.inputs[0])
    irm = maprange(N, (-1050, -1700), 0.12, 0.8, smooth=True, label="Film Mask"); L.new(FAC, irm.inputs["Value"])
    irm2 = math(N, (-850, -1700), "MULTIPLY"); L.new(irm.outputs[0], irm2.inputs[0]); L.new(P["iridescence"], irm2.inputs[1])
    im = mix(N, (-100, 200), label="Iridescence")
    f, A, B, B5 = mix_io(im); L.new(irm2.outputs[0], f); L.new(B4, A); L.new(ir.outputs[0], B)

    # ---------------------------------------------------------------- gloss
    gl = new(N, "ShaderNodeBsdfGlossy", (-1900, -1900)); gl.inputs["Roughness"].default_value = 0.18
    gl.inputs["Color"].default_value = (1, 1, 1, 1)
    g2r = new(N, "ShaderNodeShaderToRGB", (-1700, -1900)); L.new(gl.outputs[0], g2r.inputs[0])
    gbw = new(N, "ShaderNodeRGBToBW", (-1500, -1900)); L.new(g2r.outputs["Color"], gbw.inputs[0])
    gn = math(N, (-1350, -1900), "MULTIPLY"); L.new(gbw.outputs[0], gn.inputs[0]); L.new(P["light_gain"], gn.inputs[1])
    gs = maprange(N, (-1150, -1900), 0.6, 1.4, smooth=True, label="Gloss Mask"); L.new(gn.outputs[0], gs.inputs["Value"])
    gs2 = math(N, (-950, -1900), "MULTIPLY"); L.new(gs.outputs[0], gs2.inputs[0]); L.new(P["gloss"], gs2.inputs[1])
    gm = mix(N, (100, 200), "SCREEN", label="Gloss")
    f, A, B, OUT_PREV = mix_io(gm); L.new(gs2.outputs[0], f); L.new(B5, A); B.default_value = (1, 1, 1, 1)

    eg = maprange(N, (-100, -500), 0.8, 0.97, smooth=True, label="Edge Line"); L.new(FAC, eg.inputs["Value"])
    eg2 = math(N, (100, -500), "MULTIPLY"); L.new(eg.outputs[0], eg2.inputs[0]); L.new(P["edge_line"], eg2.inputs[1])
    em_ = mix(N, (250, 200), "SCREEN", label="Edge")
    f, A, B, OUT = mix_io(em_); L.new(eg2.outputs[0], f); L.new(OUT_PREV, A); B.default_value = (1, 1, 1, 1)
    em = new(N, "ShaderNodeEmission", (400, 200)); L.new(OUT, em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0
    L.new(em.outputs[0], go.inputs["Shader"])

    aovc = new(N, "ShaderNodeCombineColor", (400, -200))
    aovc.inputs[0].default_value = 1.0
    nocap = math(N, (200, -300), "MULTIPLY_ADD", b=-1.0, c=1.0); L.new(capm.outputs[0], nocap.inputs[0])
    corecap = math(N, (300, -300), "MULTIPLY"); L.new(CORE, corecap.inputs[0]); L.new(nocap.outputs[0], corecap.inputs[1])
    L.new(corecap.outputs[0], aovc.inputs[1]); L.new(gs2.outputs[0], aovc.inputs[2])
    aov = new(N, "ShaderNodeOutputAOV", (600, -200)); aov.aov_name = AOV_FX
    L.new(aovc.outputs[0], sock(aov.inputs, "Color"))
    aok = new(N, "ShaderNodeOutputAOV", (600, -400)); aok.aov_name = AOV_KEEP
    L.new(KM, sock(aok.inputs, "Value"))
    return ng


def crystal_group():
    ng = bpy.data.node_groups.get(CRYSTAL_GROUP)
    if ng is None or ng.get(TAG + "_ver") != VER:
        if ng is None:
            ng = bpy.data.node_groups.new(CRYSTAL_GROUP, "ShaderNodeTree")
        _build(ng)
    return ng


# ---------------------------------------------------------------------------- insert / revert
def _output(nt):
    outs = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"]
    return next((n for n in outs if n.is_active_output), outs[0] if outs else None)


def _albedo_source(nt):
    """(socket or None, rgba default) for the material's base colour."""
    p = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if p is None:
        p = next((n for n in nt.nodes if n.type in ("BSDF_DIFFUSE", "EMISSION")), None)
    if p is not None:
        s = p.inputs.get("Base Color") or p.inputs.get("Color")
        if s is not None:
            if s.is_linked:
                return s.links[0].from_socket, tuple(s.default_value)
            return None, tuple(s.default_value)
    tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image), None)
    if tex is not None:
        return tex.outputs["Color"], (0.8, 0.8, 0.8, 1.0)
    return None, (0.8, 0.8, 0.8, 1.0)


def is_crystal(mat):
    if mat is None or mat.node_tree is None:
        return False
    name = mat.get(TAG + "_node")
    return isinstance(name, str) and name in mat.node_tree.nodes


def apply_to_material(mat):
    if mat is None:
        return False
    if not mat.use_nodes:
        mat.use_nodes = True
    nt = mat.node_tree
    if is_crystal(mat):
        nt.nodes[mat[TAG + "_node"]].node_tree = crystal_group()
        return True
    out = _output(nt)
    if out is None:
        out = nt.nodes.new("ShaderNodeOutputMaterial")
    src, default = _albedo_source(nt)
    if not nt.nodes and src is None:
        default = tuple(mat.diffuse_color)
    surf = out.inputs["Surface"]
    if surf.is_linked:
        l = surf.links[0]
        mat[TAG + "_orig"] = [l.from_node.name, l.from_socket.identifier]
    else:
        mat[TAG + "_orig"] = []
    g = nt.nodes.new("ShaderNodeGroup")
    g.node_tree = crystal_group()
    g.name = g.label = "YumeDot Crystal"
    g.location = (out.location.x - 220, out.location.y - 180)
    if src is not None:
        nt.links.new(src, g.inputs["Albedo"])
    else:
        g.inputs["Albedo"].default_value = default
    nt.links.new(g.outputs["Shader"], surf)
    mat[TAG + "_node"] = g.name
    return True


def revert_material(mat):
    if not is_crystal(mat):
        return False
    nt = mat.node_tree
    g = nt.nodes[mat[TAG + "_node"]]
    out = _output(nt)
    orig = list(mat.get(TAG + "_orig", []))
    nt.nodes.remove(g)
    if out is not None and len(orig) == 2 and orig[0] in nt.nodes:
        n = nt.nodes[orig[0]]
        s = next((o for o in n.outputs if o.identifier == orig[1]), None)
        if s is not None:
            nt.links.new(s, out.inputs["Surface"])
    for k in (TAG + "_node", TAG + "_orig"):
        if k in mat:
            del mat[k]
    return True


def ensure_material(obj):
    """Objects without a material get a pale default so they still turn to crystal."""
    if obj.type not in {"MESH", "CURVE", "SURFACE", "META", "FONT"}:
        return []
    if not obj.data.materials:
        m = bpy.data.materials.new(f"{obj.name} YumeDot")
        m.use_nodes = True
        p = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if p:
            p.inputs["Base Color"].default_value = (0.85, 0.82, 0.95, 1.0)
        obj.data.materials.append(m)
    return [s.material for s in obj.material_slots if s.material]


def apply_palette(s):
    """Nebula colours follow the palette: shadow -> dot colour 2 -> tint -> dot colour 3 -> frost."""
    ng = bpy.data.node_groups.get(CRYSTAL_GROUP)
    ramp = ng.nodes.get("Nebula Colours") if ng else None
    if ramp is None:
        return
    soft = tuple(c + (1.0 - c) * 0.3 for c in tuple(s.pal_2)[:3])     # milkier pink, less candy
    cols = [s.shadow_color, soft, s.tint_color, s.pal_3, s.frost_color]
    for e, c in zip(ramp.color_ramp.elements, cols):
        e.color = (*tuple(c)[:3], 1.0)
