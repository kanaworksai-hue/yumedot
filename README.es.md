<div align="center">

<img src="docs/assets/banner-es.jpg" alt="YumeDot: con un clic, convierte 3D y video en un cristal pastel de ensueño. Un complemento gratuito para Blender" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>Un proyecto de KanaWorks_AI</b></a>&nbsp;·&nbsp;<a href="#-complementos-de-kanaworks">Ver la serie</a></p>

[日本語](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | [Português](README.pt-BR.md) | **Español**

[🎨 Galería](#-galería) · [🚀 Primeros pasos](#-primeros-pasos) · [🎛️ Qué puedes ajustar](#️-qué-puedes-ajustar) · [❓ Preguntas frecuentes](#-preguntas-frecuentes) · [⭐ Dale una estrella](#-apoya-con-una-estrella)

</div>

**YumeDot** es un complemento gratuito para Blender que convierte una escena 3D o un video en un **cristal pastel de ensueño** con un solo clic. Es el estilo *yumekawaii*: un cuerpo de cristal de caramelo lechoso, una fina **pantalla de puntos LED** en las sombras, **estrellas de cuatro puntas que titilan**, un contorno blanco escarchado y un brillo suave, todo sobre un cielo pastel que va del limón al rosa.

Con un modelo 3D, pulsa **Make It Yumekawa**. Con un video de pantalla verde (por ejemplo, un clip generado con IA), usa **Open Video…** para obtener el mismo look y renderizar un MP4 con el audio del clip. También puedes pedirle a un agente de IA que lo haga todo, desde la instalación hasta el render final, con una sola frase.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="Cinco modelos 3D (arriba) y los mismos modelos después de YumeDot (abajo)" width="820">
  <br><sub>Arriba: los modelos originales. Abajo: una sola pulsación de Make It Yumekawa con los ajustes predeterminados (solo el conejo usa Keep Colour para conservar su chaqueta amarilla).</sub>
</p>

## ✨ Funciones

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>Un clic</b><br><sub>Cristal, puntos, estrellas, brillo y cielo de una vez</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-video.png" width="72" alt=""><br><b>3D y video</b><br><sub>De clips de pantalla verde a un MP4 con audio</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-variety.png" width="72" alt=""><br><b>7 × 12 × 9 looks</b><br><sub>Combina cualquier paleta, estilo y fondo</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>Listo para agentes de IA</b><br><sub>Una frase, de la instalación a la vista previa</sub></td>
</tr>
</table>

- **Cristal de caramelo:** los colores propios del modelo se vuelven pastel, las sombras pasan a un lila frío en lugar de oscurecerse, el lado iluminado y la silueta reciben una capa blanca escarchada, una fina franja de arcoíris recorre el borde, dentro hay nubes de nebulosa y grietas tenues, y unos reflejos blancos nítidos captan la luz.
- **Pantalla de puntos LED:** el tamaño de los puntos sigue el brillo, las zonas iluminadas quedan limpias y los puntos centellean lentamente. 8 formas de punto (círculo, cuadrado, rombo, estrella, corazón, anillo, flor, hexágono), además de filas en panal, dispersión, puntos arcoíris, colores pixelados y líneas de escaneo holográficas.
- **Destellos y brillo:** estrellas de cuatro puntas que titilan con un resplandor bokeh, purpurina de un solo píxel, un borde interior, un halo, bloom y un toque de franjas de color.
- **Funciona con video:** recorta una pantalla verde, una pantalla azul, el canal alfa del propio clip o el cuadro completo, convierte el brillo en colores de cristal y añade los mismos puntos y estrellas. Los clips pequeños de IA se renderizan a 1920 px en el lado largo para que los puntos se vean nítidos. Se conserva el audio original.
- **Combina a tu gusto:** 7 paletas × 12 estilos × 9 fondos, todos independientes: cualquier combinación funciona. **Shuffle** (barajar) vuelve a generar los detalles, y el número de variación recupera un resultado.
- **Keep Colour:** las superficies parecidas a un color elegido conservan su propio color (por ejemplo, la chaqueta característica de un personaje), incluso con los efectos de holograma y arcoíris.
- **Todo en vivo:** cada ajuste se actualiza al instante y admite fotogramas clave. **Revert** restaura la escena.
- **Interfaz en English, 日本語, 简体中文 y 한국어:** sigue automáticamente el idioma de Blender, o elige uno en el menú 🌐 del panel.

## 🎨 Galería

### 12 estilos

El mismo fantasma en los 12 estilos, recortado de cerca para que se vean los puntos.

![12 estilos: LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust](docs/images/styles.jpg)

### Combinaciones

Basta con combinar una paleta, un estilo y un fondo para cambiar todo el ambiente.

![Ocho combinaciones: fresa, tetera, casa de hongo, fantasma, coche, pastel y dos conejos](docs/images/combos.jpg)

### 9 fondos

Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights y Transparent (con video también se puede conservar el Original Background). Los que tienen patrón se mueven lentamente.

![El mismo conejo sobre ocho fondos](docs/images/backgrounds.jpg)

### También video

De un clip de pantalla verde directamente a un MP4 de cristal pastel.

![El clip original de pantalla verde y cuadros con dos combinaciones](docs/images/video.jpg)

### Keep Colour

Conserva solo el color característico de un personaje.

![Keep Colour desactivado y activado: con él activado, la chaqueta amarilla sigue siendo amarilla](docs/images/keep_colour.jpg)

## 🧭 Cómo funciona

```mermaid
flowchart LR
    A["Escena 3D<br/>o video"] --> B["Cristal<br/>3D: material EEVEE<br/>Video: recorte + mapa de color"]
    B --> C["Compositor<br/>puntos LED · estrellas · purpurina<br/>borde · halo · bloom"]
    C --> D["Cielo<br/>degradado · patrones<br/>transparente · original"]
    D --> E["Cristal<br/>yumekawa"]
```

1. **Cristal:** en 3D, cada material se sustituye por un material de cristal pastel (EEVEE) que sigue leyendo los colores propios del modelo. Los materiales originales se guardan y Revert los recupera. En video, se recorta el fondo y el brillo se convierte en colores de cristal.
2. **Compositor:** el compositor de grupos de nodos de Blender 5 coloca los puntos LED, las estrellas, la purpurina, el borde, el halo y el bloom solo sobre el sujeto. El tamaño de los puntos y las estrellas se ajusta a la resolución.
3. **Cielo:** el fondo se dibuja al final: el degradado de tres colores de la paleta, uno de seis patrones, transparente o el fondo original del clip. Cada ajuste es un simple valor de nodo, así que el archivo se renderiza igual sin el complemento.

## 🚀 Primeros pasos

### Pídeselo a tu agente de IA (recomendado)

Si usas un agente de IA que puede trabajar en tu computadora (Claude Code, Codex, …), solo envía:

> Instala YumeDot siguiendo el AGENTS.md de https://github.com/kanaworksai-hue/yumedot y luego convierte este modelo (o video) en cristal pastel de ensueño en Blender.

Después, ajústalo con palabras sencillas mientras miras la vista previa:

- «Ponle un cielo nocturno»
- «Usa puntos de corazón»
- «Pon nubes en el fondo»
- «Más destellos»
- «Que la chaqueta amarilla siga amarilla»

### Instálalo tú mismo

**Requisitos:** Blender 5.0 o posterior (probado con Blender 5.2). Renderiza con EEVEE.

1. Descarga `yumedot-x.y.z.zip` desde [Releases](https://github.com/kanaworksai-hue/yumedot/releases/latest) (no lo descomprimas)
2. Blender → Edit → Preferences → Get Extensions → ⌄ arriba a la derecha → **Install from Disk…** → elige el zip

![Install from Disk](docs/images/install.jpg)

### Úsalo

**Escena 3D**

1. En la vista 3D pulsa **N** → pestaña **YumeDot**
2. Deja seleccionado **3D Scene** y pulsa **Make It Yumekawa** (activa Selected Objects Only para aplicarlo solo a la selección)
3. Elige una **Colour Palette** (paleta de colores) y un **Effect Style** (estilo de efecto); el fondo está en **Colours & Sky**. Usa **Shuffle** hasta que te guste
4. Revísalo en la vista de cámara y renderiza con **F12**. **Revert** te devuelve la escena original

**Video**

1. En la pestaña **YumeDot** elige **Video Clip** → **Open Video…** y selecciona el clip (se crea una escena nueva para él)
2. En **Video Settings**, elige el Background Removal (Green Screen, Blue Screen, Clip Alpha, Whole Frame) y el Output Size
3. Elige una paleta, un estilo y un fondo; luego **Render Video** genera el MP4 (con audio)

<p align="center">
  <img src="docs/images/panel.jpg" alt="El panel de YumeDot en Blender (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### Consejos para un gran resultado

- **Evalúa los puntos a la resolución final:** en una vista previa pequeña se difuminan en un tinte. Cambia su tamaño con **Dot Spacing** (píxeles a 1920 px; se ajusta a la resolución).
- **El sujeto se funde con el cielo:** cuando la paleta y el fondo se parecen demasiado, el panel muestra un aviso. Pulsa **Raise Halo**, o cambia de paleta o usa el fondo Starry Night.
- **El video necesita una pantalla limpia:** si quedan motas o una marca de agua en el fondo, pon **Clean Matte** en torno a 0.5. Los clips sin pantalla verde funcionan con Whole Frame y Original Background.
- **Protege un color característico:** en el panel **Crystal** pon **Keep Colour** en 1 y elige ese color como **Colour to Keep**.

## 🎛️ Qué puedes ajustar

<details>
<summary><b>Panel principal de YumeDot</b></summary>

| Ajuste | Qué hace |
|---|---|
| 3D Scene / Video Clip | Aplica a la escena 3D o a un video |
| Make It Yumekawa | Configura el cristal y el compositor en la escena 3D (o en los objetos seleccionados) |
| Open Video… / Render Video | Carga un clip en su propia escena / genera un MP4 con audio |
| Colour Palette | Yumekawa, Mermaid, Sakura, Midnight Galaxy, Candy Soda, Christmas, Pearl |
| Effect Style | LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust |
| Variation / Shuffle | Vuelve a generar los detalles (posición de las estrellas, centelleo de los puntos, …); el número recupera un resultado |
| Revert / Reset to Defaults | Restaura la escena / restablece los ajustes |

</details>

<details>
<summary><b>Crystal (3D)</b></summary>

| Ajuste | Qué hace |
|---|---|
| Pastel / Colour Saturation / Tint Amount | Cuánto se aclaran los colores hacia el blanco, su saturación, cuánto tinte de la paleta reciben |
| Nebula / Nebula Scale / Cracks | Nubes rosas, cian y violetas en el interior, su tamaño, finas fracturas blancas |
| Frosted Shell / Edge Line / Iridescence / Gloss | Capa blanca en la silueta y el lado iluminado, una línea de borde nítida, la franja de arcoíris, reflejos blancos |
| Keep Colour / Colour to Keep | Las superficies parecidas a este color conservan su propio color (p. ej., una chaqueta amarilla) |
| Shadow Softness / Light Scale | Anchura de la transición de luz a sombra, brillo (se ajusta automáticamente a partir de la luz principal) |

</details>

<details>
<summary><b>LED Dots</b></summary>

| Ajuste | Qué hace |
|---|---|
| Dot Shape | Circle, Square, Diamond, Star, Heart, Ring, Flower, Hexagon |
| Dot Spacing / Smallest Dot / Largest Dot | Distancia entre puntos (a 1920 px) y el tamaño del punto en las sombras y las luces frente a los tonos medios |
| Dot Strength / Dot Colours / Gap Shade | Brillo de los puntos, colores de la imagen frente a colores de la paleta, huecos más oscuros entre puntos |
| Highlight Fade Start / End | Por encima de este brillo los puntos se desvanecen para que las luces queden limpias |
| Dot Softness / Pixel Colours | Puntos bokeh suaves, colores escalonados de pantalla de videojuego |
| Honeycomb Rows / Scatter / Rainbow Dots / Hologram Lines | Desplaza una fila sí y otra no, posición y tamaño aleatorios, franjas de arcoíris en movimiento, líneas de escaneo con un brillo de arcoíris |
| Dot Shimmer / Shimmer Speed | Intensidad y velocidad del parpadeo de los puntos |

</details>

<details>
<summary><b>Stars & Glitter, Glow & Halo</b></summary>

| Ajuste | Qué hace |
|---|---|
| Star Strength / Star Amount / Star Spacing / Star Size | Brillo, cantidad, separación y longitud de los rayos de las estrellas de cuatro puntas |
| Twinkle Speed / Star Glow | Velocidad del titileo, el resplandor bokeh a su alrededor |
| Glitter / Glitter Amount | Destellos de un solo píxel que se regeneran cada dos fotogramas |
| Inner Rim / Rim Width | Brillo blanco justo dentro de la silueta |
| Halo / Halo Width | Luz blanca suave alrededor del sujeto |
| Bloom / Colour Fringe | Resplandor en las partes más brillantes, aberración cromática hacia las esquinas |

</details>

<details>
<summary><b>Colours & Sky, Video Settings</b></summary>

| Ajuste | Qué hace |
|---|---|
| Backdrop | Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights, Original Background (video), Transparent |
| Sky Top / Sky Middle / Sky Bottom / Crystal Tint / Shadow Tint / Frost Colour / Dot Colour 1–4 | Cambia cualquier color de la paleta |
| Background Removal / Key Colour | Green Screen, Blue Screen, Clip Alpha, Whole Frame, y el color que se elimina |
| Crystal Colour / Pastel Grade / Clean Matte | Cuánto del brillo del clip se convierte en colores de cristal (0 conserva los colores originales), una corrección pastel, eliminar motas del recorte |
| Output Size / Keep Audio | Same as Clip, 1080p o 4K; incluir el audio del clip en el MP4 |

</details>

## ❓ Preguntas frecuentes

<details>
<summary><b>¿Funciona con Cycles?</b></summary>

YumeDot está hecho para EEVEE. Make It Yumekawa cambia el motor de render a EEVEE y la transformación de vista a Standard (Revert restaura tus ajustes). Los puntos y las estrellas los dibuja el compositor, así que míralos en un render (F12) o en la vista previa renderizada de la vista de cámara.
</details>

<details>
<summary><b>¿Qué tipo de video funciona?</b></summary>

Lo ideal: un sujeto delante de una pantalla verde o azul lisa (por ejemplo, un clip de IA generado con "green screen background"). Los clips con transparencia (secuencia PNG, ProRes 4444, WebM) pueden usar su propio canal alfa. Para procesar toda la imagen, incluido el fondo, elige Whole Frame.
</details>

<details>
<summary><b>Mi personaje se volvió lila por completo.</b></summary>

Ese es el look de cristal, pero si un color debe conservarse, pon Keep Colour en 1 en el panel Crystal y elígelo como Colour to Keep. Para acercar todo a los colores originales, baja Tint Amount y sube Colour Saturation.
</details>

<details>
<summary><b>No veo los puntos / son demasiado finos.</b></summary>

En una vista previa pequeña los puntos se difuminan; revísalos a la resolución final. Si siguen siendo demasiado finos, sube Dot Spacing (p. ej., 14–20).
</details>

<details>
<summary><b>¿Puedo recuperar mi escena original?</b></summary>

Sí. Revert restaura los materiales, el motor de render, la transformación de vista, la transparencia de película y el compositor. El video siempre recibe su propia escena nueva, así que tu escena 3D nunca se toca.
</details>

<details>
<summary><b>¿Puedo usar las imágenes y los videos con fines comerciales?</b></summary>

Sí. Los renders y videos que hagas con YumeDot son obra tuya y puedes usarlos comercialmente con libertad. La GPL solo cubre el código del complemento, no lo que creas con él. No hace falta dar crédito, pero `Made with YumeDot by @KanaWorks_AI` siempre es bienvenido.
</details>

## 📝 Créditos

YumeDot es gratuito, incluido el uso comercial.

**Si redistribuyes, modificas o incluyes el complemento** (forks, versiones modificadas, adaptaciones, paquetes o productos que lo contengan, gratuitos o de pago), es **obligatorio** mantener esta línea sin cambios en la descripción del complemento y en su documentación (un término adicional según la sección 7(b) de la GPLv3; consulta [NOTICE.md](NOTICE.md)):

```
YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
```

**Las imágenes y videos que hagas** no necesitan crédito. Si quieres añadirlo, esta línea en la publicación o la descripción es muy bienvenida:

```
Made with YumeDot by @KanaWorks_AI
```

## ⭐ Apoya con una estrella

Si te gusta YumeDot, pulsa **⭐ Star** arriba a la derecha de la [página del repositorio](https://github.com/kanaworksai-hue/yumedot). Es gratis y toma un segundo.

- **Llega a más gente:** con más estrellas es más fácil encontrarlo en GitHub.
- **Mantiene vivas las actualizaciones:** es lo que hace que sigan llegando nuevos estilos y fondos.

Los reportes de errores y las ideas en [Issues](https://github.com/kanaworksai-hue/yumedot/issues), o tus obras publicadas en X con [@KanaWorks_AI](https://x.com/KanaWorks_AI), también significan mucho.

## 🧩 Complementos de KanaWorks

Complementos gratuitos y de código abierto para Blender del mismo autor. Cada uno funciona con una sola petición a tu agente de IA.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/yumedot"><img src="docs/social_preview.png" width="300" alt="YumeDot"></a><br><b>YumeDot</b> (esta página)<br><sub>3D y video convertidos en cristal pastel de ensueño, con puntos LED y estrellas que titilan</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kagibari/main/docs/social_preview.png" width="300" alt="Kagibari"></a><br><b><a href="https://github.com/kanaworksai-hue/kagibari">Kagibari</a></b><br><sub>Cualquier malla convertida en amigurumi de ganchillo o peluche, con rigs incluidos</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>Praderas, árboles y cielos de fondo de anime, además de estanques, cascadas y clima, con un clic</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D convertido en dibujo a tinta: tramado, lápiz, aguafuerte, tramas de manga</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D convertido en arte pintado a mano: óleo, acuarela, crayón, cel de anime</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D convertido en 2.5D pictórico y brillante, con destellos de diamante triturado y luz de estrellas</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D convertido en un look de cómic tierno con sombras de color y semitonos de corazones o estrellas</sub></td>
<td align="center" width="50%"></td>
</tr>
</table>

## 🛠️ Desarrollo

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

## 📄 Licencia y créditos

- **Este complemento:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC). Publicado bajo [GPL-3.0-or-later](LICENSE), con un término adicional que pide atribución al redistribuirlo ([NOTICE.md](NOTICE.md)).
- **Marca:** el nombre KanaWorks_AI, el logotipo y el personaje Kana pertenecen a Tokyo AI Visuals LLC y **no** están cubiertos por la GPL. Consulta [docs/brand](docs/brand/README.md).
- El look se basa en el estilo de posefecto Y2K / yumekawaii de "puntos LED × cristal pastel" popular en redes sociales, recreado desde cero con materiales y el compositor de Blender.
- Los personajes y objetos de las imágenes se diseñaron con IA de generación de imágenes para este proyecto y se convirtieron a 3D con un servicio de imagen a 3D.
- **Blender** es una marca registrada de la Blender Foundation. Este es un proyecto independiente, sin afiliación ni respaldo de la Blender Foundation.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="Kana, la mascota de KanaWorks_AI, saludando"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>Si YumeDot te resulta útil, una ⭐ hace que llegue la próxima actualización. Más proyectos: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
