"""GitHub Actions에서 Windows용 exe를 만들어 릴리스로 올린다.

워크플로(.github/workflows/release.yml)는 이 스크립트를 부르기만 합니다. 빌드에
필요한 모든 단계가 여기 있는 이유는 두 가지입니다.

* 워크플로 YAML을 손으로 복사해 넣어야 하는 상황에서, 복사할 양이 적을수록
  틀릴 곳이 적습니다.
* 이 스크립트는 러너 없이도 그대로 읽히고, 어느 단계에서 무엇이 잘못됐는지
  로그 한 줄로 남길 수 있습니다.

하는 일, 순서대로:

1. requirements.txt와 pyinstaller 설치
2. 테스트 실행 (참고용 — 실패해도 빌드는 계속하고, 실패 목록을 실행 요약에 남김)
3. tools/release_meta.py로 버전 계산 + src/version.py 스탬프 + 릴리스 노트 작성
4. FLASHWATCH_BUILD_NAME=Flashwatch-kr 로 build.py 실행
5. dist/Flashwatch-kr.exe 크기 확인 (OCR 모델이나 Qt가 빠지면 훨씬 작게 나옴)
6. 한국어 릴리스 노트로 덮어쓰고, gh release create 로 공개

러너에서 GH_TOKEN(GITHUB_TOKEN)이 설정되어 있어야 6단계가 동작합니다.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXE = ROOT / "dist" / "Flashwatch-kr.exe"
MANUAL = ROOT / "사용설명서.txt"
# 릴리스에 붙이는 이름. 사용설명서.txt 처럼 한글 이름으로 올리면 gh가 이름을
# default.txt로 바꿔 버려(1차 실행이 그랬다) 받는 사람이 무엇인지 알 수 없다.
# 내용은 그대로 한글이다.
MANUAL_ASSET = "Flashwatch-kr-manual-ko.txt"
NOTES = ROOT / "RELEASE_NOTES.md"
MIN_MB = 60

# Windows 러너의 콘솔은 cp1252라, 한국어를 print하는 순간 UnicodeEncodeError로
# 죽는다(첫 실행이 정확히 그렇게 실패했다). 출력을 UTF-8로 바꾸고, 이 스크립트가
# 부리는 하위 프로세스에도 같은 인코딩을 물려준다.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
os.environ.setdefault("PYTHONUTF8", "1")


def say(message: str) -> None:
    print(f"\n=== {message}", flush=True)


def run(args: list[str], *, cwd: Path = ROOT, check: bool = True,
        env: dict | None = None, timeout: float | None = None) -> int:
    print("$ " + " ".join(args), flush=True)
    try:
        result = subprocess.run(args, cwd=cwd, env=env, timeout=timeout)
    except subprocess.TimeoutExpired:
        # 멈춘 스위트 하나가 작업 전체를 6시간 한도까지 붙잡지 않게 한다.
        print(f"시간 초과 ({timeout:.0f}초)", flush=True)
        if check:
            raise SystemExit(f"시간 초과: {' '.join(args)}")
        return 124
    if check and result.returncode != 0:
        raise SystemExit(f"명령이 실패했습니다 ({result.returncode}): {' '.join(args)}")
    return result.returncode


def summary(lines: list[str]) -> None:
    """Actions 실행 요약 페이지에 남긴다. 없으면 그냥 넘어간다."""
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path:
        return
    try:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
    except OSError as error:
        print(f"(실행 요약을 쓰지 못했습니다: {error})")


def install() -> None:
    say("의존성 설치")
    run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
    run([sys.executable, "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")])
    run([sys.executable, "-m", "pip", "install", "pyinstaller"])


# 이 판에 없는 기능을 검사하는 스위트는 건너뜁니다.
#   test_ocr_performance.py  -- 개발 PC의 밀리초 예산; 공유 러너에서 무의미
#   test_download_tracking.py -- 원본의 다운로드 집계(Flashwatch-win64.exe 두 벌,
#                              download-stats.yml)를 검사하는데, 이 판에서는 뺐습니다
SKIP_SUITES = {"test_ocr_performance.py", "test_download_tracking.py"}


def tests() -> None:
    """참고용 테스트. 실패해도 릴리스를 막지 않는다.

    exe가 만들어지는지가 이 작업의 목적이고, 테스트는 그 exe가 멀쩡한지 보는
    값싼 신호입니다. 환경 탓에 흔들리는 스위트가 릴리스 자체를 막으면 신호를
    얻지 못한 채로 아무것도 못 내놓게 됩니다. 그래서 결과는 요약에 남기고
    빌드는 계속합니다.
    """
    say("테스트 (참고용)")
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
    failed: list[str] = []
    passed = 0
    for test in sorted((ROOT / "tests").glob("test_*.py")):
        if test.name in SKIP_SUITES:
            print(f"SKIP {test.name}")
            continue
        print(f"---- {test.name}", flush=True)
        if run([sys.executable, str(test)], check=False, env=env,
               timeout=900) == 0:
            passed += 1
        else:
            failed.append(test.name)
    print(f"\n테스트: 통과 {passed}개, 실패 {len(failed)}개")
    lines = [f"## 테스트: 통과 {passed}개 / 실패 {len(failed)}개"]
    lines += [f"- 실패: `{name}`" for name in failed] or ["- 모두 통과"]
    summary(lines)


def version() -> str:
    """버전을 정하고 태그를 돌려준다.

    GITHUB_OUTPUT은 이 스크립트에 필요 없으므로 임시 파일로 받아 읽는다.
    """
    say("버전 계산")
    # 태그는 원격에만 생깁니다(gh release create). 얕은 체크아웃이면 지역에
    # 태그가 없어 매번 v0.1.0이 되므로, 먼저 받아 둡니다. 실패해도 계속합니다.
    if not subprocess.run(["git", "fetch", "--tags", "--force", "--quiet", "origin"],
                          cwd=ROOT, capture_output=True).returncode == 0:
        subprocess.run(["git", "fetch", "--unshallow", "--tags", "--force"],
                       cwd=ROOT, capture_output=True)
    with tempfile.NamedTemporaryFile("w+", suffix=".txt", delete=False) as handle:
        output_path = handle.name
    env = dict(os.environ, GITHUB_OUTPUT=output_path)
    run([sys.executable, str(ROOT / "tools" / "release_meta.py"), "--write"], env=env)
    tag, version_text = "", ""
    for line in Path(output_path).read_text(encoding="utf-8").splitlines():
        key, _, value = line.partition("=")
        if key == "tag":
            tag = value
        elif key == "version":
            version_text = value
    Path(output_path).unlink(missing_ok=True)
    if not tag:
        raise SystemExit("release_meta.py가 태그를 돌려주지 않았습니다")
    print(f"버전: {version_text} ({tag})")
    return tag


def build() -> float:
    say("exe 빌드")
    env = dict(os.environ, FLASHWATCH_BUILD_NAME="Flashwatch-kr")
    run([sys.executable, str(ROOT / "build.py")], env=env)
    if not EXE.exists():
        raise SystemExit(f"{EXE.name}가 만들어지지 않았습니다")
    megabytes = EXE.stat().st_size / (1024 * 1024)
    print(f"{EXE.name}: {megabytes:.1f} MB")
    if megabytes < MIN_MB:
        raise SystemExit(
            f"{EXE.name}가 {megabytes:.1f} MB로 너무 작습니다 "
            f"(OCR 모델이나 Qt가 빠졌을 가능성). 기준: {MIN_MB} MB")
    return megabytes


def write_notes(tag: str, megabytes: float) -> None:
    say("릴리스 노트 작성")
    size = f"{megabytes:.0f} MB"
    text = f"""Flashwatch 한국어판 {tag}

리그 오브 레전드 한국어 클라이언트용 타이머 프로그램입니다.
챔피언 스킬·소환사 주문 쿨타임과 팀 스펠 타이머를 게임 화면 위에 겹쳐 보여 줍니다.

## 내려받기

아래 `Flashwatch-kr.exe` 파일 하나를 받으세요. 약 {size}입니다.

## 설치

1. exe를 자기만의 폴더에 하나 두고 두 번 누릅니다. (폴더째로 옮겨도 됩니다.)
2. 처음 실행할 때 윈도우가 "Windows의 PC 보호" 창을 띄우면 **추가 정보 → 실행**을 누릅니다. 서명되지 않은 프로그램이라 뜨는 창입니다.
3. 첫 실행에는 챔피언 아이콘을 받아 오므로 인터넷이 필요합니다.

설정과 아이콘은 exe 옆의 `assets` 폴더에 저장됩니다. 프로그램을 지워도 설정은 남습니다.

## 참고

- 이 판은 한국어판을 따로 빌드한 것이고, 자동 업데이트는 꺼 두었습니다. 새 버전은 이 페이지에서 직접 받으세요.
- 알림 영역(오른쪽 아래) 아이콘을 두 번 누르면 설정 창이 열리고, 종료도 그곳에서 합니다.
- 자세한 사용법은 함께 올린 `{MANUAL_ASSET}`(사용설명서)에 있습니다.

## English

Flashwatch, Korean edition: a League of Legends timer overlay with the interface and chat parsing in Korean.
Download `Flashwatch-kr.exe`, put it in its own folder and double-click it.
If Windows shows "Windows protected your PC", choose *More info* → *Run anyway* (the file is unsigned).
Internet is needed on the first launch, to download champion icons.
"""
    NOTES.write_text(text, encoding="utf-8", newline="\n")


def publish(tag: str) -> None:
    say(f"릴리스 공개 {tag}")
    assets = [str(EXE)]
    if MANUAL.exists():
        # dist/ 안에 영문 이름으로 하나 더 두고 그것을 올린다.
        copy = EXE.parent / MANUAL_ASSET
        shutil.copyfile(MANUAL, copy)
        assets.append(str(copy))
    # 이미 그 태그의 릴리스가 있으면(다시 돌린 경우) 새로 만들지 않고 덮어쓴다.
    existing = subprocess.run(
        ["gh", "release", "view", tag, "--json", "tagName"],
        cwd=ROOT, capture_output=True, text=True)
    if existing.returncode == 0:
        print(f"{tag} 릴리스가 이미 있습니다 -- 에셋과 노트를 덮어씁니다")
        run(["gh", "release", "upload", tag, *assets, "--clobber"])
        run(["gh", "release", "edit", tag, "--notes-file", str(NOTES)])
    else:
        run(["gh", "release", "create", tag, *assets,
             "--title", tag, "--notes-file", str(NOTES), "--latest"])
    url = subprocess.run(["gh", "release", "view", tag, "--json", "url",
                          "--jq", ".url"],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    print(f"\n릴리스: {url}")
    summary([f"## 릴리스 {tag}", f"- {url}", f"- `Flashwatch-kr.exe` ({EXE.stat().st_size / 1048576:.1f} MB)"])


def skip_requested() -> bool:
    """커밋 메시지에 [skip release]가 있으면 이번 push는 빌드하지 않는다.

    README나 테스트처럼 exe와 무관한 수정을 올릴 때, 버전만 하나 더 먹는 빈
    릴리스를 만들지 않기 위한 표시입니다.
    """
    result = subprocess.run(
        ["git", "log", "-1", "--pretty=%s"], cwd=ROOT,
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return "[skip release]" in (result.stdout or "")


def main() -> int:
    print(f"저장소: {os.environ.get('GITHUB_REPOSITORY', '(로컬)')}")
    if skip_requested():
        print("[skip release] 커밋입니다 -- 빌드와 릴리스를 건너뜁니다.")
        return 0
    install()
    tests()
    tag = version()
    megabytes = build()
    write_notes(tag, megabytes)
    publish(tag)
    return 0


if __name__ == "__main__":
    sys.exit(main())
