# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Colour palettes (preset) and effect styles (style). The two touch disjoint keys, so any palette
combines with any style and switching either one never loses the other."""

# palette -> colour keys (hex sRGB). bg_* = background gradient, pal_* = dot / nebula colours.
PALETTES = {
    "YUMEKAWA": {"label": "Yumekawa", "desc": "Lilac crystal on a lemon-to-pink sky",
                 "bg_top": "#F8EC6A", "bg_mid": "#F7C6CF", "bg_bottom": "#E6A6F0",
                 "tint_color": "#A99CFF", "shadow_color": "#6F5FE3", "frost_color": "#F7F3FF",
                 "pal_1": "#FFFFFF", "pal_2": "#FF8FD8", "pal_3": "#7FE3FF", "pal_4": "#B98CFF"},
    "MERMAID": {"label": "Mermaid", "desc": "Aqua and mint, sea-glass blue shadows",
                "bg_top": "#CFF7EC", "bg_mid": "#DCD2FF", "bg_bottom": "#C9B8F5",
                "tint_color": "#9EE6F0", "shadow_color": "#4F7FE0", "frost_color": "#F0FFFD",
                "pal_1": "#FFFFFF", "pal_2": "#FF9ED8", "pal_3": "#7FF5D9", "pal_4": "#7FB8FF"},
    "SAKURA": {"label": "Sakura", "desc": "Soft cherry-blossom pinks",
               "bg_top": "#FFF4C8", "bg_mid": "#FFD3E4", "bg_bottom": "#CDB6F5",
               "tint_color": "#F2B6E6", "shadow_color": "#C46AB8", "frost_color": "#FFF5FA",
               "pal_1": "#FFFFFF", "pal_2": "#FF9EC8", "pal_3": "#BFF5E4", "pal_4": "#C8A6FF"},
    "MIDNIGHT": {"label": "Midnight Galaxy", "desc": "Glowing crystal on a deep violet night sky",
                 "bg_top": "#120F3A", "bg_mid": "#3A2675", "bg_bottom": "#6B3A9E",
                 "tint_color": "#8A7CFF", "shadow_color": "#2E2390", "frost_color": "#DCD6FF",
                 "pal_1": "#FFFFFF", "pal_2": "#FF7FD0", "pal_3": "#6FE0FF", "pal_4": "#FFE27F"},
    "SODA": {"label": "Candy Soda", "desc": "Lemon, mint and sky blue pop",
             "bg_top": "#FFEC73", "bg_mid": "#BDF5E2", "bg_bottom": "#A9C8FF",
             "tint_color": "#A8E8FF", "shadow_color": "#5F8FE8", "frost_color": "#FAFFFF",
             "pal_1": "#FFFFFF", "pal_2": "#FF8FB8", "pal_3": "#FFF07F", "pal_4": "#7FFFC8"},
    "CHRISTMAS": {"label": "Christmas", "desc": "Ruby crystal with gold and pine-green lights on a winter night",
                  "bg_top": "#082219", "bg_mid": "#114A34", "bg_bottom": "#1D7A50",
                  "tint_color": "#D8102E", "shadow_color": "#6A0018", "frost_color": "#FFE4E4",
                  "pal_1": "#FFFFFF", "pal_2": "#FFD45E", "pal_3": "#6FE3A0", "pal_4": "#FF5A72"},
    "PEARL": {"label": "Pearl", "desc": "White pearl and silver, almost no colour",
              "bg_top": "#ECE9F4", "bg_mid": "#CFC9E3", "bg_bottom": "#ABA4CC",
              "tint_color": "#CFC9E6", "shadow_color": "#6E6896", "frost_color": "#FFFFFF",
              "pal_1": "#FFFFFF", "pal_2": "#E6D4FF", "pal_3": "#CDEBFF", "pal_4": "#FFD6EA"},
}
PALETTE_KEYS = ("bg_top", "bg_mid", "bg_bottom", "tint_color", "shadow_color", "frost_color",
                "pal_1", "pal_2", "pal_3", "pal_4")

# style -> technique keys
STYLES = {
    "LED": {"label": "LED Dots", "desc": "Fine LED dot screen in the shadows, twinkling stars (the classic look)",
            "dot_shape": "CIRCLE", "dot_px": 8.5, "dot_min": 0.2, "dot_max": 0.72, "dot_opacity": 0.72,
            "dot_fade_lo": 0.62, "dot_fade_hi": 0.86, "dot_twinkle": 0.35, "dot_soft": 0.0, "dot_palette": 0.7,
            "posterize": 0.0, "dot_gap": 0.15, "spark_density": 0.28, "spark_len": 16.0, "spark_glow": 2.5, "glitter": 0.8,
            "halo": 0.35, "rim": 0.35, "bloom": 0.5},
    "DREAMY": {"label": "Dreamy Bokeh", "desc": "Big soft dots, lots of glow and sparkle",
               "dot_shape": "CIRCLE", "dot_px": 28.0, "dot_min": 0.3, "dot_max": 0.9, "dot_opacity": 0.4,
               "dot_fade_lo": 0.7, "dot_fade_hi": 0.95, "dot_twinkle": 0.5, "dot_soft": 0.8, "dot_palette": 0.8,
               "posterize": 0.0, "dot_gap": 0.15, "spark_density": 0.45, "spark_len": 24.0, "spark_glow": 3.5, "glitter": 0.6,
               "halo": 0.55, "rim": 0.45, "bloom": 0.8},
    "PIXEL": {"label": "Pixel Screen", "desc": "Square LED pixels over the whole crystal, game-screen feel",
              "dot_shape": "SQUARE", "dot_px": 14.0, "dot_min": 0.62, "dot_max": 0.92, "dot_opacity": 0.75,
              "dot_fade_lo": 0.78, "dot_fade_hi": 0.88, "dot_twinkle": 0.25, "dot_soft": 0.0, "dot_palette": 0.35,
              "posterize": 1.0, "dot_gap": 0.35, "spark_density": 0.2, "spark_len": 14.0, "spark_glow": 1.5, "glitter": 0.3,
              "halo": 0.25, "rim": 0.25, "bloom": 0.35},
    "HEARTS": {"label": "Heart Dots", "desc": "Tiny hearts instead of dots",
               "dot_shape": "HEART", "dot_px": 32.0, "dot_min": 0.35, "dot_max": 0.9, "dot_opacity": 0.8,
               "dot_fade_lo": 0.72, "dot_fade_hi": 0.95, "dot_twinkle": 0.4, "dot_soft": 0.0, "dot_palette": 0.8,
               "posterize": 0.0, "dot_gap": 0.15, "spark_density": 0.28, "spark_len": 18.0, "spark_glow": 2.5, "glitter": 0.5,
               "halo": 0.4, "rim": 0.35, "bloom": 0.5},
    "STARRY": {"label": "Starry Glitter", "desc": "Four-point star dots and dense glitter",
               "dot_shape": "STAR", "dot_px": 26.0, "dot_min": 0.3, "dot_max": 0.95, "dot_opacity": 0.6,
               "dot_fade_lo": 0.7, "dot_fade_hi": 0.95, "dot_twinkle": 0.6, "dot_soft": 0.0, "dot_palette": 0.7,
               "posterize": 0.0, "dot_gap": 0.15, "spark_density": 0.55, "spark_len": 34.0, "spark_glow": 3.5, "glitter": 1.0,
               "halo": 0.4, "rim": 0.35, "bloom": 0.6},
    "CLEAR": {"label": "Clear Crystal", "desc": "Mostly clean crystal, only a whisper of dots",
              "dot_shape": "DIAMOND", "dot_px": 9.0, "dot_min": 0.15, "dot_max": 0.45, "dot_opacity": 0.3,
              "dot_fade_lo": 0.5, "dot_fade_hi": 0.75, "dot_twinkle": 0.3, "dot_soft": 0.0, "dot_palette": 0.6,
              "posterize": 0.0, "dot_gap": 0.15, "spark_density": 0.22, "spark_len": 14.0, "spark_glow": 2.0, "glitter": 0.4,
              "halo": 0.3, "rim": 0.45, "bloom": 0.4},
    "BUBBLES": {"label": "Soap Bubbles", "desc": "Hollow bubble rings in honeycomb rows with a rainbow sheen",
                "dot_shape": "RING", "dot_px": 24.0, "dot_min": 0.35, "dot_max": 0.95, "dot_opacity": 0.75,
                "dot_fade_lo": 0.72, "dot_fade_hi": 0.97, "dot_twinkle": 0.45, "dot_soft": 0.15, "dot_palette": 0.5,
                "dot_rainbow": 0.25, "dot_hex": 1.0, "dot_gap": 0.0, "spark_density": 0.3, "spark_len": 22.0,
                "spark_glow": 3.0, "glitter": 0.6, "halo": 0.45, "rim": 0.4, "bloom": 0.6},
    "PETALS": {"label": "Flower Dots", "desc": "Little five-petal flowers in honeycomb rows",
               "dot_shape": "FLOWER", "dot_px": 26.0, "dot_min": 0.4, "dot_max": 0.95, "dot_opacity": 0.8,
               "dot_fade_lo": 0.72, "dot_fade_hi": 0.96, "dot_twinkle": 0.35, "dot_palette": 0.85, "dot_hex": 1.0,
               "dot_gap": 0.1, "spark_density": 0.25, "spark_len": 18.0, "spark_glow": 2.5, "glitter": 0.5,
               "halo": 0.45, "rim": 0.35, "bloom": 0.55},
    "HONEYCOMB": {"label": "Honeycomb Tiles", "desc": "Hexagon tiles over the whole crystal, like a mosaic screen",
                  "dot_shape": "HEXAGON", "dot_px": 18.0, "dot_min": 0.78, "dot_max": 0.96, "dot_opacity": 0.6,
                  "dot_fade_lo": 0.62, "dot_fade_hi": 0.86, "dot_twinkle": 0.3, "dot_palette": 0.45, "posterize": 0.6,
                  "dot_hex": 1.0, "dot_gap": 0.45, "spark_density": 0.18, "spark_len": 14.0, "spark_glow": 1.5,
                  "glitter": 0.3, "halo": 0.3, "rim": 0.3, "bloom": 0.4},
    "HOLOGRAM": {"label": "Hologram", "desc": "Scan lines, a sliding rainbow sheen and colour fringing",
                 "dot_shape": "CIRCLE", "dot_px": 6.0, "dot_min": 0.2, "dot_max": 0.6, "dot_opacity": 0.45,
                 "dot_fade_lo": 0.6, "dot_fade_hi": 0.85, "dot_twinkle": 0.5, "dot_palette": 0.6, "dot_rainbow": 0.7,
                 "scanline": 1.0, "dot_gap": 0.1, "spark_density": 0.2, "spark_len": 14.0, "spark_glow": 2.0,
                 "glitter": 0.6, "halo": 0.4, "rim": 0.55, "bloom": 0.6, "fringe": 0.045},
    "RAINBOW": {"label": "Rainbow LED", "desc": "Honeycomb LED dots in pastel rainbow bands that drift slowly",
                "dot_shape": "CIRCLE", "dot_px": 11.0, "dot_min": 0.3, "dot_max": 0.85, "dot_opacity": 0.85,
                "dot_fade_lo": 0.7, "dot_fade_hi": 0.92, "dot_twinkle": 0.4, "dot_palette": 1.0, "dot_rainbow": 1.0,
                "dot_hex": 1.0, "dot_gap": 0.2, "spark_density": 0.25, "spark_len": 16.0, "spark_glow": 2.5,
                "glitter": 0.6, "halo": 0.4, "rim": 0.35, "bloom": 0.55},
    "STARDUST": {"label": "Stardust", "desc": "No grid: scattered dust of dots in random sizes, lots of stars",
                 "dot_shape": "CIRCLE", "dot_px": 10.0, "dot_min": 0.15, "dot_max": 0.7, "dot_opacity": 0.85,
                 "dot_fade_lo": 0.75, "dot_fade_hi": 1.0, "dot_twinkle": 0.8, "dot_soft": 0.3, "dot_palette": 0.8,
                 "dot_scatter": 1.0, "dot_gap": 0.0, "spark_density": 0.6, "spark_len": 26.0, "spark_glow": 3.5,
                 "glitter": 1.4, "halo": 0.45, "rim": 0.4, "bloom": 0.7},
}
# settings a style leaves out take these values, so switching style always resets them
STYLE_DEFAULTS = {"dot_soft": 0.0, "posterize": 0.0, "dot_hex": 0.0, "dot_scatter": 0.0, "dot_rainbow": 0.0,
                  "scanline": 0.0, "fringe": 0.012}
for _st in STYLES.values():
    for _k, _v in STYLE_DEFAULTS.items():
        _st.setdefault(_k, _v)
STYLE_KEYS = ("dot_shape", "dot_px", "dot_min", "dot_max", "dot_opacity", "dot_fade_lo", "dot_fade_hi",
              "dot_twinkle", "dot_soft", "dot_palette", "posterize", "dot_gap", "dot_hex", "dot_scatter", "dot_rainbow",
              "scanline", "spark_density", "spark_len", "spark_glow", "glitter", "halo", "rim", "bloom", "fringe")

# Shuffle re-rolls these around the current palette + style (multipliers / hue offsets)
JITTER = {"dot_px": (0.85, 1.2), "spark_density": (0.7, 1.3), "spark_len": (0.8, 1.25),
          "nebula_scale": (0.7, 1.45), "dot_twinkle": (0.7, 1.3)}
HUE_JITTER = {"bg_top": 0.035, "bg_mid": 0.035, "bg_bottom": 0.035, "tint_color": 0.025}
