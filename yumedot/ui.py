# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""The YumeDot tab in the 3D view sidebar (N). Every text goes through i18n.t(), so the panel follows
Blender's language automatically, or the language picked in the 🌐 header menu."""
import bpy

from . import i18n
from .i18n import t
from .util import too_close

ENUMS = ("palette", "style", "dot_shape", "background", "key_mode", "output_size")


def _prop(layout, owner, name, label=None, **kw):
    if label is None:
        label = owner.bl_rna.properties[name].name
    layout.prop(owner, name, text=t(label), translate=False, **kw)


def _op(layout, idname, label, **kw):
    return layout.operator(idname, text=t(label), text_ctxt="Operator", translate=False, **kw)


def _enum(layout, owner, name):
    """Enum dropdown whose item names follow the panel language."""
    prop = owner.bl_rna.properties[name]
    cur = getattr(owner, name)
    label = next((i.name for i in prop.enum_items if i.identifier == cur), cur)
    row = layout.row(align=True)
    row.label(text=t(prop.name), translate=False)
    row.menu(f"YUMEDOT_MT_{name}", text=t(label), translate=False)


def _enum_menu(prop_name):
    class _M(bpy.types.Menu):
        bl_idname = f"YUMEDOT_MT_{prop_name}"
        bl_label = prop_name.title()

        def draw(self, context):
            s = context.scene.yumedot
            for it in s.bl_rna.properties[prop_name].enum_items:
                op = self.layout.operator("yumedot.set_enum", text=t(it.name), translate=False,
                                          depress=getattr(s, prop_name) == it.identifier)
                op.prop = prop_name
                op.value = it.identifier
    _M.__name__ = f"YUMEDOT_MT_{prop_name}"
    return _M


class YUMEDOT_OT_set_enum(bpy.types.Operator):
    bl_idname = "yumedot.set_enum"
    bl_label = "Set"
    bl_description = "Choose this option"
    bl_options = {"REGISTER", "UNDO", "INTERNAL"}
    prop: bpy.props.StringProperty(options={"HIDDEN", "SKIP_SAVE"})
    value: bpy.props.StringProperty(options={"HIDDEN", "SKIP_SAVE"})

    @classmethod
    def description(cls, context, props):
        try:
            prop = context.scene.yumedot.bl_rna.properties[props.prop]
            it = next(i for i in prop.enum_items if i.identifier == props.value)
            return t(it.description)
        except (KeyError, StopIteration, AttributeError):
            return ""

    def execute(self, context):
        setattr(context.scene.yumedot, self.prop, self.value)
        return {"FINISHED"}


class YUMEDOT_MT_language(bpy.types.Menu):
    bl_idname = "YUMEDOT_MT_language"
    bl_label = "Language"

    def draw(self, context):
        p = i18n.prefs(context)
        if p is None:
            return
        for ident, name in (("AUTO", t("Auto")), ("EN", "English"), ("JA", "日本語"), ("ZH", "简体中文"),
                            ("KO", "한국어")):
            op = self.layout.operator("yumedot.set_language", text=name, translate=False,
                                      depress=p.ui_language == ident)
            op.value = ident


class YUMEDOT_OT_set_language(bpy.types.Operator):
    bl_idname = "yumedot.set_language"
    bl_label = "Panel Language"
    bl_description = "Language of the YumeDot panel (Auto follows Blender)"
    bl_options = {"INTERNAL"}
    value: bpy.props.StringProperty(options={"HIDDEN", "SKIP_SAVE"})

    def execute(self, context):
        p = i18n.prefs(context)
        if p is not None:
            p.ui_language = self.value
        for area in context.screen.areas:
            area.tag_redraw()
        return {"FINISHED"}


class Panel:
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "YumeDot"


class Sub(Panel):
    bl_parent_id = "YUMEDOT_PT_main"
    bl_options = {"DEFAULT_CLOSED"}
    title = ""
    props = ()

    def draw_header(self, context):
        self.layout.label(text=t(self.title), translate=False)

    def draw(self, context):
        col = self.layout.column(align=True)
        s = context.scene.yumedot
        for name in self.props:
            if name in ENUMS:
                _enum(col, s, name)
            else:
                _prop(col, s, name)


class YUMEDOT_PT_main(Panel, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_main"
    bl_label = "YumeDot"

    def draw_header_preset(self, context):
        self.layout.menu("YUMEDOT_MT_language", text="", icon="WORLD")

    def draw(self, context):
        lay = self.layout
        s = context.scene.yumedot
        row = lay.row(align=True)
        for ident, label in (("SCENE", "3D Scene"), ("VIDEO", "Video Clip")):
            op = row.operator("yumedot.set_enum", text=t(label), translate=False, depress=s.mode == ident)
            op.prop, op.value = "mode", ident
        col = lay.column(align=True)
        col.scale_y = 1.5
        if s.mode == "SCENE":
            _op(col, "yumedot.apply", "Make It Yumekawa", icon="SHADERFX")
            _prop(lay, s, "use_selected")
        else:
            if s.clip is None:
                _op(col, "yumedot.open_video", "Open Video…", icon="FILE_MOVIE")
            else:
                _op(col, "yumedot.apply", "Make It Yumekawa", icon="SHADERFX")
                r = lay.row(align=True)
                r.label(text=s.clip.name, icon="SEQUENCE", translate=False)
                _op(r, "yumedot.open_video", "Open Video…", icon="FILEBROWSER")
                _op(lay, "yumedot.render_video", "Render Video", icon="RENDER_ANIMATION")
        box = lay.box()
        _enum(box, s, "palette")
        _enum(box, s, "style")
        r = box.row(align=True)
        _prop(r, s, "variation")
        _op(r, "yumedot.shuffle", "Shuffle", icon="FILE_REFRESH")
        if s.background not in ("ORIGINAL", "TRANSPARENT", "NIGHT") and too_close(s.tint_color, s.bg_mid):
            wb = lay.box()
            wb.label(text=t("Subject and background colours are very close"), icon="INFO", translate=False)
            _op(wb, "yumedot.raise_halo", "Raise Halo", icon="LIGHT_SUN")
        r = lay.row(align=True)
        _op(r, "yumedot.revert", "Revert", icon="LOOP_BACK")
        _op(r, "yumedot.reset", "Reset to Defaults", icon="X")


class YUMEDOT_PT_crystal(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_crystal"
    bl_label = ""          # Sub.draw_header draws the translated title
    title = "Crystal"
    props = ("pastel", "saturation", "tint", "keep_amount", "keep_color", "nebula", "nebula_scale", "cracks", "frost",
             "edge_line", "iridescence", "gloss", "shade_soft", "light_gain")

    @classmethod
    def poll(cls, context):
        return context.scene.yumedot.mode == "SCENE"


class YUMEDOT_PT_video(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_video"
    bl_label = ""          # Sub.draw_header draws the translated title
    bl_options = set()
    title = "Video Settings"

    @classmethod
    def poll(cls, context):
        return context.scene.yumedot.mode == "VIDEO"

    def draw(self, context):
        s = context.scene.yumedot
        col = self.layout.column(align=True)
        _prop(col, s, "clip")
        _enum(col, s, "key_mode")
        if s.key_mode in ("GREEN", "BLUE"):
            _prop(col, s, "key_color")
        col.separator()
        _enum(col, s, "output_size")
        _prop(col, s, "keep_audio")
        if s.key_mode in ("GREEN", "BLUE"):
            _prop(col, s, "matte_clean")
        col.separator()
        _prop(col, s, "crystal")
        _prop(col, s, "grade")


class YUMEDOT_PT_dots(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_dots"
    bl_label = ""          # Sub.draw_header draws the translated title
    title = "LED Dots"
    props = ("dot_shape", "dot_px", "dot_min", "dot_max", "dot_opacity", "dot_soft", "dot_palette", "posterize",
             "dot_hex", "dot_scatter", "dot_rainbow", "scanline", "dot_gap", "dot_fade_lo", "dot_fade_hi", "dot_twinkle", "dot_speed")


class YUMEDOT_PT_stars(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_stars"
    bl_label = ""          # Sub.draw_header draws the translated title
    title = "Stars & Glitter"
    props = ("spark", "spark_px", "spark_density", "spark_len", "spark_glow", "spark_speed", "glitter",
             "glitter_density")


class YUMEDOT_PT_glow(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_glow"
    bl_label = ""          # Sub.draw_header draws the translated title
    title = "Glow & Halo"
    props = ("rim", "rim_px", "halo", "halo_px", "bloom", "fringe")


class YUMEDOT_PT_colours(Sub, bpy.types.Panel):
    bl_idname = "YUMEDOT_PT_colours"
    bl_label = ""          # Sub.draw_header draws the translated title
    title = "Colours & Sky"
    props = ("background", "bg_top", "bg_mid", "bg_bottom", "tint_color", "shadow_color", "frost_color", "pal_1",
             "pal_2", "pal_3", "pal_4")


CLASSES = [YUMEDOT_OT_set_enum, YUMEDOT_MT_language, YUMEDOT_OT_set_language, YUMEDOT_PT_main,
           YUMEDOT_PT_crystal, YUMEDOT_PT_video, YUMEDOT_PT_dots, YUMEDOT_PT_stars, YUMEDOT_PT_glow,
           YUMEDOT_PT_colours]
MENUS = [_enum_menu(n) for n in ENUMS]


def register():
    for c in MENUS + CLASSES:
        bpy.utils.register_class(c)


def unregister():
    for c in reversed(MENUS + CLASSES):
        bpy.utils.unregister_class(c)
