@echo off
chcp 65001 >nul
REM ===========================================================================
REM  Flashwatch 한국어판 - 단일 exe 만들기
REM
REM  결과: dist\Flashwatch-kr.exe  (파일 하나, 약 250MB)
REM  만들어진 exe는 이 폴더가 아니라 아무 폴더에나 두고 쓰면 됩니다.
REM  설정과 아이콘 캐시는 exe 옆의 assets 폴더에 저장됩니다.
REM ===========================================================================
setlocal
set "HERE=%~dp0"
cd /d "%HERE%"
set "VPY=%HERE%.venv\Scripts\python.exe"

echo.
echo   Flashwatch 한국어판 exe를 만듭니다.
echo.

REM --- 1. .venv 확인 ---------------------------------------------------------
if not exist "%VPY%" (
    echo   먼저 run.bat을 한 번 실행해 주세요.
    echo   run.bat이 Python과 필요한 패키지를 준비합니다.
    echo   ^(준비 없이 만들면 PyInstaller가 동작하지 않습니다.^)
    echo.
    pause
    exit /b 1
)

REM --- 2. PyInstaller 확인/설치 ---------------------------------------------
"%VPY%" -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo   exe를 만드는 도구^(PyInstaller^)를 설치합니다. 처음 한 번만 받습니다.
    echo.
    "%VPY%" -m pip install pyinstaller
    if errorlevel 1 (
        echo.
        echo   [PyInstaller 설치에 실패했습니다]
        echo   인터넷 연결을 확인한 뒤 다시 실행해 주세요.
        echo.
        pause
        exit /b 1
    )
)

REM --- 3. 빌드 ---------------------------------------------------------------
REM  FLASHWATCH_BUILD_NAME은 build.py가 읽습니다. 이름을 바꾸면 결과 파일 이름도
REM  바뀝니다. 한글 이름은 PyInstaller가 싫어하므로 영문으로 둡니다.
set "FLASHWATCH_BUILD_NAME=Flashwatch-kr"

echo   빌드를 시작합니다. 1~3분 걸리며, 중간에 많은 로그가 지나갑니다.
echo.
"%VPY%" "%HERE%build.py"
if errorlevel 1 goto :build_failed

if not exist "%HERE%dist\Flashwatch-kr.exe" (
    echo.
    echo   빌드가 끝났다고 나왔지만 dist\Flashwatch-kr.exe 가 없습니다.
    echo   위에 남은 오류 문구를 그대로 알려 주세요.
    echo.
    pause
    exit /b 1
)

echo.
echo   완성: %HERE%dist\Flashwatch-kr.exe
echo.
echo   이 파일 하나만 바탕화면이나 원하는 폴더로 옮겨서 쓰면 됩니다.
echo   ^(설정과 아이콘은 exe가 있는 폴더의 assets 안에 저장됩니다.^)
echo.
echo   처음 실행할 때 윈도우가 "Windows의 PC 보호" 창을 띄우면
echo   [추가 정보] - [실행] 을 누르면 됩니다. 서명이 없는 프로그램이라 그렇습니다.
echo.
pause
exit /b 0

:build_failed
echo.
echo   [빌드에 실패했습니다]
echo.
echo   자주 있는 원인:
echo     - Flashwatch-kr.exe 가 이미 실행 중  ^(알림 영역에서 종료 후 다시 시도^)
echo     - 백신이 dist 폴더를 검사 중
echo     - 디스크 공간 부족 ^(2GB 이상 필요^)
echo.
pause
exit /b 1
