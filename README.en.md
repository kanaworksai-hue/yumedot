<div align="center">

<img src="docs/assets/banner-en.jpg" alt="YumeDot: one click turns 3D and video into dreamy pastel crystal. A free Blender add-on" width="820">

<p>
  <a href="https://github.com/kanaworksai-hue/yumedot/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/kanaworksai-hue/yumedot?style=flat-square&color=c98cff&label=release"></a>
  <img alt="Blender 5.0+" src="https://img.shields.io/badge/Blender-5.0%2B-e87d0d?style=flat-square&logo=blender&logoColor=white">
  <img alt="Render: EEVEE" src="https://img.shields.io/badge/render-EEVEE-8a5cf6?style=flat-square">
  <img alt="3D and video" src="https://img.shields.io/badge/3D_%2B_video-supported-ff8ac6?style=flat-square">
  <img alt="AI agent ready" src="https://img.shields.io/badge/AI_agent-ready-19b8d6?style=flat-square">
  <img alt="Free" src="https://img.shields.io/badge/price-free-2ea44f?style=flat-square">
  <a href="LICENSE"><img alt="License: GPL-3.0-or-later" src="https://img.shields.io/badge/license-GPL--3.0--or--later-6b4dff?style=flat-square"></a>
  <a href="NOTICE.md"><img alt="Credit: KanaWorks_AI" src="https://img.shields.io/badge/credit-%40KanaWorks__AI-ff6aa2?style=flat-square"></a>
  <a href="https://github.com/kanaworksai-hue/yumedot/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/kanaworksai-hue/yumedot?style=flat-square&logo=github&label=stars&color=f5c518"></a>
</p>

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>A KanaWorks_AI project</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-add-ons">See the series</a></p>

[日本語](README.md) | **English** | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Português](README.pt-BR.md) | [Español](README.es.md)

[🎨 Gallery](#-gallery) · [🚀 Get started](#-get-started) · [🎛️ What you can tweak](#️-what-you-can-tweak) · [❓ FAQ](#-faq) · [⭐ Star it](#-support-with-a-star)

</div>

**YumeDot** is a free Blender add-on that turns a 3D scene or a video into **dreamy pastel crystal** with one click — the *yumekawaii* look: a milky candy-crystal body, a fine **LED dot screen** in the shadows, **twinkling four-point stars**, a frosted white outline and soft glow, all on a lemon-to-pink pastel sky.

For a 3D model, press **Make It Yumekawa**. For a green-screen video (an AI-generated clip, for example), use **Open Video…** to get the same look and render an MP4 with the clip's audio. You can also ask an AI agent to do everything, from installing to the finished render, in one sentence.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="Five 3D models (top) and the same models after YumeDot (bottom)" width="820">
  <br><sub>Top: the original models. Bottom: one press of Make It Yumekawa, default settings (only the bunny uses Keep Colour to keep its yellow jacket).</sub>
</p>

## ✨ Features

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>One click</b><br><sub>Crystal, dots, stars, glow and sky in one go</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-video.png" width="72" alt=""><br><b>3D and video</b><br><sub>Green-screen clips to an MP4 with audio</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-variety.png" width="72" alt=""><br><b>7 × 12 × 9 looks</b><br><sub>Mix any palette, style and background</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>AI agent ready</b><br><sub>One sentence from install to preview</sub></td>
</tr>
</table>

- **Candy crystal:** the model's own colours turn pastel, shadows go a cool lilac instead of dark, the lit side and the silhouette get a frosted white shell, a thin rainbow band runs along the edge, nebula clouds and faint cracks sit inside, and crisp white highlights catch the light.
- **LED dot screen:** dot size follows brightness, highlights stay clean, and the dots shimmer slowly. 8 dot shapes (circle, square, diamond, star, heart, ring, flower, hexagon), plus honeycomb rows, scatter, rainbow dots, pixel colours and hologram scan lines.
- **Sparkle and glow:** twinkling four-point stars with bokeh glow, single-pixel glitter, an inner rim, a halo, bloom and a touch of colour fringing.
- **Works on video:** keys a green screen, a blue screen, the clip's own alpha or the whole frame, maps the brightness onto crystal colours and adds the same dots and stars. Small AI clips render at a 1920 px long edge so the dots stay crisp. The original audio is kept.
- **Mix and match:** 7 palettes × 12 styles × 9 backgrounds, all independent — any combination works. **Shuffle** re-rolls the details, and the variation number brings a result back.
- **Keep Colour:** surfaces close to a chosen colour keep their own colour (a character's signature jacket, say), even under the hologram and rainbow effects.
- **All live:** every setting updates immediately and can be keyframed. **Revert** restores the scene.
- **UI in English, 日本語, 简体中文 and 한국어:** follows Blender's language automatically, or pick one in the panel's 🌐 menu.

## 🎨 Gallery

### 12 styles

The same ghost in all 12 styles, cropped close so you can see the dots.

![12 styles: LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust](docs/images/styles.jpg)

### Combinations

Just combining a palette, a style and a background changes the whole mood.

![Eight combinations: strawberry, teapot, mushroom house, ghost, car, cake and two bunnies](docs/images/combos.jpg)

### 9 backgrounds

Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights and Transparent (video can also keep its Original Background). The patterned ones move slowly.

![The same bunny on eight backgrounds](docs/images/backgrounds.jpg)

### Video too

From a green-screen clip straight to a pastel-crystal MP4.

![The original green-screen clip and frames with two combinations](docs/images/video.jpg)

### Keep Colour

Keep just a character's signature colour.

![Keep Colour off and on: with it on, the yellow jacket stays yellow](docs/images/keep_colour.jpg)

## 🧭 How it works

```mermaid
flowchart LR
    A["3D scene<br/>or video"] --> B["Crystal<br/>3D: EEVEE material<br/>Video: key + colour map"]
    B --> C["Compositor<br/>LED dots · stars · glitter<br/>rim · halo · bloom"]
    C --> D["Sky<br/>gradient · patterns<br/>transparent · original"]
    D --> E["Yumekawa<br/>crystal"]
```

1. **Crystal:** in 3D, each material is swapped for a pastel crystal material (EEVEE) that still reads the model's own colours. The original materials are kept, and Revert brings them back. For video, the background is keyed out and the brightness is mapped onto crystal colours.
2. **Compositor:** Blender 5's node-group compositor lays the LED dots, stars, glitter, rim and halo and bloom over the subject only. Dot and star sizes scale with the resolution.
3. **Sky:** the background is drawn last: the palette's three-colour gradient, one of six patterns, transparent, or the clip's original background. Every setting is a plain node value, so the file renders the same without the add-on.

## 🚀 Get started

### Ask your AI agent (recommended)

If you use an AI agent that can work on your computer (Claude Code, Codex, …), just send:

> Install YumeDot following AGENTS.md at https://github.com/kanaworksai-hue/yumedot, then make this model (or video) dreamy pastel crystal in Blender.

Then tweak it in plain words while you look at the preview:

- "Make it a night sky"
- "Use heart dots"
- "Put clouds in the background"
- "More sparkle"
- "Keep the yellow jacket yellow"

### Install it yourself

**Requires:** Blender 5.0 or newer (tested with Blender 5.2). Renders with EEVEE.

1. Download `yumedot-x.y.z.zip` from [Releases](https://github.com/kanaworksai-hue/yumedot/releases/latest) (don't unzip it)
2. Blender → Edit → Preferences → Get Extensions → ⌄ at the top right → **Install from Disk…** → pick the zip

![Install from Disk](docs/images/install.jpg)

### Use it

**3D scene**

1. In the 3D view press **N** → **YumeDot** tab
2. Leave **3D Scene** selected and press **Make It Yumekawa** (turn on Selected Objects Only to affect just the selection)
3. Pick a **Colour Palette** and an **Effect Style**; the backdrop is under **Colours & Sky**. **Shuffle** until you like it
4. Check in the camera view and render with **F12**. **Revert** gives you the original scene back

**Video**

1. In the **YumeDot** tab choose **Video Clip** → **Open Video…** and pick the clip (a new scene is made for it)
2. Under **Video Settings**, choose the Background Removal (Green Screen, Blue Screen, Clip Alpha, Whole Frame) and the Output Size
3. Pick a palette, style and backdrop, then **Render Video** writes the MP4 (with audio)

<p align="center">
  <img src="docs/images/panel.jpg" alt="The YumeDot panel in Blender (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### Tips for a great result

- **Judge the dots at the final resolution:** in a small preview they blur into a tint. Change their size with **Dot Spacing** (pixels at 1920 px; it scales with the resolution).
- **Subject melting into the sky:** when the palette and the background are too close, the panel shows a note. Press **Raise Halo**, or switch palette or use the Starry Night background.
- **Video wants a clean screen:** if specks or a watermark stay in the background, set **Clean Matte** to about 0.5. Clips without a green screen work with Whole Frame and Original Background.
- **Protect a signature colour:** in the **Crystal** panel set **Keep Colour** to 1 and pick that colour as **Colour to Keep**.

## 🎛️ What you can tweak

<details>
<summary><b>YumeDot main panel</b></summary>

| Setting | What it does |
|---|---|
| 3D Scene / Video Clip | Apply to the 3D scene or to a video |
| Make It Yumekawa | Sets up the crystal and the compositor on the 3D scene (or the selected objects) |
| Open Video… / Render Video | Loads a clip into its own scene / writes an MP4 with audio |
| Colour Palette | Yumekawa, Mermaid, Sakura, Midnight Galaxy, Candy Soda, Christmas, Pearl |
| Effect Style | LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust |
| Variation / Shuffle | Re-rolls the details (star positions, dot shimmer, …); the number brings a result back |
| Revert / Reset to Defaults | Restores the scene / resets the settings |

</details>

<details>
<summary><b>Crystal (3D)</b></summary>

| Setting | What it does |
|---|---|
| Pastel / Colour Saturation / Tint Amount | How far the colours are lifted towards white, their saturation, how much of the palette tint they take |
| Nebula / Nebula Scale / Cracks | Pink, cyan and violet clouds inside, their size, thin white fractures |
| Frosted Shell / Edge Line / Iridescence / Gloss | White shell on the silhouette and lit side, a crisp edge line, the rainbow band, white highlights |
| Keep Colour / Colour to Keep | Surfaces close to this colour keep their own colour (e.g. a yellow jacket) |
| Shadow Softness / Light Scale | Width of the light-to-shadow transition, brightness (set automatically from the key light) |

</details>

<details>
<summary><b>LED Dots</b></summary>

| Setting | What it does |
|---|---|
| Dot Shape | Circle, Square, Diamond, Star, Heart, Ring, Flower, Hexagon |
| Dot Spacing / Smallest Dot / Largest Dot | Distance between dots (at 1920 px) and the dot size in the darks and brights vs the mid-tones |
| Dot Strength / Dot Colours / Gap Shade | How bright the dots are, image colours vs palette colours, darker gaps between dots |
| Highlight Fade Start / End | Above this brightness the dots fade out so highlights stay clean |
| Dot Softness / Pixel Colours | Soft bokeh dots, stepped game-screen colours |
| Honeycomb Rows / Scatter / Rainbow Dots / Hologram Lines | Offset every other row, random position and size, drifting rainbow bands, scan lines with a rainbow sheen |
| Dot Shimmer / Shimmer Speed | How strongly and how fast the dots flicker |

</details>

<details>
<summary><b>Stars & Glitter, Glow & Halo</b></summary>

| Setting | What it does |
|---|---|
| Star Strength / Star Amount / Star Spacing / Star Size | Brightness, number, spacing and ray length of the four-point stars |
| Twinkle Speed / Star Glow | How fast they twinkle, the bokeh glow around them |
| Glitter / Glitter Amount | Single-pixel sparkle that re-rolls every other frame |
| Inner Rim / Rim Width | White glow just inside the silhouette |
| Halo / Halo Width | Soft white light around the subject |
| Bloom / Colour Fringe | Glow on the brightest parts, chromatic aberration towards the corners |

</details>

<details>
<summary><b>Colours & Sky, Video Settings</b></summary>

| Setting | What it does |
|---|---|
| Backdrop | Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights, Original Background (video), Transparent |
| Sky Top / Sky Middle / Sky Bottom / Crystal Tint / Shadow Tint / Frost Colour / Dot Colour 1–4 | Change any palette colour |
| Background Removal / Key Colour | Green Screen, Blue Screen, Clip Alpha, Whole Frame, and the colour removed |
| Crystal Colour / Pastel Grade / Clean Matte | How much the clip's brightness becomes crystal colours (0 keeps the original colours), a pastel grade, removing specks from the key |
| Output Size / Keep Audio | Same as Clip, 1080p or 4K; put the clip's audio in the MP4 |

</details>

## ❓ FAQ

<details>
<summary><b>Does it work with Cycles?</b></summary>

YumeDot is made for EEVEE. Make It Yumekawa switches the render engine to EEVEE and the view transform to Standard (Revert restores your settings). The dots and stars are drawn by the compositor, so look at them in a render (F12) or in the camera view's rendered preview.
</details>

<details>
<summary><b>What kind of video works?</b></summary>

Best: a subject in front of a plain green or blue screen (for example an AI clip generated with "green screen background"). Clips with transparency (PNG sequence, ProRes 4444, WebM) can use their own alpha. To process the whole picture including the background, choose Whole Frame.
</details>

<details>
<summary><b>My character turned lilac all over.</b></summary>

That's the crystal look, but if a colour should stay, set Keep Colour to 1 in the Crystal panel and pick it as Colour to Keep. To bring everything closer to the original colours, lower Tint Amount and raise Colour Saturation.
</details>

<details>
<summary><b>I can't see the dots / they're too fine.</b></summary>

In a small preview the dots blur away; check at the final resolution. If they're still too fine, raise Dot Spacing (e.g. 14–20).
</details>

<details>
<summary><b>Can I get my original scene back?</b></summary>

Yes. Revert restores the materials, render engine, view transform, film transparency and compositor. Video always gets its own new scene, so your 3D scene is never touched.
</details>

<details>
<summary><b>Can I use the images and videos commercially?</b></summary>

Yes. Renders and videos you make with YumeDot are your own work, free to use commercially. The GPL covers only the add-on's code, not what you make with it. No credit is needed, but `Made with YumeDot by @KanaWorks_AI` is always welcome.
</details>

## 📝 Credit

YumeDot is free, commercial use included.

**When you redistribute, modify or bundle the add-on** (forks, modified versions, ports, packs or products that include it, free or paid), keeping this line unchanged in the add-on's description and its documentation is **required** (an additional term under GPLv3 section 7(b); see [NOTICE.md](NOTICE.md)):

```
YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
```

**Images and videos you make** need no credit. If you'd like to add one, this line in the post or description is very welcome:

```
Made with YumeDot by @KanaWorks_AI
```

## ⭐ Support with a star

If you like YumeDot, please press **⭐ Star** at the top right of the [repository page](https://github.com/kanaworksai-hue/yumedot). It's free and takes a second.

- **It reaches more people:** more stars make it easier to find on GitHub.
- **It keeps updates coming:** it's what keeps new styles and backgrounds on the way.

Bug reports and feature ideas in [Issues](https://github.com/kanaworksai-hue/yumedot/issues), or your work posted on X with [@KanaWorks_AI](https://x.com/KanaWorks_AI), mean a lot too.

## 🧩 KanaWorks add-ons

Free, open-source Blender add-ons by the same author. Each one works with a single request to your AI agent.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/yumedot"><img src="docs/social_preview.png" width="300" alt="YumeDot"></a><br><b>YumeDot</b> (this page)<br><sub>3D and video into dreamy pastel crystal, with LED dots and twinkling stars</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kagibari/main/docs/social_preview.png" width="300" alt="Kagibari"></a><br><b><a href="https://github.com/kanaworksai-hue/kagibari">Kagibari</a></b><br><sub>Any mesh into crochet amigurumi or plush, rigs included</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>Anime-background meadows, trees and skies, plus ponds, waterfalls and weather, in one click</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D into pen-and-ink line art: hatching, pencil, etching, screentone</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D into hand-painted art: oil, watercolour, crayon, anime cel</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D into sparkly painterly 2.5D with crushed-diamond shine and starlight</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D into a cute comic look with coloured shadows and heart or star halftones</sub></td>
<td align="center" width="50%"></td>
</tr>
</table>

## 🛠️ Development

```bash
# headless test (add a video file at the end to test video too)
blender -b --factory-startup --python-exit-code 1 --python tests/test_generic.py -- tests/out

# build the installable zip into dist/
BLENDER=blender ./build.sh
```

```
yumedot/
  __init__.py      settings, operators, video import and render
  shade.py         crystal material (EEVEE) and Keep Colour
  post.py          compositor: keying, LED dots, stars, glitter, glow, backgrounds
  presets.py       palettes and styles
  ui.py            sidebar panels
  i18n.py          UI translations (日本語, 简体中文, 한국어)
agent/yumedot_agent.py   command line for AI agents
AGENTS.md                instructions for AI agents
```

## 📄 License and credits

- **This add-on:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC). Released under [GPL-3.0-or-later](LICENSE), with an additional term asking for attribution when redistributed ([NOTICE.md](NOTICE.md)).
- **Brand:** the KanaWorks_AI name, logo and the character Kana belong to Tokyo AI Visuals LLC and are **not** covered by the GPL. See [docs/brand](docs/brand/README.md).
- The look is based on the Y2K / yumekawaii "LED dots × pastel crystal" post-effect style popular on social media, rebuilt from scratch with Blender materials and the compositor.
- The characters and props in the images were designed with image-generation AI for this project and turned into 3D with an image-to-3D service.
- **Blender** is a trademark of the Blender Foundation. This is an independent project, not affiliated with or endorsed by the Blender Foundation.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="Kana, the KanaWorks_AI mascot, waving"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>If YumeDot helps you, a ⭐ keeps the next update coming. More projects: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
