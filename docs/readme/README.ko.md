<div align="center">

# Foxi · فوكسي

**ChatGPT Work를 위한 애니메이션 AI 동반자**

<img src="../../mudaqqiq-idle-preview.gif" alt="대기" width="240">

[V2 스프라이트 다운로드](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png)

[English](../../README.md) · [العربية](./README.ar.md) · [简体中文](./README.zh-CN.md) · [Español](./README.es.md) · [Français](./README.fr.md) · [Deutsch](./README.de.md) · [Português](./README.pt.md) · [Русский](./README.ru.md) · [日本語](./README.ja.md) · **한국어** · [हिन्दी](./README.hi.md) · [Türkçe](./README.tr.md) · [Bahasa Indonesia](./README.id.md)

</div>

## 소개

Foxi는 ChatGPT Work를 위한 호기심 많은 작은 애니메이션 여우입니다. 시각적 동반자이며 별도의 AI 모델, 플러그인 또는 작업 실행 엔진이 아닙니다.

| 사양 | 값 |
| --- | --- |
| 스프라이트 버전 | V2 |
| 형식 | 투명 PNG |
| 크기 | 1536 × 2288 픽셀 |
| 파일 크기 | 3,117,916 바이트 (약 2.97 MiB) |
| 애니메이션 상태 | 9 |
| 시선 방향 | 16 |

## 설치

### 웹 ChatGPT Work

1. [foxi-v2.png](https://raw.githubusercontent.com/abinadwan/Foxi-pet/main/foxi-v2.png) — 원본 PNG를 크기 변경이나 형식 변환 없이 다운로드합니다.
2. [ChatGPT](https://chatgpt.com/) — ChatGPT를 열고 로그인합니다.
3. 아래 설정으로 이동합니다. **Settings → Personalization → Pet → Select pet → Upload pet**.
4. 업로드 창에서 이름 Foxi, 아래의 선택적 설명을 입력하고 스프라이트 파일을 선택합니다.

   - **Pet name:** Foxi
   - **Pet description (optional):** Foxi는 ABINADWAN이 ChatGPT Work용으로 제작한 장난기 많은 애니메이션 여우이며, 9개의 애니메이션 상태와 16개의 시선 방향을 갖추고 있습니다.
   - **Sprite sheet:** `foxi-v2.png`

5. Upload를 누르고 펫 선택기에서 Foxi를 선택합니다.
6. 지원되는 Work 채팅을 열어 펫을 확인합니다.

> 호환성: 프로젝트에서 관찰한 업로드 창은 1536 × 1872(V1) 또는 1536 × 2288(V2)의 투명 PNG 또는 WebP를 최대 20 MiB까지 지원합니다. 일부 공식 웹 문서는 V1만 명시합니다. 사용 중인 창이 V2를 명시적으로 지원하는지 확인하세요. 그렇지 않으면 파일이 거부될 수 있습니다. 임의로 크기를 변경하지 마세요. 사용 가능 여부는 계정, 워크스페이스, 인터페이스에 따라 다릅니다. 실제 설치 성공 여부는 여기서 독립적으로 검증하지 않았습니다.

펫을 업로드하는 데 ZIP 압축 해제, 코딩, 플러그인 설치가 필요하지 않습니다.

### ChatGPT 데스크톱 앱

데스크톱에서는 로컬 설치를 권장합니다. 유지 관리자가 Windows에서 로컬 로딩 성공을 확인했으며 새 설치 스크립트는 같은 방식을 사용합니다. macOS 앱 로딩은 아직 테스트하지 않았습니다. 운영 체제에 맞는 스크립트를 다운로드하고 검토한 뒤 다운로드 폴더에서 PowerShell 또는 Terminal을 열어 해당 명령을 실행합니다. 앱을 다시 시작하고 Settings → Pets를 사용할 수 있으면 Foxi를 선택한 뒤 /pet을 사용합니다. 기존 펫은 덮어쓰지 않습니다. 웹과 데스크톱 설치는 동기화되지 않을 수 있습니다.

Foxi의 이전 이름은 Mudaqqiq입니다. 기본 스프라이트 이름은 `foxi-v2.png`로 변경했으며 호환성을 위해 로컬 펫 ID를 유지합니다. 기존 설치는 덮어쓰지 않으며 이전 표시 이름이 남을 수 있습니다.

- [Windows 설치 스크립트](../../scripts/install-windows.ps1) — `.\install-windows.ps1`
- [macOS 설치 스크립트](../../scripts/install-macos.sh) — `bash ./install-macos.sh`

[상세 설치 및 문제 해결](../../docs/installation.md) · [OpenAI Pets](https://learn.chatgpt.com/docs/pets)

## 미리보기

| 움직임 | 대기 |
| --- | --- |
| <img src="../../mudaqqiq-motion.gif" alt="움직임" width="320"> | <img src="../../mudaqqiq-idle-preview.gif" alt="대기" width="160"> |

- [애니메이션 프레임 모음](../../mudaqqiq-contact-sheet.png)
- [16개 시선 방향](../../mudaqqiq-directions.png)
- [정지 프레임](../../mudaqqiq-stills.png)
- [전체 V2 스프라이트 시트](../../foxi-v2.png)

## 프로젝트 파일

원본 압축 파일 7개는 탐색 가능한 폴더로 해제되어 있으며 원본 ZIP도 다운로드할 수 있습니다. 최종 에셋, 원본 그림, 생성 지시문, 추출 프레임, 미리보기와 검증 보고서가 포함됩니다.

| 파트 | 압축 해제 파일 | 원본 압축 파일 |
| --- | --- | --- |
| 1 | [둘러보기](../../extracted/mudaqqiq-project-01/) | [ZIP](../../mudaqqiq-project-01.zip) |
| 2 | [둘러보기](../../extracted/mudaqqiq-project-02/) | [ZIP](../../mudaqqiq-project-02.zip) |
| 3 | [둘러보기](../../extracted/mudaqqiq-project-03/) | [ZIP](../../mudaqqiq-project-03.zip) |
| 4 | [둘러보기](../../extracted/mudaqqiq-project-04/) | [ZIP](../../mudaqqiq-project-04.zip) |
| 5 | [둘러보기](../../extracted/mudaqqiq-project-05/) | [ZIP](../../mudaqqiq-project-05.zip) |
| 6 | [둘러보기](../../extracted/mudaqqiq-project-06/) | [ZIP](../../mudaqqiq-project-06.zip) |
| 7 | [둘러보기](../../extracted/mudaqqiq-project-07/) | [ZIP](../../mudaqqiq-project-07.zip) |

## 품질 및 검증

[로컬 품질 보고서](../../mudaqqiq-quality.json)

보고서는 검증 성공, 오류 없음, 시선 전환 및 투명도 관련 경고를 기록합니다. 검증된 스프라이트의 SHA-256은 아래와 같습니다. 모든 ChatGPT 클라이언트에서의 수용을 보장하지는 않습니다.

```text
88d37e41fc4d77cc957d77679b05da3fc44a14b9fc2f02c3c338b454b3ff7aee
```

## 개발 및 검증

Python 3으로 저장소 루트에서 아래 읽기 전용 검사를 실행합니다. 공개 PNG, 체크섬, 알파 픽셀, 레이아웃 메타데이터, 7개 압축 파일과 해제된 복사본의 일치를 확인합니다. 과거 시각적 품질 검사를 재현하거나 실제 설치를 테스트하지 않습니다.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_project.py
```

[아키텍처](../../ARCHITECTURE.md) · [변경 기록](../../CHANGELOG.md) · [기여](../../CONTRIBUTING.md) · [접근성](../../ACCESSIBILITY.md) · [보안](../../SECURITY.md) · [릴리스 체크리스트](../../docs/release-checklist.md)

## 라이선스

원본 소프트웨어는 MIT, 제작자가 허가할 권한을 가진 원본 아트워크는 CC BY 4.0입니다. 적용 범위, 출처 표시, 제3자 자료 제외 사항은 라이선스 안내를 참고하세요. [라이선스 및 출처 표시](../../LICENSING.md).

## 문제 해결

| 문제 | 확인할 사항 |
| --- | --- |
| 업로드 거부 | V2 지원, 원본 크기, PNG 형식, 20 MiB 제한을 확인합니다. |
| 펫 옵션 없음 | 계정 및 워크스페이스에서 Pets와 Work 사용 가능 여부를 확인합니다. |
| 애니메이션이 보이지 않음 | 지원되는 Work 채팅을 열고 데스크톱에서 펫을 깨운 뒤 동작 줄이기 설정을 확인합니다. |
| 잘못된 파일 | GIF나 ZIP 대신 원본 스프라이트 시트를 다운로드합니다. |

## 제작진

제작 [ABINADWAN](https://github.com/abinadwan).

독립적인 맞춤형 펫 프로젝트이며 OpenAI 공식 제품이 아닙니다.

[공식 펫 가이드](https://learn.chatgpt.com/docs/pets) · [문제 보고](https://github.com/abinadwan/Foxi-pet/issues)
