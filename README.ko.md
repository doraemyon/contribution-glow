# Contribution Glow

[![License: MIT](https://img.shields.io/badge/license-MIT-97ca00?style=flat)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776ab?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Build status](https://img.shields.io/github/actions/workflow/status/doraemyon/contribution-glow/contributions.yml?branch=main&style=flat&label=build&logo=githubactions&logoColor=white)](https://github.com/doraemyon/contribution-glow/actions/workflows/contributions.yml)
[![Live demo](https://img.shields.io/badge/demo-live-e8a1c0?style=flat&logo=githubpages&logoColor=white)](https://doraemyon.github.io/contribution-glow/)
[![Use this template](https://img.shields.io/badge/template-use%20this-79c0ff?style=flat&logo=github&logoColor=white)](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon)

GitHub 기여 내역에 은은한 글로우 애니메이션을 더한 캘린더입니다. 내 저장소에서 이미지를 생성해 프로필 README에 넣고, GitHub Pages에서 날짜별 상세 내역을 확인할 수 있습니다.

[미리보기](https://doraemyon.github.io/contribution-glow/) · [템플릿으로 시작](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon) · [English](README.md)

[![Contribution Glow 미리보기](assets/contributions.gif)](https://doraemyon.github.io/contribution-glow/#gh-dark-mode-only)
[![Contribution Glow 미리보기](assets/contributions-light.gif)](https://doraemyon.github.io/contribution-glow/#gh-light-mode-only)

위 이미지는 제작자의 기여 내역입니다. 내 저장소에서 처음 실행하면 내 계정의 데이터로 바뀝니다.

## 주요 기능

- 프로필 README에 넣을 애니메이션 SVG·GIF와 정적 SVG 생성
- 날짜별 기여 수, 마우스 효과, 키보드 탐색, 일시 정지를 지원하는 독립 페이지
- GitHub 테마를 따르는 README 이미지와 기기 테마를 따르는 독립 페이지
- GitHub의 기여 단계에 따라 초록 → 파랑 → 노랑 → 분홍으로 표시
- 매일 자동 갱신. 별도 PAT나 외부 서비스 가입 없이 사용

공개 프로필에서 볼 수 있는 기여 캘린더를 읽습니다. 비공개 저장소의 내용에는 접근하지 않습니다. README 이미지는 애니메이션을 보여주고, 날짜별 상호작용은 독립 페이지에서 제공합니다. GitHub 기본 잔디 자체를 교체하는 기능은 아닙니다.

## 시작하기

### 1. 템플릿 또는 포크로 가져오기

개인 프로필에 사용하려면 **Use this template**으로 시작하는 것을 권장합니다. GitHub가 코드와 폴더를 내 계정의 독립 저장소로 한 번에 복제합니다.

| 방식 | 이런 경우에 선택하세요 | 원본 업데이트 반영 |
| --- | --- | --- |
| **[Use this template](https://github.com/new?template_name=contribution-glow&template_owner=doraemyon)** (권장) | 내 프로필용으로 설정하고 독립적으로 사용 | 필요한 변경을 직접 가져오기 |
| **[Fork](https://github.com/doraemyon/contribution-glow/fork)** | 원본과 연결을 유지하며 업데이트를 가져오거나 개선 사항을 기여 | GitHub의 **Sync fork** 사용 |

**템플릿으로 시작하기**

1. 저장소 상단의 **Use this template → Create a new repository** 또는 위 링크를 누릅니다.
2. **Owner**에서 내 계정을 선택하고 저장소 이름을 정합니다. `contribution-glow` 등 원하는 이름을 사용할 수 있습니다.
3. **Public**으로 설정한 뒤 **Create repository from template** 버튼을 누릅니다.

<details>
<summary>포크로 시작하기</summary>

1. 저장소 우측 상단의 **Fork** 또는 위 링크를 누릅니다.
2. **Owner**에서 내 계정을 선택하고 **Create fork**를 누릅니다.
3. 내 포크의 **Actions** 탭에 활성화 안내가 표시되면 **I understand my workflows, go ahead and enable them**을 누릅니다.
4. 아래 2~4단계를 이어서 진행합니다.

포크의 예약 실행은 기본적으로 비활성화되어 있으므로 첫 실행 전에 Actions 활성화를 확인하세요.

</details>

어느 방식을 선택하든 기본 브랜치 `main`을 유지하세요. 표시할 계정은 저장소 소유자로 자동 설정됩니다. 다른 계정을 표시하려면 [`glow.json`](glow.json)의 `username`을 수정하세요.

템플릿은 파일과 폴더를 복제하고 새 커밋 이력으로 시작하며, 포크는 원본의 커밋 이력과 연결을 유지합니다. 템플릿으로 만든 저장소에 원본 코드의 업데이트가 자동으로 적용되지는 않습니다. [GitHub 공식 문서](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)

### 2. Pages 켜기

새 저장소에서 **Settings → Pages → Source → GitHub Actions**를 선택합니다.

README 이미지만 필요하면 생략해도 됩니다. Pages를 켜지 않으면 이미지 생성만 수행하고 페이지 배포는 건너뜁니다.

### 3. 첫 실행

**Actions → Build contribution calendar → Run workflow**를 누르고 완료될 때까지 기다립니다. 이후 매일 `00:17 UTC`에 갱신합니다. 한국 시각으로 오전 9시 17분이며, GitHub 상황에 따라 지연될 수 있습니다.

조직 정책이나 브랜치 보호로 파일 쓰기가 차단된 경우에는 [문제 해결 문서](docs/troubleshooting.md)를 확인하세요.

### 4. 내 프로필에 넣기

첫 실행에 성공하면 내 저장소에서 [`EMBED.md`](EMBED.md) 파일을 엽니다. 내 계정과 저장소에 맞춘 SVG·GIF 링크가 만들어져 있습니다.

원하는 코드 하나를 복사해 프로필 README에 붙여 넣습니다. 기존 자기소개는 유지해도 됩니다. 프로필 README는 GitHub 사용자명과 같은 이름의 공개 저장소에서 표시됩니다.

## 설정 바꾸기

GitHub에서 [`glow.json`](glow.json)을 수정하고 커밋하면 자동으로 다시 생성됩니다.

```json
{
  "username": "",
  "colors": ["#7ee787", "#79c0ff", "#e3c26e", "#e8a1c0"],
  "min_width": 1180
}
```

| 항목 | 기본값 | 설명 |
| --- | --- | --- |
| `username` | 저장소 소유자 | 표시할 계정. 빈 문자열이면 자동 설정 |
| `colors` | 초록 → 파랑 → 노랑 → 분홍 | 기여가 적은 단계부터 많은 단계까지 네 가지 색상 |
| `min_width` | `1180` | 독립 페이지에서 가로 스크롤을 시작하는 캘린더 최소 너비(px) |

자세한 설정과 파일 구조는 [configuration](docs/configuration.md)에 정리했습니다.

## 자동 갱신

GitHub Actions가 기여 캘린더를 읽고 날짜와 수치를 검증한 뒤 이미지와 정적 페이지를 만듭니다. 이미지와 데이터는 `github-actions[bot]`이 커밋하고, 페이지는 Pages 배포 파일로 전달합니다.

일시적인 통신 오류가 나면 **같은 계정의 검증된 이전 데이터**를 유지합니다. 갱신 시각을 새것처럼 바꾸지 않습니다. 처음 데이터를 가져오지 못한 경우 제작자의 데이터를 내 기여 내역으로 게시하지 않습니다.

별도 서버, 분석 도구, 외부 폰트 요청 없이 동작합니다. 공개 저장소에서 표준 Linux 러너와 GitHub Pages를 사용하면 유료 서비스 없이 운영할 수 있습니다. [GitHub Actions 요금 안내](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

## 개발 및 라이선스

Python 3.11 이상을 사용합니다. 실행 방법은 [영문 README](README.md#development), 변경 제안은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.

소스 코드는 [MIT](LICENSE), 포함된 Inter 폰트는 [SIL Open Font License](fonts/OFL.txt)로 배포합니다. GitHub와 제휴하지 않은 독립 프로젝트입니다.
