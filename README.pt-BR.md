<div align="center">

<img src="docs/assets/banner-pt.jpg" alt="YumeDot: com um clique, transforma 3D e vídeo em cristal pastel de sonho. Um add-on gratuito para Blender" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>Um projeto KanaWorks_AI</b></a>&nbsp;·&nbsp;<a href="#-add-ons-da-kanaworks">Veja a série</a></p>

[日本語](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md) | **Português** | [Español](README.es.md)

[🎨 Galeria](#-galeria) · [🚀 Primeiros passos](#-primeiros-passos) · [🎛️ O que dá para ajustar](#️-o-que-dá-para-ajustar) · [❓ Perguntas frequentes](#-perguntas-frequentes) · [⭐ Deixe uma estrela](#-apoie-com-uma-estrela)

</div>

**YumeDot** é um add-on gratuito para Blender que transforma uma cena 3D ou um vídeo em **cristal pastel de sonho** com um clique — o visual *yumekawaii*: um corpo leitoso de cristal de bala, uma fina **tela de pontos de LED** nas sombras, **estrelas de quatro pontas cintilando**, um contorno branco fosco e um brilho suave, tudo sobre um céu pastel que vai do amarelo-limão ao rosa.

Para um modelo 3D, aperte **Make It Yumekawa**. Para um vídeo com fundo verde (um clipe gerado por IA, por exemplo), use **Open Video…** para obter o mesmo visual e renderizar um MP4 com o áudio do clipe. Você também pode pedir a um agente de IA que faça tudo, da instalação ao render final, com uma única frase.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="Cinco modelos 3D (em cima) e os mesmos modelos depois do YumeDot (embaixo)" width="820">
  <br><sub>Em cima: os modelos originais. Embaixo: um clique em Make It Yumekawa, com as configurações padrão (só o coelho usa Keep Colour para manter a jaqueta amarela).</sub>
</p>

## ✨ Recursos

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>Um clique</b><br><sub>Cristal, pontos, estrelas, brilho e céu de uma vez</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-video.png" width="72" alt=""><br><b>3D e vídeo</b><br><sub>De clipes com fundo verde a um MP4 com áudio</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-variety.png" width="72" alt=""><br><b>7 × 12 × 9 visuais</b><br><sub>Combine qualquer paleta, estilo e fundo</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>Pronto para agentes de IA</b><br><sub>Uma frase da instalação à prévia</sub></td>
</tr>
</table>

- **Cristal de bala:** as cores do próprio modelo ficam pastel, as sombras viram um lilás frio em vez de escuras, o lado iluminado e a silhueta ganham uma casca branca fosca, uma fina faixa de arco-íris corre pela borda, nuvens de nebulosa e rachaduras sutis ficam no interior, e reflexos brancos nítidos captam a luz.
- **Tela de pontos de LED:** o tamanho dos pontos acompanha o brilho, os realces ficam limpos e os pontos tremeluzem devagar. 8 formatos de ponto (círculo, quadrado, losango, estrela, coração, anel, flor, hexágono), além de fileiras em colmeia, dispersão, pontos de arco-íris, cores pixeladas e linhas de varredura de holograma.
- **Brilho e cintilância:** estrelas de quatro pontas cintilando com brilho bokeh, glitter de um único pixel, uma borda interna, um halo, bloom e um toque de franja de cor.
- **Funciona com vídeo:** faz o chroma key de fundo verde, fundo azul, do canal alfa do próprio clipe ou usa o quadro inteiro, mapeia o brilho em cores de cristal e adiciona os mesmos pontos e estrelas. Clipes pequenos de IA são renderizados com 1920 px no lado maior, para os pontos continuarem nítidos. O áudio original é mantido.
- **Misture e combine:** 7 paletas × 12 estilos × 9 fundos, todos independentes — qualquer combinação funciona. **Shuffle** (embaralhar) sorteia os detalhes de novo, e o número da variação traz um resultado de volta.
- **Keep Colour:** superfícies próximas de uma cor escolhida mantêm a própria cor (a jaqueta característica de um personagem, por exemplo), mesmo sob os efeitos de holograma e arco-íris.
- **Tudo ao vivo:** cada configuração é atualizada na hora e pode receber keyframes. **Revert** restaura a cena.
- **Interface em English, 日本語, 简体中文 e 한국어:** segue o idioma do Blender automaticamente, ou escolha um no menu 🌐 do painel.

## 🎨 Galeria

### 12 estilos

O mesmo fantasminha nos 12 estilos, em close para dar para ver os pontos.

![12 estilos: LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust](docs/images/styles.jpg)

### Combinações

Só de combinar uma paleta, um estilo e um fundo, o clima inteiro muda.

![Oito combinações: morango, bule, casinha de cogumelo, fantasma, carro, bolo e dois coelhos](docs/images/combos.jpg)

### 9 fundos

Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights e Transparent (o vídeo também pode manter o Original Background). Os que têm padrão se movem devagar.

![O mesmo coelho em oito fundos](docs/images/backgrounds.jpg)

### Vídeo também

De um clipe com fundo verde direto para um MP4 de cristal pastel.

![O clipe original com fundo verde e quadros com duas combinações](docs/images/video.jpg)

### Keep Colour

Mantenha só a cor característica de um personagem.

![Keep Colour desligado e ligado: com ele ligado, a jaqueta amarela continua amarela](docs/images/keep_colour.jpg)

## 🧭 Como funciona

```mermaid
flowchart LR
    A["Cena 3D<br/>ou vídeo"] --> B["Cristal<br/>3D: material EEVEE<br/>Vídeo: key + mapa de cores"]
    B --> C["Compositor<br/>pontos de LED · estrelas · glitter<br/>borda · halo · bloom"]
    C --> D["Céu<br/>degradê · padrões<br/>transparente · original"]
    D --> E["Cristal<br/>yumekawa"]
```

1. **Cristal:** no 3D, cada material é trocado por um material de cristal pastel (EEVEE) que continua lendo as cores do próprio modelo. Os materiais originais são guardados, e Revert os traz de volta. No vídeo, o fundo é removido por chroma key e o brilho é mapeado em cores de cristal.
2. **Compositor:** o compositor de grupos de nós do Blender 5 aplica os pontos de LED, as estrelas, o glitter, a borda, o halo e o bloom só sobre o objeto principal. O tamanho dos pontos e das estrelas acompanha a resolução.
3. **Céu:** o fundo é desenhado por último: o degradê de três cores da paleta, um de seis padrões, transparente ou o fundo original do clipe. Cada configuração é um valor de nó comum, então o arquivo renderiza igual mesmo sem o add-on.

## 🚀 Primeiros passos

### Peça ao seu agente de IA (recomendado)

Se você usa um agente de IA que consegue trabalhar no seu computador (Claude Code, Codex, …), é só mandar:

> Instale o YumeDot seguindo o AGENTS.md em https://github.com/kanaworksai-hue/yumedot e depois transforme este modelo (ou vídeo) em cristal pastel de sonho no Blender.

Depois, ajuste com palavras simples enquanto olha a prévia:

- "Coloque um céu noturno"
- "Use pontos de coração"
- "Ponha nuvens no fundo"
- "Mais brilho"
- "Mantenha a jaqueta amarela amarela"

### Instale você mesmo

**Requisitos:** Blender 5.0 ou mais recente (testado no Blender 5.2). Renderiza com EEVEE.

1. Baixe `yumedot-x.y.z.zip` em [Releases](https://github.com/kanaworksai-hue/yumedot/releases/latest) (não descompacte)
2. Blender → Edit → Preferences → Get Extensions → ⌄ no canto superior direito → **Install from Disk…** → escolha o zip

![Install from Disk](docs/images/install.jpg)

### Como usar

**Cena 3D**

1. Na janela 3D, aperte **N** → aba **YumeDot**
2. Deixe **3D Scene** selecionado e aperte **Make It Yumekawa** (ative Selected Objects Only para afetar só a seleção)
3. Escolha uma **Colour Palette** (paleta de cores) e um **Effect Style** (estilo de efeito); o fundo fica em **Colours & Sky**. Use **Shuffle** até gostar do resultado
4. Confira na visão da câmera e renderize com **F12**. **Revert** devolve a cena original

**Vídeo**

1. Na aba **YumeDot**, escolha **Video Clip** → **Open Video…** e selecione o clipe (uma cena nova é criada para ele)
2. Em **Video Settings**, escolha a Background Removal (remoção de fundo: Green Screen, Blue Screen, Clip Alpha, Whole Frame) e o Output Size (tamanho de saída)
3. Escolha paleta, estilo e fundo; depois **Render Video** grava o MP4 (com áudio)

<p align="center">
  <img src="docs/images/panel.jpg" alt="O painel do YumeDot no Blender (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### Dicas para um ótimo resultado

- **Avalie os pontos na resolução final:** numa prévia pequena eles se misturam e viram só um tom. Mude o tamanho deles com **Dot Spacing** (em pixels a 1920 px; acompanha a resolução).
- **Objeto se misturando ao céu:** quando a paleta e o fundo ficam parecidos demais, o painel mostra um aviso. Aperte **Raise Halo**, ou troque a paleta, ou use o fundo Starry Night.
- **Vídeo pede um fundo limpo:** se sobrarem pontinhos ou uma marca d'água no fundo, ajuste **Clean Matte** para cerca de 0.5. Clipes sem fundo verde funcionam com Whole Frame e Original Background.
- **Proteja uma cor característica:** no painel **Crystal**, ajuste **Keep Colour** para 1 e escolha essa cor em **Colour to Keep**.

## 🎛️ O que dá para ajustar

<details>
<summary><b>Painel principal do YumeDot</b></summary>

| Configuração | O que faz |
|---|---|
| 3D Scene / Video Clip | Aplica na cena 3D ou em um vídeo |
| Make It Yumekawa | Configura o cristal e o compositor na cena 3D (ou nos objetos selecionados) |
| Open Video… / Render Video | Carrega um clipe numa cena própria / grava um MP4 com áudio |
| Colour Palette | Yumekawa, Mermaid, Sakura, Midnight Galaxy, Candy Soda, Christmas, Pearl |
| Effect Style | LED Dots, Dreamy Bokeh, Pixel Screen, Heart Dots, Starry Glitter, Clear Crystal, Soap Bubbles, Flower Dots, Honeycomb Tiles, Hologram, Rainbow LED, Stardust |
| Variation / Shuffle | Sorteia os detalhes de novo (posição das estrelas, tremulação dos pontos, …); o número traz um resultado de volta |
| Revert / Reset to Defaults | Restaura a cena / redefine as configurações |

</details>

<details>
<summary><b>Crystal (3D)</b></summary>

| Configuração | O que faz |
|---|---|
| Pastel / Colour Saturation / Tint Amount | Quanto as cores são clareadas em direção ao branco, a saturação delas, quanto do tom da paleta elas recebem |
| Nebula / Nebula Scale / Cracks | Nuvens rosa, ciano e violeta no interior, o tamanho delas, fraturas brancas finas |
| Frosted Shell / Edge Line / Iridescence / Gloss | Casca branca na silhueta e no lado iluminado, uma linha de borda nítida, a faixa de arco-íris, reflexos brancos |
| Keep Colour / Colour to Keep | Superfícies próximas desta cor mantêm a própria cor (por exemplo, uma jaqueta amarela) |
| Shadow Softness / Light Scale | Largura da transição entre luz e sombra, brilho (definido automaticamente a partir da luz principal) |

</details>

<details>
<summary><b>LED Dots</b></summary>

| Configuração | O que faz |
|---|---|
| Dot Shape | Circle, Square, Diamond, Star, Heart, Ring, Flower, Hexagon |
| Dot Spacing / Smallest Dot / Largest Dot | Distância entre os pontos (a 1920 px) e o tamanho do ponto nas áreas escuras e claras em relação aos meios-tons |
| Dot Strength / Dot Colours / Gap Shade | Quão brilhantes são os pontos, cores da imagem ou cores da paleta, espaços mais escuros entre os pontos |
| Highlight Fade Start / End | Acima deste brilho os pontos somem, para os realces ficarem limpos |
| Dot Softness / Pixel Colours | Pontos suaves tipo bokeh, cores em degraus de tela de videogame |
| Honeycomb Rows / Scatter / Rainbow Dots / Hologram Lines | Desloca uma fileira sim, outra não, posição e tamanho aleatórios, faixas de arco-íris em movimento, linhas de varredura com reflexo de arco-íris |
| Dot Shimmer / Shimmer Speed | Com que intensidade e velocidade os pontos tremeluzem |

</details>

<details>
<summary><b>Stars & Glitter, Glow & Halo</b></summary>

| Configuração | O que faz |
|---|---|
| Star Strength / Star Amount / Star Spacing / Star Size | Brilho, quantidade, espaçamento e comprimento dos raios das estrelas de quatro pontas |
| Twinkle Speed / Star Glow | Velocidade da cintilação, o brilho bokeh em volta delas |
| Glitter / Glitter Amount | Brilho de um único pixel que é sorteado de novo a cada dois quadros |
| Inner Rim / Rim Width | Brilho branco logo por dentro da silhueta |
| Halo / Halo Width | Luz branca suave em volta do objeto |
| Bloom / Colour Fringe | Brilho nas partes mais claras, aberração cromática em direção aos cantos |

</details>

<details>
<summary><b>Colours & Sky, Video Settings</b></summary>

| Configuração | O que faz |
|---|---|
| Backdrop | Pastel Gradient, Sunburst Glow, Dreamy Clouds, Starry Night, Y2K Checker, Candy Stripes, Bokeh Lights, Original Background (vídeo), Transparent |
| Sky Top / Sky Middle / Sky Bottom / Crystal Tint / Shadow Tint / Frost Colour / Dot Colour 1–4 | Altere qualquer cor da paleta |
| Background Removal / Key Colour | Green Screen, Blue Screen, Clip Alpha, Whole Frame, e a cor removida |
| Crystal Colour / Pastel Grade / Clean Matte | Quanto do brilho do clipe vira cores de cristal (0 mantém as cores originais), uma correção de cor pastel, remoção de pontinhos do key |
| Output Size / Keep Audio | Same as Clip, 1080p ou 4K; coloca o áudio do clipe no MP4 |

</details>

## ❓ Perguntas frequentes

<details>
<summary><b>Funciona com o Cycles?</b></summary>

O YumeDot foi feito para o EEVEE. Make It Yumekawa muda o motor de render para EEVEE e a transformação de visualização para Standard (Revert restaura suas configurações). Os pontos e as estrelas são desenhados pelo compositor, então veja-os num render (F12) ou na prévia renderizada da visão da câmera.
</details>

<details>
<summary><b>Que tipo de vídeo funciona?</b></summary>

O ideal: um objeto na frente de um fundo verde ou azul liso (por exemplo, um clipe de IA gerado com "green screen background"). Clipes com transparência (sequência PNG, ProRes 4444, WebM) podem usar o próprio canal alfa. Para processar a imagem inteira, incluindo o fundo, escolha Whole Frame.
</details>

<details>
<summary><b>Meu personagem ficou todo lilás.</b></summary>

Esse é o visual de cristal, mas se alguma cor precisa ficar, ajuste Keep Colour para 1 no painel Crystal e escolha essa cor em Colour to Keep. Para deixar tudo mais perto das cores originais, diminua Tint Amount e aumente Colour Saturation.
</details>

<details>
<summary><b>Não consigo ver os pontos / eles estão finos demais.</b></summary>

Numa prévia pequena os pontos desaparecem; confira na resolução final. Se ainda estiverem finos demais, aumente Dot Spacing (por exemplo, 14–20).
</details>

<details>
<summary><b>Consigo recuperar minha cena original?</b></summary>

Sim. Revert restaura os materiais, o motor de render, a transformação de visualização, a transparência do filme e o compositor. O vídeo sempre ganha uma cena nova própria, então sua cena 3D nunca é alterada.
</details>

<details>
<summary><b>Posso usar as imagens e os vídeos comercialmente?</b></summary>

Sim. Os renders e vídeos que você faz com o YumeDot são obra sua, livres para uso comercial. A GPL cobre só o código do add-on, não o que você cria com ele. Não é preciso dar crédito, mas `Made with YumeDot by @KanaWorks_AI` é sempre bem-vindo.
</details>

## 📝 Crédito

O YumeDot é gratuito, inclusive para uso comercial.

**Ao redistribuir, modificar ou incluir o add-on em outro pacote** (forks, versões modificadas, ports, pacotes ou produtos que o incluam, gratuitos ou pagos), é **obrigatório** manter esta linha sem alterações na descrição do add-on e na documentação dele (um termo adicional conforme a seção 7(b) da GPLv3; veja [NOTICE.md](NOTICE.md)):

```
YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
```

**As imagens e os vídeos que você faz** não precisam de crédito. Se quiser incluir um, esta linha na postagem ou na descrição é muito bem-vinda:

```
Made with YumeDot by @KanaWorks_AI
```

## ⭐ Apoie com uma estrela

Se você gostou do YumeDot, aperte **⭐ Star** no canto superior direito da [página do repositório](https://github.com/kanaworksai-hue/yumedot). É grátis e leva um segundo.

- **Chega a mais gente:** mais estrelas deixam o projeto mais fácil de encontrar no GitHub.
- **Mantém as atualizações vindo:** é isso que faz novos estilos e fundos continuarem chegando.

Relatos de bugs e ideias de recursos em [Issues](https://github.com/kanaworksai-hue/yumedot/issues), ou seus trabalhos postados no X marcando [@KanaWorks_AI](https://x.com/KanaWorks_AI), também significam muito.

## 🧩 Add-ons da KanaWorks

Add-ons gratuitos e de código aberto para Blender, do mesmo autor. Cada um funciona com um único pedido ao seu agente de IA.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/yumedot"><img src="docs/social_preview.png" width="300" alt="YumeDot"></a><br><b>YumeDot</b> (esta página)<br><sub>3D e vídeo em cristal pastel de sonho, com pontos de LED e estrelas cintilando</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kagibari/main/docs/social_preview.png" width="300" alt="Kagibari"></a><br><b><a href="https://github.com/kanaworksai-hue/kagibari">Kagibari</a></b><br><sub>Qualquer malha em amigurumi de crochê ou pelúcia, com rigs inclusos</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>Campos, árvores e céus de cenário de anime, além de lagos, cachoeiras e clima, com um clique</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D em arte de traço a nanquim: hachura, lápis, gravura, retícula</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D em arte pintada à mão: óleo, aquarela, giz de cera, cel de anime</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D em pintura 2.5D cintilante, com brilho de diamante triturado e luz de estrelas</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D num visual fofo de quadrinhos, com sombras coloridas e retícula de corações ou estrelas</sub></td>
<td align="center" width="50%"></td>
</tr>
</table>

## 🛠️ Desenvolvimento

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

## 📄 Licença e créditos

- **Este add-on:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC). Lançado sob a [GPL-3.0-or-later](LICENSE), com um termo adicional que pede atribuição em caso de redistribuição ([NOTICE.md](NOTICE.md)).
- **Marca:** o nome KanaWorks_AI, o logotipo e a personagem Kana pertencem à Tokyo AI Visuals LLC e **não** são cobertos pela GPL. Veja [docs/brand](docs/brand/README.md).
- O visual se baseia no estilo de pós-efeito Y2K / yumekawaii "pontos de LED × cristal pastel", popular nas redes sociais, recriado do zero com materiais e o compositor do Blender.
- Os personagens e objetos das imagens foram desenhados com IA de geração de imagens para este projeto e transformados em 3D com um serviço de imagem para 3D.
- **Blender** é uma marca registrada da Blender Foundation. Este é um projeto independente, sem afiliação nem endosso da Blender Foundation.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="Kana, a mascote da KanaWorks_AI, acenando"></a>

<p><b>Feito com ♥ por <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>Se o YumeDot te ajuda, uma ⭐ garante a próxima atualização. Mais projetos: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
