<div align="center">

<img src="docs/assets/banner-ko.jpg" alt="YumeDot: 클릭 한 번으로 3D와 동영상을 몽환적인 파스텔 크리스탈로. Blender 무료 애드온" width="820">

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

<p><a href="https://github.com/kanaworksai-hue"><img src="docs/brand/kanaworks-mark.png" height="22" alt="" align="absmiddle"></a>&nbsp;<a href="https://github.com/kanaworksai-hue"><b>KanaWorks_AI 프로젝트</b></a>&nbsp;·&nbsp;<a href="#-kanaworks-애드온">시리즈 보기</a></p>

[日本語](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | **한국어** | [Português](README.pt-BR.md) | [Español](README.es.md)

[🎨 갤러리](#-갤러리) · [🚀 시작하기](#-시작하기) · [🎛️ 조정할 수 있는 것](#️-조정할-수-있는-것) · [❓ FAQ](#-faq) · [⭐ 스타 누르기](#-스타로-응원하기)

</div>

**YumeDot**(유메닷)은 3D 씬이나 동영상을 클릭 한 번으로 **몽환적인 파스텔 크리스탈**로 바꿔 주는 무료 Blender 애드온입니다. 이른바 *유메카와이* 룩으로, 밀키한 캔디 크리스탈 같은 몸체, 그림자 속에 촘촘히 박힌 **LED 도트 스크린**, **반짝이는 네 갈래 별**, 반투명한 흰 외곽선과 은은한 글로우를 레몬색에서 핑크로 이어지는 파스텔 하늘 위에 한꺼번에 입혀 줍니다.

3D 모델이라면 **유메카와로 만들기**를 누르기만 하면 됩니다. 그린 스크린 동영상(예를 들어 AI로 생성한 클립)은 **동영상 열기…** 버튼으로 같은 룩을 입히고, 클립의 오디오를 살린 MP4로 렌더링할 수 있습니다. 설치부터 최종 렌더까지 모든 과정을 AI 에이전트에게 한 문장으로 맡길 수도 있습니다.

<p align="center">
  <img src="docs/images/hero_before_after.jpg" alt="3D 모델 5개(위)와 YumeDot을 적용한 같은 모델(아래)" width="820">
  <br><sub>위: 원본 모델. 아래: 기본 설정으로 유메카와로 만들기를 한 번 누른 결과 (토끼만 노란 재킷을 지키려고 색 유지를 사용).</sub>
</p>

## ✨ 특징

<table>
<tr>
<td align="center" width="25%"><img src="docs/assets/icon-click.png" width="72" alt=""><br><b>클릭 한 번</b><br><sub>크리스탈, 도트, 별, 글로우, 하늘까지 한 번에</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-video.png" width="72" alt=""><br><b>3D와 동영상</b><br><sub>그린 스크린 클립을 오디오 포함 MP4로</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-variety.png" width="72" alt=""><br><b>7 × 12 × 9가지 룩</b><br><sub>팔레트, 스타일, 배경을 자유롭게 조합</sub></td>
<td align="center" width="25%"><img src="docs/assets/icon-agent.png" width="72" alt=""><br><b>AI 에이전트 지원</b><br><sub>설치부터 미리보기까지 한 문장으로</sub></td>
</tr>
</table>

- **캔디 크리스탈:** 모델 본래의 색은 파스텔로 바뀌고, 그림자는 어두워지는 대신 차가운 라일락색이 됩니다. 빛을 받는 면과 실루엣은 반투명한 흰 껍질로 감싸이고, 가장자리를 따라 얇은 무지개 띠가 흐르며, 안쪽에는 성운 구름과 희미한 균열이 자리 잡고, 선명한 흰 하이라이트가 빛을 받습니다.
- **LED 도트 스크린:** 도트 크기는 밝기에 따라 달라지고, 하이라이트는 깨끗하게 유지되며, 도트가 천천히 일렁입니다. 도트 모양 8가지(원, 사각형, 마름모, 별, 하트, 링, 꽃, 육각형)에 더해 벌집 배열, 흩뿌리기, 무지개 도트, 픽셀 색, 홀로그램 주사선도 있습니다.
- **반짝임과 글로우:** 보케 빛을 두른 반짝이는 네 갈래 별, 1픽셀 글리터, 안쪽 림, 헤일로, 블룸, 그리고 살짝 더해지는 색 번짐.
- **동영상에도 OK:** 그린 스크린, 블루 스크린, 클립 자체의 알파, 또는 화면 전체를 대상으로 키잉하고, 밝기를 크리스탈 색으로 매핑한 뒤 같은 도트와 별을 더합니다. 작은 AI 클립은 긴 변 1920px로 렌더링해 도트가 선명하게 유지됩니다. 원본 오디오도 그대로 남습니다.
- **자유로운 조합:** 팔레트 7종 × 스타일 12종 × 배경 9종이 모두 독립적이라 어떤 조합이든 가능합니다. **셔플**로 디테일을 다시 뽑고, 변형 번호로 마음에 든 결과를 다시 불러올 수 있습니다.
- **색 유지:** 지정한 색에 가까운 표면은 홀로그램이나 무지개 효과 아래에서도 본래의 색을 지킵니다(캐릭터의 트레이드마크인 재킷 등).
- **모두 실시간:** 모든 설정이 즉시 반영되고 키프레임도 넣을 수 있습니다. **되돌리기**로 씬을 원래대로 복원합니다.
- **UI는 English, 日本語, 简体中文, 한국어 지원:** Blender의 언어를 자동으로 따르며, 패널의 🌐 메뉴에서 직접 고를 수도 있습니다.

## 🎨 갤러리

### 12가지 스타일

같은 유령을 12가지 스타일로. 도트가 잘 보이도록 가까이 잘랐습니다.

![12가지 스타일: LED 도트, 드리미 보케, 픽셀 스크린, 하트 도트, 별빛 글리터, 클리어 크리스탈, 비눗방울, 꽃 도트, 벌집 타일, 홀로그램, 레인보우 LED, 스타더스트](docs/images/styles.jpg)

### 조합

팔레트, 스타일, 배경을 조합하는 것만으로 분위기가 확 달라집니다.

![조합 8가지: 딸기, 찻주전자, 버섯 집, 유령, 자동차, 케이크, 토끼 두 마리](docs/images/combos.jpg)

### 9가지 배경

파스텔 그러데이션, 선버스트, 몽환 구름, 별밤, Y2K 체크, 캔디 스트라이프, 보케 조명, 투명(동영상은 원래 배경도 유지 가능). 무늬가 있는 배경은 천천히 움직입니다.

![같은 토끼를 8가지 배경에](docs/images/backgrounds.jpg)

### 동영상에도

그린 스크린 클립에서 곧바로 파스텔 크리스탈 MP4로.

![원본 그린 스크린 클립과 두 가지 조합을 적용한 프레임](docs/images/video.jpg)

### 색 유지

캐릭터의 트레이드마크 색만 그대로 남길 수 있습니다.

![색 유지 끔과 켬: 켜면 노란 재킷이 노란색 그대로 남습니다](docs/images/keep_colour.jpg)

## 🧭 작동 방식

```mermaid
flowchart LR
    A["3D 씬<br/>또는 동영상"] --> B["크리스탈<br/>3D: EEVEE 머티리얼<br/>동영상: 키잉 + 색 매핑"]
    B --> C["컴포지터<br/>LED 도트 · 별 · 글리터<br/>림 · 헤일로 · 블룸"]
    C --> D["하늘<br/>그러데이션 · 무늬<br/>투명 · 원래 배경"]
    D --> E["유메카와<br/>크리스탈"]
```

1. **크리스탈:** 3D에서는 각 머티리얼을 모델 본래의 색을 그대로 읽어 들이는 파스텔 크리스탈 머티리얼(EEVEE)로 교체합니다. 원래 머티리얼은 보관되며 되돌리기로 복원됩니다. 동영상은 배경을 키잉으로 제거한 뒤 밝기를 크리스탈 색으로 매핑합니다.
2. **컴포지터:** Blender 5의 노드 그룹 컴포지터가 LED 도트, 별, 글리터, 림, 헤일로, 블룸을 피사체에만 겹칩니다. 도트와 별의 크기는 해상도에 맞춰 조정됩니다.
3. **하늘:** 배경은 마지막에 그립니다. 팔레트의 3색 그러데이션, 6가지 무늬 중 하나, 투명, 또는 클립의 원래 배경 중에서 고릅니다. 모든 설정은 일반 노드 값이므로 애드온 없이도 파일이 똑같이 렌더링됩니다.

## 🚀 시작하기

### AI 에이전트에게 맡기기 (추천)

컴퓨터에서 작업할 수 있는 AI 에이전트(Claude Code, Codex 등)를 사용한다면 이렇게만 보내면 됩니다.

> https://github.com/kanaworksai-hue/yumedot 의 AGENTS.md에 따라 YumeDot을 설치하고, Blender에서 이 모델(또는 동영상)을 몽환적인 파스텔 크리스탈로 만들어 줘.

그다음 미리보기를 보면서 평소 말투로 다듬어 보세요.

- "밤하늘로 바꿔 줘"
- "하트 도트로 해 줘"
- "배경에 구름을 넣어 줘"
- "반짝임을 더 많이"
- "노란 재킷은 노란색 그대로 남겨 줘"

### 직접 설치하기

**필요 환경:** Blender 5.0 이상(Blender 5.2에서 테스트). 렌더링은 EEVEE를 사용합니다.

1. [Releases](https://github.com/kanaworksai-hue/yumedot/releases/latest)에서 `yumedot-x.y.z.zip`을 다운로드합니다(압축은 풀지 마세요)
2. Blender → 편집 → 환경 설정 → 확장 프로그램 받기 → 오른쪽 위의 ⌄ → **디스크에서 설치…** → zip 파일 선택

![디스크에서 설치](docs/images/install.jpg)

### 사용법

**3D 씬**

1. 3D 뷰에서 **N** 키 → **YumeDot** 탭
2. **3D 씬**이 선택된 상태에서 **유메카와로 만들기**를 누릅니다(선택한 오브젝트에만 적용하려면 선택한 오브젝트만을 켜세요)
3. **색상 팔레트**와 **효과 스타일**을 고릅니다. 배경은 **색과 하늘**에 있습니다. 마음에 들 때까지 **셔플**하세요
4. 카메라 뷰에서 확인하고 **F12**로 렌더링합니다. **되돌리기**를 누르면 원래 씬으로 돌아갑니다

**동영상**

1. **YumeDot** 탭에서 **동영상 클립** → **동영상 열기…** 버튼을 눌러 클립을 고릅니다(클립용 새 씬이 만들어집니다)
2. **동영상 설정**에서 배경 제거(그린 스크린, 블루 스크린, 클립 알파, 화면 전체)와 출력 크기를 고릅니다
3. 팔레트, 스타일, 배경을 고른 뒤 **동영상 렌더**를 누르면 MP4(오디오 포함)가 저장됩니다

<p align="center">
  <img src="docs/images/panel.jpg" alt="Blender 안의 YumeDot 패널 (English, 日本語, 简体中文, 한국어)" width="820">
</p>

### 멋지게 완성하는 팁

- **도트는 최종 해상도에서 판단하세요:** 작은 미리보기에서는 도트가 뭉개져 색조처럼 보입니다. 크기는 **도트 간격**으로 바꿉니다(1920px 기준 픽셀 수이며 해상도에 맞춰 조정됩니다).
- **피사체가 하늘에 묻힐 때:** 팔레트와 배경 색이 너무 비슷하면 패널에 안내가 표시됩니다. **헤일로 강화**를 누르거나, 팔레트를 바꾸거나, 별밤 배경을 써 보세요.
- **동영상은 깨끗한 스크린이 좋습니다:** 배경에 잡티나 워터마크가 남으면 **매트 정리**를 0.5 정도로 설정하세요. 그린 스크린이 없는 클립은 화면 전체와 원래 배경을 조합하면 됩니다.
- **트레이드마크 색 지키기:** **크리스탈** 패널에서 **색 유지**를 1로 하고 그 색을 **유지할 색**으로 지정하세요.

## 🎛️ 조정할 수 있는 것

<details>
<summary><b>YumeDot 메인 패널</b></summary>

| 설정 | 기능 |
|---|---|
| 3D 씬 / 동영상 클립 | 3D 씬에 적용할지, 동영상에 적용할지 |
| 유메카와로 만들기 | 3D 씬(또는 선택한 오브젝트)에 크리스탈과 컴포지터를 설정 |
| 동영상 열기… / 동영상 렌더 | 클립을 전용 씬으로 불러오기 / 오디오 포함 MP4 저장 |
| 색상 팔레트 | 유메카와, 머메이드, 벚꽃, 미드나잇 갤럭시, 캔디 소다, 크리스마스, 펄 |
| 효과 스타일 | LED 도트, 드리미 보케, 픽셀 스크린, 하트 도트, 별빛 글리터, 클리어 크리스탈, 비눗방울, 꽃 도트, 벌집 타일, 홀로그램, 레인보우 LED, 스타더스트 |
| 변형 / 셔플 | 디테일(별 위치, 도트 일렁임 등)을 다시 뽑기. 번호로 결과를 다시 불러올 수 있음 |
| 되돌리기 / 기본값으로 | 씬 복원 / 설정 초기화 |

</details>

<details>
<summary><b>크리스탈 (3D)</b></summary>

| 설정 | 기능 |
|---|---|
| 파스텔 / 색 채도 / 색조 강도 | 색을 얼마나 흰색 쪽으로 올릴지, 채도, 팔레트 색조를 얼마나 입힐지 |
| 성운 / 성운 크기 / 균열 | 안쪽의 핑크·시안·보라 구름, 그 크기, 가늘고 흰 균열 |
| 반투명 껍질 / 가장자리 선 / 무지갯빛 / 광택 | 실루엣과 빛 받는 면의 흰 껍질, 선명한 가장자리 선, 무지개 띠, 흰 하이라이트 |
| 색 유지 / 유지할 색 | 이 색에 가까운 표면은 본래 색을 유지(예: 노란 재킷) |
| 그림자 부드러움 / 라이트 스케일 | 빛에서 그림자로 넘어가는 폭, 밝기(키 라이트에 맞춰 자동 설정) |

</details>

<details>
<summary><b>LED 도트</b></summary>

| 설정 | 기능 |
|---|---|
| 도트 모양 | 원, 사각형, 마름모, 별, 하트, 링, 꽃, 육각형 |
| 도트 간격 / 가장 작은 도트 / 가장 큰 도트 | 도트 사이 거리(1920px 기준), 어두운 곳·밝은 곳과 중간 밝기에서의 도트 크기 |
| 도트 강도 / 도트 색 / 틈새 음영 | 도트 밝기, 이미지 색과 팔레트 색의 비율, 도트 사이 틈을 어둡게 |
| 하이라이트 페이드 시작 / 끝 | 이 밝기 이상에서는 도트가 사라져 하이라이트가 깨끗하게 유지됨 |
| 도트 부드러움 / 픽셀 색 | 부드러운 보케 도트, 게임 화면 같은 계단식 색 |
| 벌집 배열 / 흩뿌리기 / 무지개 도트 / 홀로그램 선 | 한 줄 걸러 어긋나게 배치, 위치와 크기를 무작위로, 흐르는 무지개 띠, 무지갯빛 광택이 도는 주사선 |
| 도트 일렁임 / 일렁임 속도 | 도트가 깜빡이는 강도와 속도 |

</details>

<details>
<summary><b>별과 글리터, 글로우와 헤일로</b></summary>

| 설정 | 기능 |
|---|---|
| 별 강도 / 별 양 / 별 간격 / 별 크기 | 네 갈래 별의 밝기, 개수, 간격, 광선 길이 |
| 반짝임 속도 / 별 글로우 | 반짝이는 속도, 별 주위의 보케 빛 |
| 글리터 / 글리터 양 | 2프레임마다 바뀌는 1픽셀 반짝임 |
| 안쪽 림 / 림 폭 | 실루엣 바로 안쪽의 흰 빛 |
| 헤일로 / 헤일로 폭 | 피사체 주위의 부드러운 흰 빛 |
| 블룸 / 색 번짐 | 가장 밝은 부분의 빛 번짐, 화면 가장자리로 갈수록 생기는 색수차 |

</details>

<details>
<summary><b>색과 하늘, 동영상 설정</b></summary>

| 설정 | 기능 |
|---|---|
| 배경 | 파스텔 그러데이션, 선버스트, 몽환 구름, 별밤, Y2K 체크, 캔디 스트라이프, 보케 조명, 원래 배경(동영상), 투명 |
| 하늘 위 / 하늘 가운데 / 하늘 아래 / 크리스탈 색조 / 그림자 색 / 반투명 색 / 도트 색 1–4 | 팔레트의 모든 색을 변경 |
| 배경 제거 / 키 색상 | 그린 스크린, 블루 스크린, 클립 알파, 화면 전체, 그리고 제거할 색 |
| 크리스탈 색 / 파스텔 보정 / 매트 정리 | 클립의 밝기를 얼마나 크리스탈 색으로 바꿀지(0이면 원래 색 유지), 파스텔 톤 보정, 키잉 후 잡티 제거 |
| 출력 크기 / 오디오 유지 | 클립과 같게, 1080p, 4K 중 선택. 클립의 오디오를 MP4에 포함 |

</details>

## ❓ FAQ

<details>
<summary><b>Cycles에서도 쓸 수 있나요?</b></summary>

YumeDot은 EEVEE용으로 만들어졌습니다. 유메카와로 만들기를 누르면 렌더 엔진이 EEVEE로, 뷰 변환이 표준으로 바뀝니다(되돌리기로 원래 설정이 복원됩니다). 도트와 별은 컴포지터가 그리므로 렌더(F12)나 카메라 뷰의 렌더 미리보기에서 확인하세요.
</details>

<details>
<summary><b>어떤 동영상이 잘 되나요?</b></summary>

가장 좋은 건 단색 그린 스크린이나 블루 스크린 앞에 피사체가 있는 영상입니다(예: "green screen background"로 생성한 AI 클립). 투명도가 있는 클립(PNG 시퀀스, ProRes 4444, WebM)은 자체 알파를 쓸 수 있습니다. 배경까지 포함한 화면 전체를 처리하려면 화면 전체를 고르세요.
</details>

<details>
<summary><b>캐릭터 전체가 라일락색이 됐어요.</b></summary>

그게 크리스탈 룩이지만, 남기고 싶은 색이 있다면 크리스탈 패널에서 색 유지를 1로 하고 그 색을 유지할 색으로 지정하세요. 전체적으로 원래 색에 가깝게 하려면 색조 강도를 낮추고 색 채도를 올리세요.
</details>

<details>
<summary><b>도트가 안 보여요 / 너무 잘아요.</b></summary>

작은 미리보기에서는 도트가 뭉개져 보이지 않으니 최종 해상도에서 확인하세요. 그래도 너무 잘다면 도트 간격을 올리세요(예: 14–20).
</details>

<details>
<summary><b>원래 씬으로 되돌릴 수 있나요?</b></summary>

네. 되돌리기를 누르면 머티리얼, 렌더 엔진, 뷰 변환, 필름 투명도, 컴포지터가 복원됩니다. 동영상은 항상 새 씬을 따로 만들기 때문에 3D 씬은 전혀 건드리지 않습니다.
</details>

<details>
<summary><b>이미지와 동영상을 상업적으로 써도 되나요?</b></summary>

네. YumeDot으로 만든 렌더와 동영상은 여러분의 작품이며 상업적으로 자유롭게 쓸 수 있습니다. GPL은 애드온 코드에만 적용되고, 애드온으로 만든 결과물에는 적용되지 않습니다. 크레디트 표기는 필요 없지만 `Made with YumeDot by @KanaWorks_AI`를 넣어 주시면 언제나 환영입니다.
</details>

## 📝 크레디트 표기

YumeDot은 상업적 이용을 포함해 무료입니다.

**애드온을 재배포·수정·번들할 때**(포크, 수정판, 포팅, 애드온을 포함한 팩이나 제품. 유료·무료 불문)는 애드온 설명과 문서에 아래 문구를 그대로 남기는 것이 **필수**입니다(GPLv3 제7조 (b)에 따른 추가 조항. [NOTICE.md](NOTICE.md) 참고).

```
YumeDot by KanaWorks_AI (@KanaWorks_AI) — https://github.com/kanaworksai-hue/yumedot
```

**직접 만든 이미지와 동영상**에는 크레디트가 필요 없습니다. 넣고 싶다면 게시물이나 설명란에 이 문구를 넣어 주시면 무척 기쁩니다.

```
Made with YumeDot by @KanaWorks_AI
```

## ⭐ 스타로 응원하기

YumeDot이 마음에 드셨다면 [저장소 페이지](https://github.com/kanaworksai-hue/yumedot) 오른쪽 위의 **⭐ Star**를 눌러 주세요. 무료이고 1초면 됩니다.

- **더 많은 사람에게 닿습니다:** 스타가 많을수록 GitHub에서 찾기 쉬워집니다.
- **업데이트가 계속됩니다:** 새로운 스타일과 배경을 계속 만들어 가는 힘이 됩니다.

[Issues](https://github.com/kanaworksai-hue/yumedot/issues)에 남겨 주시는 버그 제보와 기능 아이디어, [@KanaWorks_AI](https://x.com/KanaWorks_AI)를 붙여 X에 올려 주시는 작품도 큰 힘이 됩니다.

## 🧩 KanaWorks 애드온

같은 제작자가 만든 무료 오픈소스 Blender 애드온입니다. 모두 AI 에이전트에게 한 번 부탁하는 것만으로 쓸 수 있습니다.

<table>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/yumedot"><img src="docs/social_preview.png" width="300" alt="YumeDot"></a><br><b>YumeDot</b> (이 페이지)<br><sub>3D와 동영상을 LED 도트와 반짝이는 별이 어우러진 몽환적인 파스텔 크리스탈로</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kagibari"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kagibari/main/docs/social_preview.png" width="300" alt="Kagibari"></a><br><b><a href="https://github.com/kanaworksai-hue/kagibari">Kagibari</a></b><br><sub>어떤 메시든 코바늘 아미구루미나 봉제 인형으로, 리그까지 포함</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/harappa"><img src="https://raw.githubusercontent.com/kanaworksai-hue/harappa/main/docs/social_preview.png" width="300" alt="Harappa"></a><br><b><a href="https://github.com/kanaworksai-hue/harappa">Harappa</a></b><br><sub>애니메이션 배경 같은 초원, 나무, 하늘에 연못, 폭포, 날씨까지 클릭 한 번으로</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/senga-sketch"><img src="https://raw.githubusercontent.com/kanaworksai-hue/senga-sketch/main/docs/social_preview.png" width="300" alt="Senga Sketch"></a><br><b><a href="https://github.com/kanaworksai-hue/senga-sketch">Senga Sketch</a></b><br><sub>3D를 펜 선화로: 해칭, 연필, 에칭, 스크린톤</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/painterly-25d"><img src="https://raw.githubusercontent.com/kanaworksai-hue/painterly-25d/main/docs/social_preview.png" width="300" alt="Painterly 2.5D"></a><br><b><a href="https://github.com/kanaworksai-hue/painterly-25d">Painterly 2.5D</a></b><br><sub>3D를 손그림으로: 유화, 수채화, 크레용, 애니메이션 셀화</sub></td>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/kirapaint"><img src="https://raw.githubusercontent.com/kanaworksai-hue/kirapaint/main/docs/social_preview.png" width="300" alt="KiraPaint"></a><br><b><a href="https://github.com/kanaworksai-hue/kirapaint">KiraPaint</a></b><br><sub>3D를 다이아몬드 가루 같은 광채와 별빛이 반짝이는 페인터리 2.5D로</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="https://github.com/kanaworksai-hue/mochitoon"><img src="https://raw.githubusercontent.com/kanaworksai-hue/mochitoon/main/docs/social_preview.png" width="300" alt="MochiToon"></a><br><b><a href="https://github.com/kanaworksai-hue/mochitoon">MochiToon</a></b><br><sub>3D를 컬러 그림자와 하트·별 하프톤이 들어간 귀여운 만화풍으로</sub></td>
<td align="center" width="50%"></td>
</tr>
</table>

## 🛠️ 개발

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

## 📄 라이선스와 크레디트

- **이 애드온:** Copyright © 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC). [GPL-3.0-or-later](LICENSE)로 공개되며, 재배포 시 출처 표기를 요구하는 추가 조항이 있습니다([NOTICE.md](NOTICE.md)).
- **브랜드:** KanaWorks_AI라는 이름, 로고, 캐릭터 Kana는 Tokyo AI Visuals LLC에 속하며 GPL의 적용 대상이 **아닙니다**. [docs/brand](docs/brand/README.md)를 참고하세요.
- 이 룩은 SNS에서 인기를 끈 Y2K / 유메카와이 계열의 "LED 도트 × 파스텔 크리스탈" 포스트 이펙트 스타일을 바탕으로, Blender 머티리얼과 컴포지터로 처음부터 새로 만든 것입니다.
- 이미지 속 캐릭터와 소품은 이 프로젝트를 위해 이미지 생성 AI로 디자인한 뒤, 이미지-3D 변환 서비스로 3D화했습니다.
- **Blender**는 Blender Foundation의 상표입니다. 이 프로젝트는 독립적인 프로젝트이며 Blender Foundation과 제휴하거나 보증을 받은 것이 아닙니다.

<br>

<div align="center">

<a href="https://x.com/KanaWorks_AI"><img src="docs/brand/kana-wave.png" width="150" alt="손을 흔드는 KanaWorks_AI 마스코트 Kana"></a>

<p><b>Made with ♥ by <a href="https://x.com/KanaWorks_AI">KanaWorks_AI</a></b></p>

<p><sub>YumeDot이 도움이 되었다면 ⭐ 하나가 다음 업데이트로 이어집니다. 더 많은 프로젝트: <a href="https://github.com/kanaworksai-hue">github.com/kanaworksai-hue</a></sub></p>

</div>
