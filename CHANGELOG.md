# Changelog

## 1.0.0 — 2026-12-06

First public release.

- **Make It Yumekawa:** one click turns a 3D scene (or the selection) into milky pastel candy crystal: pastelised
  object colours, cool lilac shadows that never go dark, a frosted white shell and edge line, a thin-film rainbow
  band, nebula clouds and thin cracks inside, crisp white gloss.
- **Video too:** Open Video… keys a green / blue screen clip (or uses its alpha, or the whole frame), maps its
  brightness onto crystal colours and adds the same dots, stars and glow. Render Video writes an MP4 that keeps the
  clip's audio. Small AI clips render at a 1920 px long edge by default (1080p / 4K / same as clip).
- **LED dot screen** in the compositor: dot size follows brightness, highlights stay clean, dots shimmer over time;
  8 dot shapes (circle, square, diamond, star, heart, ring, flower, hexagon), honeycomb rows, scatter, rainbow dots,
  pixel colours, hologram scan lines.
- **Sparkles and glow:** twinkling four-point stars with bokeh glow, single-pixel glitter, inner rim, halo, bloom
  and colour fringe.
- **Variety:** 7 palettes (including Christmas) × 12 styles × 9 backgrounds, all independent, plus Shuffle with a reproducible variation
  number. Backgrounds: pastel gradient, sunburst, clouds, starry night, Y2K checker, candy stripes, bokeh lights,
  the clip's original background, transparent.
- **Keep Colour:** surfaces close to a chosen colour keep their own colour (a character's signature jacket stays
  yellow), also under the hologram and rainbow effects.
- Every setting updates live and can be keyframed. Revert restores the scene; Reset to Defaults.
- UI in English, 日本語, 简体中文 and 한국어 (follows Blender's language, or pick one in the 🌐 menu).
- `agent/yumedot_agent.py`: command line for AI agents (install, video / model / .blend, palette, style, background,
  any setting, shuffle, preview still, full video render, save).
