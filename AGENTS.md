# YumeDot — instructions for AI agents

The human only says something like *"make this dreamy and sparkly"*, *「ゆめかわにして」*, *「キラキラのドットにして」*
or *「做成梦幻水晶风」* — about a Blender scene, a 3D model **or a video** (often an AI-generated clip on a green screen).
You do everything: install, apply, show a preview. Do not ask the human to click anything in Blender.

## 1. Find Blender
- macOS: `/Applications/Blender*.app/Contents/MacOS/Blender`
- Windows: `C:\Program Files\Blender Foundation\Blender */blender.exe`
- Linux: `blender` on PATH

Needs **5.0+** (EEVEE, node-group compositor). Folder names don't always show the version, so ask each one and pick the
newest:
```bash
for b in /Applications/Blender*.app/Contents/MacOS/Blender; do echo "$("$b" --version | head -1) | $b"; done
```

## 2. Install (once)
Get the latest `yumedot-<version>.zip` from https://github.com/kanaworksai-hue/yumedot/releases and
`agent/yumedot_agent.py` from the repository:
```bash
git clone --depth 1 https://github.com/kanaworksai-hue/yumedot.git
gh release download -R kanaworksai-hue/yumedot -p 'yumedot-*.zip'      # with gh
# or without gh:
curl -sL "$(curl -s https://api.github.com/repos/kanaworksai-hue/yumedot/releases/latest \
  | grep -o 'https://[^"]*yumedot-[^"]*\.zip' | head -1)" -o yumedot.zip
```
Then:
```bash
<blender> -b --python yumedot/agent/yumedot_agent.py -- --install yumedot-<version>.zip
```
Never add `--factory-startup` to the install command — the install is saved into the user's preferences and factory
startup would overwrite them. The script refuses in that case. Success = last line starts with `YUMEDOT OK`.

## 3. Apply

### a) A video clip → MP4 (keeps the clip's audio)
```bash
<blender> -b --python agent/yumedot_agent.py -- --video clip.mp4 --key GREEN --palette YUMEKAWA \
    --style LED --frame 24 --render still.png                 # look first
<blender> -b --python agent/yumedot_agent.py -- --video clip.mp4 --key GREEN --palette YUMEKAWA \
    --style LED --render-video clip_yumedot.mp4               # then the whole clip
```
`--key`: `GREEN` / `BLUE` screen, `ALPHA` (clip with transparency: PNG sequence, ProRes 4444, WebM) or `NONE`
(whole frame, no keying). Small AI clips are rendered at a 1920 px long edge by default (`--size FHD`); use
`--size SOURCE` to keep the clip size or `UHD` for 4K. Add `--background ORIGINAL` to keep the clip's own background.

### b) A .blend file (Blender closed, headless)
```bash
<blender> -b scene.blend --python agent/yumedot_agent.py -- \
    --palette MIDNIGHT --style LED --save scene_yumedot.blend --render preview.png
```
Install and apply can be one command: add `--install yumedot-<version>.zip`. Save to a new file unless the human
asked to overwrite.

### c) A model file (.glb .gltf .fbx .obj)
```bash
<blender> -b --python agent/yumedot_agent.py -- --model ghost.glb --style HEARTS --render preview.png
```
A camera is aimed at the model and a key light is added when the scene has none.

### d) Into a running Blender (Blender MCP / Python console)
```python
import bpy
s = bpy.context.scene.yumedot
bpy.ops.yumedot.apply()                      # Make It Yumekawa (3D scene; s.use_selected = True for the selection)
bpy.ops.yumedot.open_video(filepath="/path/clip.mp4")   # video: makes its own scene and switches to it
s = bpy.context.window.scene.yumedot
s.palette = "SAKURA"                         # colours
s.style = "HEARTS"                           # effect
s.background = "CLOUDS"                      # backdrop
s.variation = 918                            # or bpy.ops.yumedot.shuffle()
s.dot_px = 14                                # any setting, see --list
bpy.ops.yumedot.revert()                     # undo everything (3D)
```

## 4. Turning the human's words into options

**If the human gives no style at all** ("make it yumekawa"), use `--palette YUMEKAWA --style LED`.
On later tweaks, omit what they didn't mention: the current palette, style and variation are kept.

| They say | `--palette` |
|---|---|
| dreamy, pastel, yumekawa, lilac, ゆめかわ, パステル, 梦幻, 粉彩 (default) | `YUMEKAWA` |
| mermaid, aqua, sea, mint, マーメイド, 人鱼, 海 | `MERMAID` |
| pink, cherry blossom, sakura, 桜, ピンク, 樱花, 粉色 | `SAKURA` |
| night, galaxy, dark, space, 夜, 宇宙, 星空, 夜空 | `MIDNIGHT` |
| candy, soda, pop, colourful, ポップ, ソーダ, 糖果, 汽水 | `SODA` |
| christmas, xmas, holiday, winter, red and green, クリスマス, 圣诞, 크리스마스 | `CHRISTMAS` |
| white, pearl, silver, minimal, 白, パール, 珍珠, 银色 | `PEARL` |

| They say | `--style` |
|---|---|
| LED, dots, halftone, glittery dots, ドット, 网点 (default) | `LED` |
| soft, bokeh, glowy, ふんわり, ボケ, 柔和, 光斑 | `DREAMY` |
| pixel, game screen, retro, LED screen, ピクセル, 像素, 游戏 | `PIXEL` |
| hearts, love, ハート, 爱心 | `HEARTS` |
| stars, starry, glitter, 星, キラキラ, 星星, 闪粉 | `STARRY` |
| clean, clear, subtle, less dots, クリア, 透明感, 干净 | `CLEAR` |
| bubbles, soap bubble, rings, シャボン玉, 泡泡 | `BUBBLES` |
| flowers, petals, floral, お花, 花びら, 小花 | `PETALS` |
| honeycomb, hexagon, mosaic, tiles, ハニカム, 六角, 蜂巢, 马赛克 | `HONEYCOMB` |
| hologram, holographic, foil, scan lines, ホログラム, ホロ, 全息, 镭射 | `HOLOGRAM` |
| rainbow, colourful dots, レインボー, 虹色, 彩虹 | `RAINBOW` |
| stardust, galaxy dust, scattered, no grid, スターダスト, 星屑, 星尘 | `STARDUST` |

| They say | `--background` |
|---|---|
| (nothing; default) pastel sky, gradient, グラデーション, 渐变 | `GRADIENT` |
| sunburst, rays, radial, spotlight, 放射, サンバースト, 光芒 | `SUNBURST` |
| clouds, sky, 雲, 云, 云朵 | `CLOUDS` |
| night, starry sky, dark background, 夜空, 星空, 夜晚 | `NIGHT` |
| checker, checkerboard, Y2K, 市松, チェック, 棋盘格 | `CHECKER` |
| stripes, candy stripes, ストライプ, 条纹 | `STRIPES` |
| bokeh, lights, 玉ボケ, 光斑 | `BOKEH` |
| keep the video's background, 元の背景のまま, 保留原背景 | `ORIGINAL` |
| no background / transparent, 背景なし, 透明背景 | `TRANSPARENT` (render PNG / EXR) |

Palette, style and backdrop are independent: any of the 6 × 12 × 9 combinations works, and `--shuffle` re-rolls the
details of the current one.

| They say | option |
|---|---|
| "something different", "another version", 別パターン, 换一个 | `--shuffle` (prints the variation number) |
| "go back to version 918" | `--variation 918` |
| bigger / fewer dots, ドットを大きく, 网点大一点 | `--set dot_px=<current × 1.5>` |
| more sparkle, もっとキラキラ, 更闪 | `--set spark_density=0.7 --set glitter=1.2` |
| keep the original colours (video), 元の色のまま, 保留原色 | `--set crystal=0` |
| keep a character's signature colour (3D), e.g. a yellow jacket; 黄色いジャケットはそのまま, 保留黄色夹克 | `--set keep_amount=1 --set keep_color=#F2C230` (the hex of that colour) |
| subject disappears into the sky, 背景に溶ける, 主体和背景混在一起 | `--set halo=0.6 --set rim=0.6`, or another `--palette` |

Unknown names fail with a hint; run `--list` and pick the closest, then tell the human what you chose.

The panel follows Blender's language automatically (English, 日本語, 简体中文, 한국어). If the human wants the panel in
another language than Blender itself, run `--ui-language JA` (or `EN`, `ZH`, `KO`, `AUTO`) — without `--factory-startup`.

## Getting the best result (do this, the human won't ask)
1. Render a preview first (`--render preview.png`, for video add `--frame <a frame where the subject is clear>`) and
   look at it before reporting back. Judge the dots at the final resolution: they blur into a tint in tiny previews.
2. Video: check the key. Specks or a watermark left in the background: add `--set matte_clean=0.5`. If the
   green/blue edges show, the clip is not a clean screen: try `--key NONE` with `--background ORIGINAL`, or ask the
   human for a clip on a plain green background. Brightness levels are measured from the clip automatically.
3. Offer two or three variations as small previews (e.g. two palettes, or `--shuffle` twice) and let the human pick in
   one word.
4. Report what you changed in one sentence, with the preview.

## Notes
- Don't mix up the commands: **installing** must not use `--factory-startup`; the README's Development section uses it
  only for tests and builds.
- 3D: Make It Yumekawa switches the scene to EEVEE, the Standard view transform and a transparent film (the sky is drawn
  by the compositor); `--revert` restores them. Video always gets its own new scene, so the human's 3D scene is untouched.
- Sister add-ons: [KiraPaint](https://github.com/kanaworksai-hue/kirapaint/blob/main/AGENTS.md) (sparkly painterly),
  [Painterly 2.5D](https://github.com/kanaworksai-hue/painterly-25d/blob/main/AGENTS.md) (oil / watercolour / anime
  paint), [Senga Sketch](https://github.com/kanaworksai-hue/senga-sketch/blob/main/AGENTS.md) (hand-inked drawing) and
  [MochiToon](https://github.com/kanaworksai-hue/mochitoon/blob/main/AGENTS.md) (cute comic toon). Pick YumeDot for
  pastel crystal, LED dots, glitter, Y2K / yumekawaii looks, and for anything that starts from a video. Use one add-on
  per scene.
