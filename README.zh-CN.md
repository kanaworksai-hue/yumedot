<div align="center">

<img src="docs/assets/banner-zh.jpg" alt="YumeDot：一键把 3D 和视频变成梦幻水晶。免费的 Blender 插件" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>KanaWorks_AI 出品</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-插件系列">系列一览</a></p>

[日本語](README.md) | [English](README.en.md) | **简体中文** | [한국어](README.ko.md) | [Português](README.pt-BR.md) | [Español](README.es.md)

[🎨 作品展示](#-作品展示) · [🚀 快速开始](#-快速开始) · [🎛️ 可以调整的内容](#️-可以调整的内容) · [❓ 常见问题](#-常见问题) · [⭐ 点 Star 支持](#-点-star-支持我们)

</div>

**YumeDot（梦点）** 是一款免费的 Blender 插件，一键就能把 3D 场景或视频变成**梦幻可爱的粉彩水晶**：奶白色的糖果水晶质感、暗部浮现的 **LED 网点**、一闪一闪的**四角星光**、白色描边和柔和辉光，再配上从柠檬黄渐变到粉色的粉彩天空，一次全部搞定。

3D 模型只要点「**一键梦幻化**」。绿幕视频（比如 AI 生成的片段）可以用「**打开视频…**」做出同样的效果，并导出带原声的 MP4。从安装到出图，也可以一句话交给 AI 智能体完成。

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="5 个 3D 模型（上）和用 YumeDot 处理后（下）" width="820">
  <br><sub>上排是原始模型，下排是点一下「一键梦幻化」后的效果（默认设置；只有兔子开启了「保留颜色」，保住了黄色夹克）。</sub>
</p>

## ✨ 特点

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>一键完成</b><br><sub>水晶、网点、星光、辉光、天空一次到位</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-video.png" width="72" alt=""><br><b>3D 和视频都能用</b><br><sub>绿幕视频直接出带声音的 MP4</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-variety.png" width="72" alt=""><br><b>7 × 12 × 9 种组合</b><br><sub>配色、风格、背景自由搭配</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>支持 AI 智能体</b><br><sub>一句话从安装到预览</sub></td>
</tr>
</table>

- **糖果般的水晶：** 把模型自身的颜色变成粉彩，阴影不会变暗而是清凉的淡紫色；受光面和轮廓像磨砂玻璃一样泛白，边缘有一条细细的彩虹光带，内部有星云和淡淡的裂纹，白色高光闪闪发亮。
- **LED 网点屏：** 网点大小随亮度变化，高光处保持干净，网点会缓缓闪动。8 种网点形状（圆形、方形、菱形、星形、爱心、圆环、小花、六边形），还可以选蜂巢排列、散布、彩虹网点、像素色阶和全息扫描线。
- **闪光与辉光：** 一闪一闪的四角星（带光斑）、单像素闪粉、内侧边缘光、外围光晕、泛光，以及一点点色散。
- **视频也能直接用：** 可选绿幕、蓝幕、片段自带透明或整个画面来抠像，把亮度映射成水晶色，再加上同样的网点和星光。小尺寸的 AI 视频默认以长边 1920 px 导出，网点更清晰，原声也会保留。
- **自由组合：** 7 种配色 × 12 种风格 × 9 种背景彼此独立，怎么搭都行。「**随机一下**」可以重新随机细节，用变体编号还能找回同一个结果。
- **保留颜色：** 只让接近指定颜色的表面保持原色（比如角色标志性的夹克），在全息和彩虹效果下也能保住。
- **全部实时：** 所有设置立即生效，也能打关键帧。「**还原**」可以把场景恢复原样。
- **英语・日语・简体中文・韩语界面：** 自动跟随 Blender 的语言设置，也可以在面板的 🌐 菜单里单独选择。

## 🎨 作品展示

### 12 种风格

同一只小幽灵的 12 种风格，放大到脸部方便看清网点。

![12 种风格：LED 网点、梦幻光斑、像素屏、爱心网点、星屑闪粉、清透水晶、肥皂泡、小花网点、蜂巢瓷砖、全息、彩虹 LED、星尘](docs/images/styles.jpg)

### 各种组合

只要换配色、风格和背景，氛围就完全不同。

![8 种组合：草莓、茶壶、蘑菇屋、小幽灵、汽车、蛋糕和两只兔子](docs/images/combos.jpg)

### 9 种背景

粉彩渐变、放射光芒、梦幻云朵、星空夜、Y2K 棋盘格、糖果条纹、光斑和透明（视频还可以保留原背景）。带图案的背景会缓缓移动。

![同一只兔子配 8 种背景](docs/images/backgrounds.jpg)

### 视频也可以

从绿幕视频直接变成梦幻水晶风的 MP4。

![原始绿幕视频，以及两种组合的效果帧](docs/images/video.jpg)

### 保留颜色

只保留角色的标志色。

![「保留颜色」关闭和开启：开启后黄色夹克保持原色](docs/images/keep_colour.jpg)

## 🧭 原理

```mermaid
flowchart LR
    A["3D 场景<br/>或视频"] --> B["水晶<br/>3D：EEVEE 材质<br/>视频：抠像＋颜色映射"]
    B --> C["合成器<br/>LED 网点・星光・闪粉<br/>边缘光・光晕・泛光"]
    C --> D["天空<br/>渐变・图案<br/>透明・原背景"]
    D --> E["梦幻<br/>水晶"]
```

1. **水晶：** 3D 场景中，把每个材质替换成粉彩水晶材质（EEVEE），同时继续读取模型自身的颜色。原材质会被保存，点「还原」就能换回来。视频则先抠掉背景，再把亮度映射成水晶色。
2. **合成器：** 用 Blender 5 的节点组式合成器，只在主体上叠加 LED 网点、星光、闪粉、边缘光、光晕和泛光。网点和星光的大小会随分辨率缩放。
3. **天空：** 最后画背景：配色自带的三色渐变、6 种图案之一、透明，或视频的原背景。所有设置都是普通的节点数值，没装插件的电脑也能渲染出一样的结果。

## 🚀 快速开始

### 交给 AI 智能体（推荐）

如果你在用能操作电脑的 AI 智能体（Claude Code、Codex 等），发这句话就行：

> 按照 https://github.com/kanaworksai-hue/yumedot 的 AGENTS.md 安装 YumeDot，然后在 Blender 里把这个模型（或视频）做成梦幻水晶风。

之后看着预览，用平常的话调整就好：

- 「换成星空」
- 「用爱心网点」
- 「背景换成云朵」
- 「再闪一点」
- 「保留黄色夹克」

### 自己安装

**需要：** Blender 5.0 或更新版本（已在 Blender 5.2 上测试）。使用 EEVEE 渲染。

1. 从 [Releases](https://github.com/kanaworksai-hue/yumedot/releases/latest) 下载 `yumedot-x.y.z.zip`（不要解压）
2. Blender → 编辑 → 偏好设置 → 获取扩展 → 右上角 ⌄ → **从磁盘安装…** → 选择 zip

![从磁盘安装](docs/images/install.jpg)

### 使用方法

**3D 场景**

1. 在 3D 视图按 **N** → **YumeDot** 标签
2. 保持「**3D 场景**」，点「**一键梦幻化**」（只处理选中的物体就打开「仅选中物体」）
3. 选择「**配色**」和「**效果风格**」，背景在「**颜色与天空**」里。不满意就点「**随机一下**」
4. 在相机视图里确认，按 **F12** 渲染。「**还原**」可以回到原来的场景

**视频**

1. 在 **YumeDot** 标签选「**视频片段**」→「**打开视频…**」选择视频（会自动新建一个场景）
2. 在「**视频设置**」里选择「背景抠除」方式（绿幕・蓝幕・片段自带透明・整个画面）和输出尺寸
3. 选好配色、风格和背景，点「**渲染视频**」导出 MP4（带声音）

<p align="center">
  <img src="docs/images/panel.jpg" alt="Blender 中的 YumeDot 面板（English、日本語、简体中文、한국어）" width="820">
</p>

### 出图小技巧

- **在最终分辨率下看网点：** 小预览里网点会糊成一片颜色。网点大小用「网点间距」调整（以 1920 px 为基准的像素数，会随分辨率缩放）。
- **主体和天空混在一起时：** 配色和背景太接近时面板会出现提示。点「**加强光晕**」，或者换个配色、改用「星空夜」背景。
- **视频最好用干净的绿幕：** 背景残留杂点或水印时，把「**清理抠像**」调到 0.5 左右。不是绿幕的视频可以用「整个画面」配「原背景」。
- **保住标志色：** 在「水晶」面板把「**保留颜色**」设为 1，在「**要保留的颜色**」里选那个颜色。

## 🎛️ 可以调整的内容

<details>
<summary><b>YumeDot 主面板</b></summary>

| 设置 | 作用 |
|---|---|
| 3D 场景 / 视频片段 | 应用到 3D 场景还是视频 |
| 一键梦幻化 | 给 3D 场景（或选中的物体）一次设置好水晶和合成器 |
| 打开视频… / 渲染视频 | 把视频载入专用场景 / 导出带声音的 MP4 |
| 配色 | 梦幻可爱、人鱼、樱花、午夜星河、糖果汽水、圣诞、珍珠 |
| 效果风格 | LED 网点、梦幻光斑、像素屏、爱心网点、星屑闪粉、清透水晶、肥皂泡、小花网点、蜂巢瓷砖、全息、彩虹 LED、星尘 |
| 变体 / 随机一下 | 重新随机细节（星星位置、网点闪动等），编号可以找回同一个结果 |
| 还原 / 恢复默认 | 把场景恢复原样 / 把设置恢复默认值 |

</details>

<details>
<summary><b>水晶（3D）</b></summary>

| 设置 | 作用 |
|---|---|
| 粉彩度 / 颜色饱和度 / 色调强度 | 原色往白色提亮多少、鲜艳程度、叠加多少配色的色调 |
| 星云 / 星云缩放 / 裂纹 | 内部的粉・青・紫色云雾、云雾大小、细细的白色裂纹 |
| 磨砂外壳 / 边缘线 / 虹彩 / 光泽 | 轮廓和受光面的白色外壳、轮廓上的细线、边缘的彩虹光带、白色高光 |
| 保留颜色 / 要保留的颜色 | 接近这个颜色的表面保持原色（例如黄色夹克） |
| 阴影柔和度 / 光照比例 | 明暗过渡的宽度、亮度（根据主光自动设置） |

</details>

<details>
<summary><b>LED 网点</b></summary>

| 设置 | 作用 |
|---|---|
| 网点形状 | 圆形、方形、菱形、星形、爱心、圆环、小花、六边形 |
| 网点间距 / 最小网点 / 最大网点 | 网点间距（以 1920 px 为基准），以及暗部・亮部和中间调的网点大小 |
| 网点强度 / 网点颜色 / 间隙暗度 | 网点亮度、用画面颜色还是配色、网点之间的暗度 |
| 高光淡出起点 / 终点 | 亮度高于此值时网点淡出，高光保持干净 |
| 网点柔化 / 像素色阶 | 模糊的光斑网点、游戏画面般的分级颜色 |
| 蜂巢排列 / 散布 / 彩虹网点 / 全息线 | 隔行错开半格、随机位置和大小、流动的彩虹色带、扫描线和彩虹光泽 |
| 网点闪动 / 闪动速度 | 网点明灭的强度和速度 |

</details>

<details>
<summary><b>星光与闪粉・辉光与光晕</b></summary>

| 设置 | 作用 |
|---|---|
| 星光强度 / 星光数量 / 星光间距 / 星光大小 | 四角星的亮度、数量、间距和光芒长度 |
| 闪烁速度 / 星光辉光 | 闪烁快慢、星星周围的光斑 |
| 闪粉 / 闪粉数量 | 每隔一帧刷新的单像素闪光 |
| 内侧边缘光 / 边缘光宽度 | 紧贴轮廓内侧的白色辉光 |
| 光晕 / 光晕宽度 | 主体周围柔和的白光 |
| 泛光 / 色散 | 最亮部分的光晕、往画面四角的色差 |

</details>

<details>
<summary><b>颜色与天空・视频设置</b></summary>

| 设置 | 作用 |
|---|---|
| 背景 | 粉彩渐变、放射光芒、梦幻云朵、星空夜、Y2K 棋盘格、糖果条纹、光斑、原背景（视频）、透明 |
| 天空·上 / 天空·中 / 天空·下 / 水晶主色 / 阴影色 / 磨砂色 / 网点颜色 1〜4 | 单独修改配色里的每个颜色 |
| 背景抠除 / 抠像颜色 | 绿幕、蓝幕、片段自带透明、整个画面，以及要抠掉的颜色 |
| 水晶色 / 粉彩调色 / 清理抠像 | 视频亮度转成水晶色的程度（0 保持原色）、粉彩调色、去除抠像杂点 |
| 输出尺寸 / 保留音频 | 与片段相同・1080p・4K，把原声放进 MP4 |

</details>

## ❓ 常见问题

<details>
<summary><b>能用 Cycles 吗？</b></summary>

YumeDot 是为 EEVEE 设计的。「一键梦幻化」会把渲染引擎切到 EEVEE、视图变换切到「标准」（点「还原」就会恢复你原来的设置）。网点和星光是在合成器里画的，请用渲染（F12）或相机视图的渲染预览查看。
</details>

<details>
<summary><b>什么样的视频效果最好？</b></summary>

最好是纯色绿幕或蓝幕前的主体（比如在 AI 视频服务里指定「green screen background」生成的片段）。带透明的视频（PNG 序列、ProRes 4444、WebM）可以直接用片段自带的透明。想连背景一起处理，就选「整个画面」。
</details>

<details>
<summary><b>角色全身都变成淡紫色了。</b></summary>

这就是水晶的效果。如果有想保留的颜色，在「水晶」面板把「保留颜色」设为 1，再选好「要保留的颜色」。想让整体更接近原色，就降低「色调强度」、提高「颜色饱和度」。
</details>

<details>
<summary><b>看不到网点 / 网点太细了。</b></summary>

预览太小时网点会糊掉，请在最终分辨率下确认。还是太细的话，把「网点间距」调大（例如 14〜20）。
</details>

<details>
<summary><b>能恢复原来的场景吗？</b></summary>

可以。「还原」会恢复材质、渲染引擎、视图变换、胶片透明和合成器。视频总是新建一个场景来处理，不会动到你原来的 3D 场景。
</details>

<details>
<summary><b>做出来的图片和视频可以商用吗？</b></summary>

可以。用 YumeDot 渲染的图片和视频属于你，可以自由商用。GPL 只适用于插件代码本身，不适用于用它做出来的作品。不需要署名，不过加上 `Made with YumeDot by @KanaWorks_AI` 我们会很开心。
</details>

## 📝 署名说明

YumeDot 免费，可以商用。

**再分发、修改或打包本插件时**（fork、修改版、移植版、包含它的合集或产品，无论收费与否），**必须**在插件说明和文档中原样保留以下署名（GPLv3 第 7 条 (b) 的附加条款，详见 [NOTICE.md](NOTICE.md)）：

```
YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
```

**你做出的图片和视频**不需要署名。如果愿意，在帖子或简介里加上这一行我们会很开心：

```
Made with YumeDot by @KanaWorks_AI
```

## ⭐ 点 Star 支持我们

如果你喜欢 YumeDot，请在[仓库页面](https://github.com/kanaworksai-hue/yumedot)右上角点一下 **⭐ Star**。免费，一秒就好。

- **让更多人看到：** Star 越多，越容易在 GitHub 上被发现。
- **更新的动力：** 支持我们继续做新的风格和背景。

也欢迎在 [Issues](https://github.com/kanaworksai-hue/yumedot/issues) 反馈 bug 或想要的功能，或者在 X 上 @[KanaWorks_AI](https://x.com/KanaWorks_AI) 发布你的作品，这些都是很大的鼓励。

## 🧩 KanaWorks 插件系列

同一作者的免费开源 Blender 插件，都可以一句话交给 AI 智能体使用。

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/yumedot"><img src="docs/social_preview.png" width="300" alt="YumeDot"></a><br><b>YumeDot</b>（本页）<br><sub>3D 和视频一键变成梦幻粉彩水晶，带 LED 网点和闪烁星光</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kagibari/main/docs/social_preview.png" width="300" alt="Kagibari"></a><br><b><a href="https://github.com/kanaworksai-hue/kagibari">Kagibari</a></b><br><sub>任何网格一键变成钩针玩偶或毛绒玩具，带骨骼也能用</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>动画背景风的草地、树木、天空，连池塘、瀑布和天气都能一键生成</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>把 3D 变成钢笔线稿：排线、铅笔、铜版画、网点纸</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>把 3D 变成手绘画：油画、水彩、蜡笔、赛璐璐</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>把 3D 变成闪闪发光的 2.5D 绘画风，碎钻光泽和星光</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>把 3D 变成可爱的漫画风，彩色阴影和爱心・星星网点</sub></td>
<td align="center" width="50%"></td>
</tr>
</table>

## 🛠️ 开发

```bash
# 无界面测试（最后加上视频文件就会一起测试视频）
blender -b --factory-startup --python-exit-code 1 --python tests/test_generic.py -- tests/out

# 在 dist/ 生成安装用的 zip
BLENDER=blender ./build.sh
```

```
yumedot/
  __init__.py      设置、操作、视频导入与导出
  shade.py         水晶材质（EEVEE）和「保留颜色」
  post.py          合成器：抠像、LED 网点、星光、闪粉、辉光、背景
  presets.py       配色和风格
  ui.py            侧边栏面板
  i18n.py          界面翻译（日语、简体中文、韩语）
agent/yumedot_agent.py   给 AI 智能体用的命令行
AGENTS.md                给 AI 智能体的说明
```

## 📄 许可与署名

- **本插件：** Copyright © 2026 东京AI映像合同会社（Tokyo AI Visuals LLC）。以 [GPL-3.0-or-later](LICENSE) 发布，附有再分发时需保留署名的附加条款（[NOTICE.md](NOTICE.md)）。
- **品牌：** KanaWorks_AI 的名称、logo 和 Kana 形象归东京AI映像合同会社所有，**不在** GPL 授权范围内。详见 [docs/brand](docs/brand/README.md)。
- 本效果参考了社交媒体上流行的 Y2K・梦幻可爱风「LED 网点 × 粉彩水晶」后期效果，用 Blender 的材质和合成器从零重新实现。
- 图片中的角色和小物件是为本项目用图像生成 AI 设计、再用图生 3D 服务转成 3D 的。
- **Blender** 是 Blender Foundation 的商标。本项目是独立项目，与 Blender Foundation 无隶属关系，也未获其认可。

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="KanaWorks_AI 的吉祥物 Kana 在挥手"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>如果 YumeDot 对你有帮助，一个 ⭐ 就是下次更新的动力。更多项目：<a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
