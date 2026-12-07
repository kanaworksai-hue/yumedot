# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
"""UI in English, 日本語, 简体中文 and 한국어.

1. Automatic: set Blender's language (Preferences > Interface > Translation) and YumeDot follows,
   tooltips included, through Blender's own translation system.
2. By hand: the 🌐 menu in the panel header (or the add-on preferences) picks a language for the panel.

Shared terms follow Blender's official translations (ブルーム / 泛光 / 블룸, コンポジター / 合成器 / 합성기,
レンダー / 渲染 / 렌더 ...).
"""
import re

import bpy

PACKAGE = __package__

# msgid: (Japanese, Simplified Chinese, Korean)
UI = {
    # panels, sections, misc
    "YumeDot": ("ゆめドット (YumeDot)", "梦幻点点 (YumeDot)", "유메닷 (YumeDot)"),
    "Crystal": ("クリスタル", "水晶", "크리스탈"),
    "Video Settings": ("動画の設定", "视频设置", "동영상 설정"),
    "LED Dots": ("LEDドット", "LED 网点", "LED 도트"),
    "Stars & Glitter": ("星とグリッター", "星光与闪粉", "별과 글리터"),
    "Glow & Halo": ("グローとハロー", "辉光与光晕", "글로우와 헤일로"),
    "Colours & Sky": ("色と空", "颜色与天空", "색과 하늘"),
    "Auto": ("自動", "自动", "자동"),
    "Language": ("言語", "语言", "언어"),
    "UI Language": ("UIの言語", "界面语言", "UI 언어"),
    "Language of the YumeDot panel. Automatic follows Blender's own language":
        ("YumeDot パネルの言語。自動は Blender の言語に合わせます", "YumeDot 面板的语言。自动＝跟随 Blender 的语言",
         "YumeDot 패널 언어. 자동은 Blender 언어를 따릅니다"),
    "Automatic (follow Blender)": ("自動（Blender に合わせる）", "自动（跟随 Blender）", "자동 (Blender 따르기)"),
    "3D Scene": ("3Dシーン", "3D 场景", "3D 씬"),
    "Video Clip": ("動画クリップ", "视频片段", "동영상 클립"),
    # top-level properties
    "Apply To": ("対象", "应用对象", "적용 대상"),
    "Turn the objects of this scene into crystal": ("このシーンのオブジェクトをクリスタルにします",
                                                    "把本场景的物体变成水晶", "이 씬의 오브젝트를 크리스탈로 만듭니다"),
    "Apply the effect to a video clip in its own scene": ("専用のシーンで動画クリップにエフェクトをかけます",
                                                          "在单独的场景里给视频片段加效果",
                                                          "전용 씬에서 동영상 클립에 효과를 적용합니다"),
    "Colour Palette": ("カラーパレット", "配色", "색상 팔레트"),
    "Effect Style": ("エフェクトスタイル", "效果风格", "효과 스타일"),
    "Variation": ("バリエーション", "变体", "변형"),
    "Reproducible variation of the current palette and style (0 = as designed). Shuffle picks a new number":
        ("いまのパレットとスタイルの再現できるバリエーション（0 = 基本形）。シャッフルで新しい番号を選びます",
         "当前配色和风格的可复现变体（0＝原设计）。点「随机一下」换一个编号",
         "현재 팔레트와 스타일의 재현 가능한 변형 (0 = 기본). 셔플로 새 번호를 고릅니다"),
    "Dot Shape": ("ドットの形", "网点形状", "도트 모양"),
    "Backdrop": ("背景", "背景", "배경"),
    "Selected Objects Only": ("選択中のオブジェクトのみ", "仅选中物体", "선택한 오브젝트만"),
    "Only turn the selected objects into crystal": ("選択中のオブジェクトだけをクリスタルにします", "只把选中的物体变成水晶",
                                                    "선택한 오브젝트만 크리스탈로 만듭니다"),
    "Video File": ("動画ファイル", "视频文件", "동영상 파일"),
    "The video this scene processes": ("このシーンで加工する動画", "本场景处理的视频", "이 씬에서 처리하는 동영상"),
    "Background Removal": ("背景の切り抜き", "背景抠除", "배경 제거"),
    "Output Size": ("出力サイズ", "输出尺寸", "출력 크기"),
    "Keep Audio": ("音声を残す", "保留音频", "오디오 유지"),
    "Add the clip's sound so the rendered MP4 keeps it": ("クリップの音声を追加して、書き出した MP4 に残します",
                                                          "加入片段的声音，渲染出的 MP4 会保留音频",
                                                          "클립의 소리를 추가해 렌더링한 MP4에 남깁니다"),
    # palettes
    "Yumekawa": ("ゆめかわ", "梦幻可爱", "유메카와"),
    "Lilac crystal on a lemon-to-pink sky": ("レモン色からピンクの空にライラックのクリスタル", "柠檬黄到粉色的天空配淡紫水晶",
                                             "레몬색에서 핑크로 이어지는 하늘에 라일락 크리스탈"),
    "Mermaid": ("マーメイド", "人鱼", "머메이드"),
    "Aqua and mint, sea-glass blue shadows": ("アクアとミント、シーグラスのような青い影", "水蓝和薄荷，海玻璃般的蓝色阴影",
                                              "아쿠아와 민트, 씨글라스 같은 푸른 그림자"),
    "Sakura": ("さくら", "樱花", "벚꽃"),
    "Soft cherry-blossom pinks": ("やさしい桜色のピンク", "柔和的樱花粉", "부드러운 벚꽃 핑크"),
    "Midnight Galaxy": ("ミッドナイトギャラクシー", "午夜星河", "미드나잇 갤럭시"),
    "Glowing crystal on a deep violet night sky": ("深い紫の夜空に光るクリスタル", "深紫色夜空中发光的水晶",
                                                   "짙은 보랏빛 밤하늘에 빛나는 크리스탈"),
    "Candy Soda": ("キャンディソーダ", "糖果汽水", "캔디 소다"),
    "Lemon, mint and sky blue pop": ("レモン・ミント・空色のポップな配色", "柠檬、薄荷和天蓝的流行配色",
                                     "레몬·민트·하늘색의 팝한 배색"),
    "Christmas": ("クリスマス", "圣诞", "크리스마스"),
    "Ruby crystal with gold and pine-green lights on a winter night": ("冬の夜に、ゴールドと松の緑のライトをまとったルビー色のクリスタル",
                                                                      "冬夜里点缀金色和松绿灯光的红宝石水晶",
                                                                      "겨울밤, 골드와 솔잎 초록 불빛을 두른 루비 크리스탈"),
    "Pearl": ("パール", "珍珠", "펄"),
    "White pearl and silver, almost no colour": ("白いパールとシルバー、ほとんど色なし", "白珍珠和银色，几乎无彩色",
                                                 "흰 펄과 실버, 거의 무채색"),
    # styles
    "Fine LED dot screen in the shadows, twinkling stars (the classic look)":
        ("影の部分に細かい LED ドット、きらめく星（定番の見た目）", "暗部细密的 LED 网点和闪烁星光（经典效果）",
         "그림자에 촘촘한 LED 도트, 반짝이는 별 (기본 룩)"),
    "Dreamy Bokeh": ("ドリーミーボケ", "梦幻光斑", "드리미 보케"),
    "Big soft dots, lots of glow and sparkle": ("大きくやわらかいドット、たっぷりのグローときらめき", "大而柔和的网点，大量辉光和闪光",
                                                "크고 부드러운 도트, 풍성한 글로우와 반짝임"),
    "Pixel Screen": ("ピクセルスクリーン", "像素屏", "픽셀 스크린"),
    "Square LED pixels over the whole crystal, game-screen feel": ("クリスタル全体に四角い LED ピクセル、ゲーム画面風",
                                                                   "整个水晶铺满方形 LED 像素，游戏屏幕感",
                                                                   "크리스탈 전체에 네모난 LED 픽셀, 게임 화면 느낌"),
    "Heart Dots": ("ハートドット", "爱心网点", "하트 도트"),
    "Tiny hearts instead of dots": ("ドットの代わりに小さなハート", "用小爱心代替网点", "도트 대신 작은 하트"),
    "Starry Glitter": ("星くずグリッター", "星屑闪粉", "별빛 글리터"),
    "Four-point star dots and dense glitter": ("四方向の星のドットと濃いグリッター", "四角星网点和密集闪粉",
                                               "네 갈래 별 도트와 촘촘한 글리터"),
    "Clear Crystal": ("クリアクリスタル", "清透水晶", "클리어 크리스탈"),
    "Mostly clean crystal, only a whisper of dots": ("ほぼ透明なクリスタルに、ほんの少しのドット", "以干净水晶为主，只有一点点网点",
                                                     "거의 깨끗한 크리스탈에 도트는 아주 살짝"),
    # shapes
    "Circle": ("丸", "圆形", "원"),
    "Round LED dots": ("丸い LED ドット", "圆形 LED 网点", "둥근 LED 도트"),
    "Square": ("四角", "方形", "사각형"),
    "Square pixels": ("四角いピクセル", "方形像素", "네모난 픽셀"),
    "Diamond": ("ひし形", "菱形", "마름모"),
    "Diamond dots": ("ひし形のドット", "菱形网点", "마름모 도트"),
    "Star": ("星", "星形", "별"),
    "Four-point star dots": ("四方向の星のドット", "四角星网点", "네 갈래 별 도트"),
    "Heart": ("ハート", "爱心", "하트"),
    "Tiny hearts": ("小さなハート", "小爱心", "작은 하트"),
    # keying
    "Green Screen": ("グリーンバック", "绿幕", "그린 스크린"),
    "Remove a green background": ("緑の背景を抜きます", "抠掉绿色背景", "초록 배경을 제거합니다"),
    "Blue Screen": ("ブルーバック", "蓝幕", "블루 스크린"),
    "Remove a blue background": ("青の背景を抜きます", "抠掉蓝色背景", "파란 배경을 제거합니다"),
    "Clip Alpha": ("クリップのアルファ", "片段自带透明", "클립 알파"),
    "Use the clip's own transparency (PNG / ProRes 4444 / WebM)": ("クリップ自体の透明部分を使います（PNG / ProRes 4444 / WebM）",
                                                                   "使用片段自带的透明通道（PNG / ProRes 4444 / WebM）",
                                                                   "클립 자체의 투명도를 사용합니다 (PNG / ProRes 4444 / WebM)"),
    "Whole Frame": ("画面全体", "整个画面", "화면 전체"),
    "No keying: the effect covers the whole frame": ("切り抜きなし：画面全体にエフェクトをかけます", "不抠像：效果覆盖整个画面",
                                                     "키잉 없음: 화면 전체에 효과를 적용합니다"),
    # backdrops
    "Pastel Gradient": ("パステルグラデーション", "粉彩渐变", "파스텔 그러데이션"),
    "Three-colour gradient sky": ("3色グラデーションの空", "三色渐变天空", "3색 그러데이션 하늘"),
    "Original Background": ("元の背景", "原背景", "원래 배경"),
    "Video: keep the clip's own background": ("動画：クリップ自体の背景を残します", "视频：保留片段原来的背景",
                                              "동영상: 클립 자체의 배경을 유지합니다"),
    "Transparent": ("透過", "透明", "투명"),
    "Transparent background (PNG / EXR output)": ("透明な背景（PNG / EXR で書き出し）", "透明背景（输出 PNG / EXR）",
                                                  "투명 배경 (PNG / EXR 출력)"),
    # sizes
    "Same as Clip": ("クリップと同じ", "与片段相同", "클립과 같게"),
    "Render at the clip's own resolution": ("クリップと同じ解像度でレンダーします", "按片段原分辨率渲染",
                                            "클립과 같은 해상도로 렌더링합니다"),
    "1080p": ("1080p", "1080p", "1080p"),
    "Long edge 1920 px (sharp dots on small AI clips)": ("長辺 1920 px（小さな AI 動画でもドットがくっきり）",
                                                         "长边 1920 像素（小尺寸 AI 视频的网点也清晰）",
                                                         "긴 변 1920px (작은 AI 영상도 도트가 선명)"),
    "4K": ("4K", "4K", "4K"),
    "Long edge 3840 px": ("長辺 3840 px", "长边 3840 像素", "긴 변 3840px"),
    # crystal
    "Pastel": ("パステル", "粉彩度", "파스텔"),
    "How far the object's colours are lifted towards white": ("オブジェクトの色をどれだけ白に近づけるか", "物体颜色向白色提亮的程度",
                                                              "오브젝트 색을 얼마나 흰색 쪽으로 올릴지"),
    "Colour Saturation": ("色の彩度", "颜色饱和度", "색 채도"),
    "Saturation of the object's own colours": ("オブジェクト本来の色の彩度", "物体原有颜色的饱和度", "오브젝트 본래 색의 채도"),
    "Tint Amount": ("色味の強さ", "色调强度", "색조 강도"),
    "How much the crystal takes the palette's tint colour": ("パレットの色味をどれだけ乗せるか", "水晶染上配色主色的程度",
                                                             "팔레트 색조를 얼마나 입힐지"),
    "Nebula": ("星雲", "星云", "성운"),
    "Pink / cyan / violet clouds inside the crystal core": ("クリスタルの芯に浮かぶピンク・シアン・紫の雲", "水晶内部的粉、青、紫色云团",
                                                            "크리스탈 속의 핑크·시안·보라 구름"),
    "Nebula Scale": ("星雲の大きさ", "星云缩放", "성운 크기"),
    "Size of the nebula clouds (higher = smaller clouds)": ("星雲の雲の大きさ（大きい値 = 小さな雲）", "星云云团的大小（数值越大云团越小）",
                                                           "성운 구름 크기 (값이 클수록 작은 구름)"),
    "Cracks": ("ひび", "裂纹", "균열"),
    "Thin white crystal fractures": ("細く白いクリスタルのひび", "细细的白色水晶裂纹", "가늘고 흰 크리스탈 균열"),
    "Frosted Shell": ("すりガラスの殻", "磨砂外壳", "반투명 껍질"),
    "Milky white shell on the silhouette and on the side facing the light": (
        "シルエットと光の当たる面にミルキーな白い殻", "轮廓和受光面呈乳白色外壳", "실루엣과 빛을 받는 면에 우윳빛 흰 껍질"),
    "Edge Line": ("エッジライン", "边缘线", "가장자리 선"),
    "Crisp white line right at the silhouette": ("シルエットのきわにくっきりした白い線", "轮廓边缘一条清晰的白线",
                                                 "실루엣 가장자리에 선명한 흰 선"),
    "Iridescence": ("虹色", "虹彩", "무지갯빛"),
    "Thin-film rainbow band along the silhouette": ("シルエットに沿った薄膜の虹色", "沿轮廓的薄膜彩虹带", "실루엣을 따라 생기는 박막 무지개"),
    "Gloss": ("光沢", "光泽", "광택"),
    "Crisp white highlights": ("くっきりした白いハイライト", "清晰的白色高光", "선명한 흰 하이라이트"),
    "Shadow Softness": ("影のやわらかさ", "阴影柔和度", "그림자 부드러움"),
    "Width of the soft light-to-shadow transition": ("光から影へのやわらかい移り変わりの幅", "明暗之间柔和过渡的宽度",
                                                     "빛에서 그림자로 넘어가는 폭"),
    "Light Scale": ("ライトスケール", "光照比例", "라이트 스케일"),
    "Set by the setup from the key light; change it if the crystal looks too dark or burnt out":
        ("セットアップ時にキーライトから設定されます。暗すぎる・白飛びする時に調整してください",
         "设置时根据主光源自动计算；水晶太暗或过曝时调整", "설정 시 키 라이트로 정해집니다. 너무 어둡거나 날아가면 조절하세요"),
    # video
    "Crystal Colour": ("クリスタル色", "水晶色", "크리스탈 색"),
    "Video: map the clip's brightness onto lilac crystal colours (0 keeps the original colours)":
        ("動画：クリップの明るさをライラックのクリスタル色に置き換えます（0 で元の色のまま）",
         "视频：把片段的明暗映射成淡紫水晶色（0＝保留原色）", "동영상: 클립 밝기를 라일락 크리스탈 색으로 바꿉니다 (0은 원래 색)"),
    "Pastel Grade": ("パステル補正", "粉彩调色", "파스텔 보정"),
    "Video: pastel grade on the subject (softer saturation, tint, lift)": ("動画：被写体をパステル調に（彩度を抑え、色味を乗せ、明るく）",
                                                                         "视频：给主体做粉彩调色（降饱和、染色、提亮）",
                                                                         "동영상: 피사체를 파스텔 톤으로 (채도 낮춤, 색조, 밝게)"),
    # dots
    "Dot Spacing": ("ドット間隔", "网点间距", "도트 간격"),
    "Distance between dots in pixels (at 1920 px; scales with resolution)": ("ドットの間隔（1920 px 基準、解像度に合わせて変わります）",
                                                                            "网点间距，单位像素（以 1920 像素为基准，随分辨率缩放）",
                                                                            "도트 사이 거리 (1920px 기준, 해상도에 맞춰 변함)"),
    "Smallest Dot": ("最小のドット", "最小网点", "가장 작은 도트"),
    "Dot size in the darkest and brightest areas, as a share of the spacing": (
        "いちばん暗い所と明るい所のドットの大きさ（間隔に対する割合）", "最暗处和最亮处网点的大小（占间距的比例）",
        "가장 어둡고 밝은 곳의 도트 크기 (간격 대비 비율)"),
    "Largest Dot": ("最大のドット", "最大网点", "가장 큰 도트"),
    "Dot size in the mid-tones, as a share of the spacing": ("中間の明るさのドットの大きさ（間隔に対する割合）",
                                                             "中间调网点的大小（占间距的比例）", "중간 밝기의 도트 크기 (간격 대비 비율)"),
    "Subject and background colours are very close": ("被写体と背景の色が近すぎます", "主体和背景颜色太接近",
                                                       "피사체와 배경 색이 너무 비슷합니다"),
    "Clean Matte": ("マットのクリーンアップ", "清理抠像", "매트 정리"),
    "Video: remove small specks and watermark text from the key (try 0.5 on AI clips with a watermark; may thin out fine hair)": (
        "動画：キーに残る小さなゴミや透かし文字を消します（透かし入りの AI 動画は 0.5 を試してください。細い髪が薄くなることがあります）",
        "视频：去掉抠像里残留的小杂点和水印文字（带水印的 AI 视频可以试 0.5；细发丝可能会变淡）",
        "동영상: 키에 남은 작은 잡티와 워터마크 글자를 지웁니다 (워터마크가 있는 AI 영상은 0.5를 시도하세요. 가는 머리카락이 옅어질 수 있음)"),
    "Dot Softness": ("ドットのぼかし", "网点柔化", "도트 부드러움"),
    "Soft, blurry dot edges (bokeh)": ("ドットのふちをふんわりぼかす（ボケ）", "网点边缘柔和模糊（光斑感）", "도트 가장자리를 부드럽게 흐림 (보케)"),
    "Pixel Colours": ("ピクセル色", "像素色阶", "픽셀 색"),
    "Flatten the dot colours into a few steps, like a game screen": ("ドットの色を数段階にまとめてゲーム画面風に",
                                                                     "把网点颜色压成几个色阶，像游戏画面", "도트 색을 몇 단계로 줄여 게임 화면처럼"),
    "Dot Strength": ("ドットの強さ", "网点强度", "도트 강도"),
    "How bright the dots shine": ("ドットの光り方", "网点发光的亮度", "도트가 빛나는 정도"),
    "Dot Colours": ("ドットの色", "网点颜色", "도트 색"),
    "0 = dots take the image colour, 1 = palette colours": ("0 = 画像の色、1 = パレットの色", "0＝取画面颜色，1＝用配色颜色",
                                                            "0 = 이미지 색, 1 = 팔레트 색"),
    "Gap Shade": ("すき間の陰", "间隙暗度", "틈새 음영"),
    "Slightly darker gaps between dots, like a real LED screen": ("本物の LED 画面のように、ドットのすき間を少し暗く",
                                                                  "像真的 LED 屏一样让网点间隙稍暗",
                                                                  "실제 LED 화면처럼 도트 사이를 살짝 어둡게"),
    "Highlight Fade Start": ("ハイライトのフェード開始", "高光淡出起点", "하이라이트 페이드 시작"),
    "Dots start to fade out above this brightness": ("この明るさからドットが消え始めます", "高于此亮度网点开始淡出",
                                                     "이 밝기부터 도트가 사라지기 시작합니다"),
    "Highlight Fade End": ("ハイライトのフェード終了", "高光淡出终点", "하이라이트 페이드 끝"),
    "No dots above this brightness (bright areas stay clean)": ("この明るさ以上はドットなし（明るい所はすっきり）",
                                                                "高于此亮度没有网点（亮部保持干净）",
                                                                "이 밝기 이상은 도트 없음 (밝은 곳은 깨끗하게)"),
    "Dot Shimmer": ("ドットのゆらめき", "网点闪动", "도트 일렁임"),
    "Dots flicker gently over time": ("時間とともにドットがやさしくゆらめきます", "网点随时间轻轻闪动", "시간에 따라 도트가 부드럽게 깜빡입니다"),
    "Shimmer Speed": ("ゆらめきの速さ", "闪动速度", "일렁임 속도"),
    "Speed of the dot shimmer": ("ドットのゆらめきの速さ", "网点闪动的速度", "도트 일렁임 속도"),
    # stars
    "Star Strength": ("星の強さ", "星光强度", "별 강도"),
    "Strength of the twinkling four-point stars": ("きらめく四方向の星の強さ", "闪烁四角星的强度", "반짝이는 네 갈래 별의 강도"),
    "Star Spacing": ("星の間隔", "星光间距", "별 간격"),
    "Average distance between star slots (pixels at 1920 px)": ("星の置き場所の平均間隔（1920 px 基準）", "星光位置的平均间距（以 1920 像素为基准）",
                                                                "별 자리 사이 평균 거리 (1920px 기준)"),
    "Star Amount": ("星の量", "星光数量", "별 양"),
    "Share of star slots that hold a star": ("星が入る場所の割合", "有星光的位置所占比例", "별이 들어가는 자리의 비율"),
    "Star Size": ("星の大きさ", "星光大小", "별 크기"),
    "Length of the star rays (pixels at 1920 px)": ("星の光線の長さ（1920 px 基準）", "星芒长度（以 1920 像素为基准）",
                                                    "별 광선 길이 (1920px 기준)"),
    "Twinkle Speed": ("きらめきの速さ", "闪烁速度", "반짝임 속도"),
    "How fast the stars twinkle": ("星がきらめく速さ", "星光闪烁的速度", "별이 반짝이는 속도"),
    "Star Glow": ("星のグロー", "星光辉光", "별 글로우"),
    "Soft bokeh glow around every star": ("星のまわりのやわらかいボケの光", "每颗星周围柔和的光斑", "별 주위의 부드러운 보케 빛"),
    "Glitter": ("グリッター", "闪粉", "글리터"),
    "Single-pixel glitter that re-rolls every other frame": ("2フレームごとに入れ替わる1ピクセルのグリッター", "每两帧重新随机的单像素闪粉",
                                                             "2프레임마다 바뀌는 1픽셀 글리터"),
    "Glitter Amount": ("グリッターの量", "闪粉数量", "글리터 양"),
    "How many pixels glitter": ("きらめくピクセルの量", "闪烁像素的多少", "반짝이는 픽셀의 양"),
    # glow
    "Inner Rim": ("内側のリム", "内侧边缘光", "안쪽 림"),
    "Frosted white glow just inside the silhouette": ("シルエットのすぐ内側のすりガラスのような白い光", "轮廓内侧的磨砂白光",
                                                      "실루엣 바로 안쪽의 반투명한 흰 빛"),
    "Rim Width": ("リムの幅", "边缘光宽度", "림 폭"),
    "Width of the inner rim (pixels at 1920 px)": ("内側のリムの幅（1920 px 基準）", "内侧边缘光宽度（以 1920 像素为基准）",
                                                   "안쪽 림 폭 (1920px 기준)"),
    "Halo": ("ハロー", "光晕", "헤일로"),
    "Soft white glow around the subject": ("被写体のまわりのやわらかい白い光", "主体周围柔和的白色光晕", "피사체 주위의 부드러운 흰 빛"),
    "Halo Width": ("ハローの幅", "光晕宽度", "헤일로 폭"),
    "Width of the halo (pixels at 1920 px)": ("ハローの幅（1920 px 基準）", "光晕宽度（以 1920 像素为基准）", "헤일로 폭 (1920px 기준)"),
    "Bloom": ("ブルーム", "泛光", "블룸"),
    "Glow on the brightest parts": ("いちばん明るい部分の光のにじみ", "最亮部分的辉光", "가장 밝은 부분의 번짐"),
    "Colour Fringe": ("色ずれ", "色散", "색 번짐"),
    "A touch of chromatic aberration towards the corners": ("画面の端に少しだけ色収差", "画面边角处轻微的色差", "화면 가장자리에 살짝 색수차"),
    # colours
    "Sky Top": ("空・上", "天空·上", "하늘 위"),
    "Background gradient: top": ("背景グラデーションの上", "背景渐变：顶部", "배경 그러데이션: 위"),
    "Sky Middle": ("空・中", "天空·中", "하늘 가운데"),
    "Background gradient: middle": ("背景グラデーションの中間", "背景渐变：中间", "배경 그러데이션: 가운데"),
    "Sky Bottom": ("空・下", "天空·下", "하늘 아래"),
    "Background gradient: bottom": ("背景グラデーションの下", "背景渐变：底部", "배경 그러데이션: 아래"),
    "Crystal Tint": ("クリスタルの色味", "水晶主色", "크리스탈 색조"),
    "Main crystal colour": ("クリスタルのメインの色", "水晶的主色", "크리스탈의 주 색"),
    "Shadow Tint": ("影の色", "阴影色", "그림자 색"),
    "Colour the crystal takes in shadow (never dark)": ("影になった所の色（暗くはなりません）", "水晶在阴影处的颜色（不会变暗）",
                                                        "그림자 부분의 색 (어두워지지 않음)"),
    "Frost Colour": ("すりガラスの色", "磨砂色", "반투명 색"),
    "Colour of the frosted shell, rim and halo": ("すりガラスの殻・リム・ハローの色", "磨砂外壳、边缘光和光晕的颜色",
                                                  "반투명 껍질·림·헤일로 색"),
    "Dot Colour 1": ("ドットの色 1", "网点颜色 1", "도트 색 1"),
    "Most dots": ("ほとんどのドット", "大部分网点", "대부분의 도트"),
    "Dot Colour 2": ("ドットの色 2", "网点颜色 2", "도트 색 2"),
    "Dot Colour 3": ("ドットの色 3", "网点颜色 3", "도트 색 3"),
    "Dot Colour 4": ("ドットの色 4", "网点颜色 4", "도트 색 4"),
    "Dot and nebula colour": ("ドットと星雲の色", "网点和星云颜色", "도트와 성운 색"),
    "Key Colour": ("キーの色", "抠像颜色", "키 색상"),
    "Screen colour removed from the video": ("動画から抜くスクリーンの色", "从视频中抠掉的幕布颜色", "동영상에서 제거할 스크린 색"),
    # operator options
    "New Scene": ("新しいシーン", "新建场景", "새 씬"),
    "Make a separate scene for the video (recommended)": ("動画用に別のシーンを作ります（おすすめ）", "为视频单独新建场景（推荐）",
                                                          "동영상용 씬을 따로 만듭니다 (권장)"),
    # styles added in 1.0 (round 7)
    "Soap Bubbles": ("シャボン玉", "肥皂泡", "비눗방울"),
    "Hollow bubble rings in honeycomb rows with a rainbow sheen": ("ハニカム状に並ぶ中空のシャボン玉リング、虹色のつや",
                                                                    "蜂巢排列的空心泡泡环，带彩虹光泽",
                                                                    "벌집 배열의 속이 빈 비눗방울 링, 무지갯빛 광택"),
    "Flower Dots": ("お花ドット", "小花网点", "꽃 도트"),
    "Little five-petal flowers in honeycomb rows": ("ハニカム状に並ぶ小さな五弁の花", "蜂巢排列的五瓣小花",
                                                    "벌집 배열의 작은 다섯 잎 꽃"),
    "Honeycomb Tiles": ("ハニカムタイル", "蜂巢瓷砖", "벌집 타일"),
    "Hexagon tiles over the whole crystal, like a mosaic screen": ("クリスタル全体に六角形のタイル、モザイク画面のように",
                                                                   "整个水晶铺满六角形瓷砖，像马赛克屏幕",
                                                                   "크리스탈 전체에 육각형 타일, 모자이크 화면처럼"),
    "Hologram": ("ホログラム", "全息", "홀로그램"),
    "Scan lines, a sliding rainbow sheen and colour fringing": ("走査線、流れる虹色のつや、色ずれ", "扫描线、流动的彩虹光泽和色散",
                                                                "주사선, 흐르는 무지갯빛 광택, 색 번짐"),
    "Rainbow LED": ("レインボーLED", "彩虹 LED", "레인보우 LED"),
    "Honeycomb LED dots in pastel rainbow bands that drift slowly": ("ゆっくり流れるパステル虹色の帯に染まるハニカムLEDドット",
                                                                     "缓缓流动的粉彩彩虹色带中的蜂巢 LED 网点",
                                                                     "천천히 흐르는 파스텔 무지개 띠 속 벌집 LED 도트"),
    "Stardust": ("スターダスト", "星尘", "스타더스트"),
    "No grid: scattered dust of dots in random sizes, lots of stars": ("グリッドなし：大きさの違うドットが散らばり、星がたくさん",
                                                                       "没有网格：大小随机的网点散落如尘，星星很多",
                                                                       "격자 없음: 크기가 제각각인 도트가 흩뿌려지고 별이 가득"),
    # shapes
    "Ring": ("リング", "圆环", "링"),
    "Hollow bubble rings": ("中空のシャボン玉リング", "空心泡泡环", "속이 빈 비눗방울 링"),
    "Flower": ("お花", "小花", "꽃"),
    "Five-petal flowers": ("五弁の花", "五瓣花", "다섯 잎 꽃"),
    "Hexagon": ("六角形", "六角形", "육각형"),
    "Hexagon tiles": ("六角形のタイル", "六角形瓷砖", "육각형 타일"),
    # backdrops
    "Sunburst Glow": ("サンバースト", "放射光芒", "선버스트"),
    "Radial glow from the centre with soft turning rays": ("中心から広がる光と、ゆっくり回るやわらかな光線",
                                                           "从中心散开的光晕和缓缓转动的柔和光线",
                                                           "중심에서 퍼지는 빛과 천천히 도는 부드러운 광선"),
    "Dreamy Clouds": ("ゆめかわ雲", "梦幻云朵", "몽환 구름"),
    "Soft clouds drifting across the pastel sky": ("パステルの空を流れるやわらかな雲", "在粉彩天空中飘动的柔软云朵",
                                                   "파스텔 하늘을 흐르는 부드러운 구름"),
    "Starry Night": ("星空", "星空夜", "별밤"),
    "Deep violet night sky with twinkling stars": ("きらめく星の深いバイオレットの夜空", "闪烁星星的深紫色夜空",
                                                   "별이 반짝이는 짙은 보랏빛 밤하늘"),
    "Y2K Checker": ("Y2Kチェック", "Y2K 棋盘格", "Y2K 체크"),
    "Pastel checkerboard": ("パステルの市松模様", "粉彩棋盘格", "파스텔 체크무늬"),
    "Candy Stripes": ("キャンディストライプ", "糖果条纹", "캔디 스트라이프"),
    "Diagonal candy stripes that scroll slowly": ("ゆっくり流れる斜めのキャンディストライプ", "缓缓滚动的斜向糖果条纹",
                                                  "천천히 흐르는 사선 캔디 스트라이프"),
    "Bokeh Lights": ("玉ボケ", "光斑", "보케 조명"),
    "Soft round lights in the dot colours, floating upwards": ("ドットの色をしたやわらかな丸い光が、ふわっと上へ",
                                                               "网点颜色的柔和圆形光斑，缓缓向上飘",
                                                               "도트 색의 부드러운 둥근 빛이 위로 떠오릅니다"),
    # dot settings
    "Honeycomb Rows": ("ハニカム配置", "蜂巢排列", "벌집 배열"),
    "Shift every other row of dots by half a step (honeycomb layout)": ("1行おきにドットを半歩ずらします（ハニカム配置）",
                                                                        "每隔一行把网点错开半格（蜂巢排列）",
                                                                        "한 줄 걸러 도트를 반 칸 어긋나게 합니다 (벌집 배열)"),
    "Scatter": ("ばらつき", "散布", "흩뿌리기"),
    "Move every dot to a random spot and give it a random size (stardust)": ("ドットを位置も大きさもランダムに散らします（スターダスト）",
                                                                             "让每个网点的位置和大小都随机（星尘）",
                                                                             "도트마다 위치와 크기를 무작위로 (스타더스트)"),
    "Rainbow Dots": ("虹色ドット", "彩虹网点", "무지개 도트"),
    "Colour the dots with drifting pastel rainbow bands": ("流れるパステル虹色の帯でドットを色づけ", "用流动的粉彩彩虹色带给网点上色",
                                                          "흐르는 파스텔 무지개 띠로 도트에 색을 입힙니다"),
    "Hologram Lines": ("ホログラム線", "全息线", "홀로그램 선"),
    "Scan lines, a sliding rainbow sheen and a slow scan bar on the crystal": ("クリスタルに走査線・流れる虹色のつや・ゆっくり動くスキャンバー",
                                                                               "水晶上的扫描线、流动的彩虹光泽和缓慢移动的扫描条",
                                                                               "크리스탈 위 주사선, 흐르는 무지갯빛 광택, 천천히 움직이는 스캔 바"),
    "Keep Colour": ("色を残す", "保留颜色", "색 유지"),
    "Surfaces close to the Keep Colour keep their own colour (e.g. a character's signature jacket)": (
        "「残す色」に近い部分は元の色のまま（キャラクターの象徴的なジャケットなど）",
        "接近「要保留的颜色」的部分保持原色（比如角色标志性的夹克）",
        "「유지할 색」에 가까운 부분은 원래 색 그대로 (캐릭터의 상징적인 재킷 등)"),
    "Colour to Keep": ("残す色", "要保留的颜色", "유지할 색"),
    "Surfaces of about this colour keep their own colour when Keep Colour is on": (
        "「色を残す」がオンのとき、この色に近い部分は元の色のまま", "开启「保留颜色」时，接近这个颜色的部分保持原色",
        "「색 유지」가 켜져 있으면 이 색에 가까운 부분은 원래 색 그대로"),
}

# operators: label and tooltip (registered under "Operator" and "*")
OPS = {
    "Make It Yumekawa": ("ゆめかわにする", "一键梦幻化", "유메카와로 만들기"),
    "Crystal material, LED dot screen, twinkling stars, halo and pastel sky in one click (whole scene, or only the "
    "selection when 'Selected Objects Only' is on)":
        ("クリスタル素材・LED ドット・きらめく星・ハロー・パステルの空をワンクリックで（シーン全体、または"
         "「選択中のオブジェクトのみ」がオンなら選択だけ）",
         "一键完成水晶材质、LED 网点、闪烁星光、光晕和粉彩天空（整个场景；勾选「仅选中物体」时只处理选中）",
         "크리스탈 재질·LED 도트·반짝이는 별·헤일로·파스텔 하늘을 원클릭으로 (씬 전체, 「선택한 오브젝트만」이면 선택만)"),
    "Open Video…": ("動画を開く…", "打开视频…", "동영상 열기…"),
    "Pick a video (MP4 / MOV / WebM / image sequence). A new scene is made for it, so your 3D scene stays untouched":
        ("動画を選びます（MP4 / MOV / WebM / 連番画像）。専用の新しいシーンを作るので、3D シーンはそのままです",
         "选择视频（MP4 / MOV / WebM / 序列帧）。会为它新建一个场景，不会动你的 3D 场景",
         "동영상을 고릅니다 (MP4 / MOV / WebM / 이미지 시퀀스). 새 씬을 만들어 3D 씬은 그대로 둡니다"),
    "Render Video": ("動画をレンダー", "渲染视频", "동영상 렌더"),
    "Render the whole clip to an MP4 next to the .blend file (Render > Render Animation)":
        ("クリップ全体を .blend の横に MP4 で書き出します（レンダー > アニメーションレンダリング）",
         "把整段片段渲染成 MP4，保存在 .blend 旁边（渲染 > 渲染动画）",
         "클립 전체를 .blend 옆에 MP4로 렌더링합니다 (렌더 > 애니메이션 렌더)"),
    "Shuffle": ("シャッフル", "随机一下", "셔플"),
    "Raise Halo": ("ハローを強める", "加强光晕", "헤일로 강화"),
    "Stronger white halo and rim so the subject stands out from a similar-coloured background": (
        "白いハローと縁を強めて、似た色の背景から被写体を浮かせます", "加强白色光晕和边缘，让主体从相近颜色的背景中跳出来",
        "흰 헤일로와 테두리를 강하게 해서 비슷한 색 배경에서 피사체를 돋보이게 합니다"),
    "New variation: dot spacing, star layout, nebula and sky hues are re-rolled around the current palette and style":
        ("新しいバリエーション：いまのパレットとスタイルのまま、ドット間隔・星の配置・星雲・空の色合いを振り直します",
         "新变体：在当前配色和风格基础上，重新随机网点间距、星光分布、星云和天空色调",
         "새 변형: 현재 팔레트와 스타일을 유지한 채 도트 간격·별 배치·성운·하늘 색조를 다시 뽑습니다"),
    "Revert": ("元に戻す", "还原", "되돌리기"),
    "Restore the original materials, compositor and render settings": ("元のマテリアル・コンポジター・レンダー設定に戻します",
                                                                       "恢复原来的材质、合成器和渲染设置",
                                                                       "원래 머티리얼·합성기·렌더 설정으로 되돌립니다"),
    "Reset to Defaults": ("初期値に戻す", "恢复默认", "기본값으로"),
    "Every setting back to its default (Yumekawa palette, LED Dots style)": ("すべての設定を初期値に（ゆめかわパレット・LED ドット）",
                                                                             "所有设置恢复默认（梦幻可爱配色＋LED 网点）",
                                                                             "모든 설정을 기본값으로 (유메카와 팔레트, LED 도트)"),
    "Set": ("設定", "设置", "설정"),
    "Choose this option": ("この項目を選びます", "选择此项", "이 항목을 선택합니다"),
    "Panel Language": ("パネルの言語", "面板语言", "패널 언어"),
    "Language of the YumeDot panel (Auto follows Blender)": ("YumeDot パネルの言語（自動は Blender に合わせます）",
                                                              "YumeDot 面板的语言（自动＝跟随 Blender）",
                                                              "YumeDot 패널 언어 (자동은 Blender를 따름)"),
}

# reports: English pattern -> template per language (ja, zh, ko)
REPORTS = [
    (r"Crystal on (\d+) object\(s\)", ("{0} 個のオブジェクトをクリスタルにしました", "已将 {0} 个物体变成水晶",
                                       "오브젝트 {0}개를 크리스탈로 만들었습니다")),
    (r"Nothing to turn into crystal: add or select a mesh, curve or text object",
     ("クリスタルにするものがありません。メッシュ・カーブ・テキストを追加または選択してください",
      "没有可以变成水晶的物体：请添加或选择网格、曲线或文字", "크리스탈로 만들 것이 없습니다. 메시·커브·텍스트를 추가하거나 선택하세요")),
    (r"Reverted (\d+) material\(s\)", ("{0} 個のマテリアルを元に戻しました", "已还原 {0} 个材质", "머티리얼 {0}개를 되돌렸습니다")),
    (r"Variation (\d+)", ("バリエーション {0}", "变体 {0}", "변형 {0}")),
    (r"No light in the scene: added 'YumeDot Key'", ("シーンにライトがないので「YumeDot Key」を追加しました",
                                                     "场景没有灯光：已添加「YumeDot Key」", "씬에 라이트가 없어 「YumeDot Key」를 추가했습니다")),
    (r"Video ready: (.+)", ("動画の準備ができました：{0}", "视频已就绪：{0}", "동영상 준비 완료: {0}")),
    (r"Choose a video file", ("動画ファイルを選んでください", "请选择视频文件", "동영상 파일을 고르세요")),
]

LANGS = ("JA", "ZH", "KO")
_IDX = {"JA": 0, "ZH": 1, "KO": 2}


def prefs(context=None):
    try:
        addon = (context or bpy.context).preferences.addons.get(PACKAGE)
        return addon.preferences if addon else None
    except AttributeError:
        return None


def language():
    """EN / JA / ZH / KO for the panel: the 🌐 choice, else Blender's own language."""
    p = prefs()
    choice = getattr(p, "ui_language", "AUTO") if p else "AUTO"
    if choice != "AUTO":
        return choice
    view = bpy.context.preferences.view
    if not view.use_translate_interface:
        return "EN"
    loc = bpy.app.translations.locale or ""
    if loc.startswith("ja"):
        return "JA"
    if loc.startswith("zh_HANS") or loc.startswith("zh_CN"):
        return "ZH"
    if loc.startswith("ko"):
        return "KO"
    return "EN"


def t(msg):
    """Panel text in the chosen language. Draw it with translate=False so Blender leaves it alone."""
    lang = language()
    if lang == "EN":
        return msg.strip()
    row = UI.get(msg) or OPS.get(msg) or UI.get(msg.strip())
    return row[_IDX[lang]] if row else msg.strip()


def report(msg):
    lang = language()
    if lang == "EN":
        return msg
    for pattern, templates in REPORTS:
        m = re.fullmatch(pattern, msg)
        if m:
            return templates[_IDX[lang]].format(*m.groups())
    return msg


class YumeDotPreferences(bpy.types.AddonPreferences):
    bl_idname = PACKAGE
    ui_language: bpy.props.EnumProperty(
        name="UI Language", default="AUTO",
        description="Language of the YumeDot panel. Automatic follows Blender's own language",
        items=[("AUTO", "Auto", "Automatic (follow Blender)"), ("EN", "English", ""), ("JA", "日本語", ""),
               ("ZH", "简体中文", ""), ("KO", "한국어", "")])

    def draw(self, context):
        self.layout.prop(self, "ui_language")


def _dictionary():
    out = {"ja_JP": {}, "zh_HANS": {}, "ko_KR": {}}
    for table, ctxs in ((UI, ("*",)), (OPS, ("Operator", "*"))):
        for msg, row in table.items():
            for loc, text in zip(("ja_JP", "zh_HANS", "ko_KR"), row):
                for c in ctxs:
                    out[loc][(c, msg)] = text
    out["zh_CN"] = out["zh_HANS"]
    out["ja"] = out["ja_JP"]
    return out


def register():
    bpy.utils.register_class(YumeDotPreferences)
    try:
        bpy.app.translations.register(PACKAGE, _dictionary())
    except ValueError:
        bpy.app.translations.unregister(PACKAGE)
        bpy.app.translations.register(PACKAGE, _dictionary())


def unregister():
    try:
        bpy.app.translations.unregister(PACKAGE)
    except ValueError:
        pass
    bpy.utils.unregister_class(YumeDotPreferences)
