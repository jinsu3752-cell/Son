# GitHub Actions로 exe 빌드하기

`release.yml`이 이 폴더에 있는 이유가 있습니다.

GitHub Actions는 **`.github/workflows/release.yml`만** 읽습니다. 그런데 저장소에
파일을 올리는 데 쓰는 토큰(Pickle GitHub App)에는 `workflows` 권한이 없어서, 이
경로에 파일을 만들거나 고치는 push를 GitHub가 거부합니다.

```
! [remote rejected] main -> main (refusing to allow a GitHub App to create or
  update workflow `.github/workflows/release.yml` without `workflows` permission)
```

그래서 빌드에 필요한 일은 전부 `tools/ci_release.py`로 옮겼고, 워크플로 파일은
**한 번만 손으로** 아래 경로에 만들어 넣으면 됩니다. 그 뒤로는 소스를 push할 때마다
자동으로 exe가 만들어지고 릴리스에 올라갑니다.

## 한 번만: 워크플로 파일 만들기

1. <https://github.com/jinsu3752-cell/flashwatch-kr/new/main> 을 엽니다.
2. 파일 이름 칸에 `.github/workflows/release.yml` 을 입력합니다.
3. 아래 내용을 그대로 붙여 넣고 **Commit changes**.

```yaml
name: Release
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: write
jobs:
  build:
    runs-on: windows-latest
    env:
      GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: python tools/ci_release.py
```

`ci/release.yml`이 위 내용과 같은 파일입니다(주석이 조금 더 붙어 있습니다).
GitHub 웹 편집기에서는 이 파일을 열어 전체 복사해도 됩니다.

## 그다음부터

- `main`에 push하면 자동으로 돕니다. 손으로 돌리려면 Actions 탭 → Release →
  Run workflow.
- `tools/ci_release.py`가 하는 일: 의존성 설치 → 테스트(참고용, 실패해도 계속)
  → 버전 계산(`tools/release_meta.py`, 태그가 없으면 v0.1.0) → `build.py`로
  `dist/Flashwatch-kr.exe` 빌드 → 크기 확인(60MB 미만이면 실패) → 한국어 릴리스
  노트 작성 → `gh release create`로 exe와 `사용설명서.txt` 공개.
- 릴리스 노트와 버전은 실행할 때마다 다시 만들어지므로 커밋할 필요가 없습니다.
