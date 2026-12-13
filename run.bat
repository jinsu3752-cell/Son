@echo off
chcp 65001 >nul
REM ===========================================================================
REM  Flashwatch 한국어판 - 실행 스크립트
REM
REM  처음 한 번만 Python 확인과 설치를 하고, 그다음부터는 바로 실행합니다.
REM  이 창은 준비가 끝나면 저절로 닫히고, Flashwatch는 알림 영역(오른쪽 아래)에
REM  남습니다. 안 보이면 트레이 아이콘을 두 번 누르세요.
REM ===========================================================================
setlocal EnableDelayedExpansion
set "HERE=%~dp0"
cd /d "%HERE%"

echo.
echo   Flashwatch 한국어판을 준비합니다...
echo.

REM --- 1. Python 3.11 이상 찾기 ---------------------------------------------
REM  py 런처가 있으면 가장 확실합니다. 없으면 PATH의 python을 씁니다.
set "PY="
for %%V in (3.13 3.12 3.11) do (
    if not defined PY (
        py -%%V -c "import sys" >nul 2>&1
        if not errorlevel 1 (
            set "PY=py -%%V"
            set "PYVER=%%V"
        )
    )
)
if not defined PY (
    python -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3, 11) else 1)" >nul 2>&1
    if not errorlevel 1 (
        set "PY=python"
        for /f "tokens=2 delims= " %%v in ('python -V 2^>^&1') do set "PYVER=%%v"
    )
)

if not defined PY goto :no_python

echo   Python !PYVER! 을(를) 찾았습니다.
echo.

REM --- 2. 가상환경 .venv 준비 ------------------------------------------------
if not exist "%HERE%.venv\Scripts\python.exe" (
    echo   처음 실행이라 필요한 파일을 준비합니다. 1~3분 정도 걸립니다.
    echo.
    !PY! -m venv "%HERE%.venv"
    if errorlevel 1 goto :venv_failed
)

set "VPY=%HERE%.venv\Scripts\python.exe"

REM --- 3. 필요한 패키지 설치 (처음 한 번만) ----------------------------------
if not exist "%HERE%.venv\.requirements-installed" (
    echo   필요한 패키지를 내려받습니다. 잠시만 기다려 주세요...
    echo   ^(PySide6, OpenCV, OCR 엔진 등 약 300MB^)
    echo.
    "%VPY%" -m pip install --upgrade pip --quiet
    "%VPY%" -m pip install -r "%HERE%requirements.txt"
    if errorlevel 1 goto :deps_failed
    echo ok> "%HERE%.venv\.requirements-installed"
    echo.
    echo   준비가 끝났습니다.
    echo.
)

REM --- 4. 실행 ---------------------------------------------------------------
REM  pythonw.exe로 띄워 게임 뒤에 검은 콘솔 창이 남지 않게 합니다.
set "VPYW=%HERE%.venv\Scripts\pythonw.exe"
if not exist "%VPYW%" (
    "%VPY%" "%HERE%src\main.py"
    goto :eof
)
start "" "%VPYW%" "%HERE%src\main.py"
echo   Flashwatch를 실행했습니다. 오른쪽 아래 알림 영역의 아이콘을 확인하세요.
timeout /t 2 >nul
goto :eof


REM ===========================================================================
REM  실패했을 때의 안내
REM ===========================================================================
:no_python
echo   [Python을 찾지 못했습니다]
echo.
echo   Flashwatch는 Python 3.11 이상이 필요합니다. 아래 방법 중 하나로
echo   설치한 뒤 이 파일(run.bat)을 다시 실행해 주세요.
echo.
echo   1) 마이크로소프트 스토어 또는 공식 사이트에서 설치
echo        https://www.python.org/downloads/windows/
echo      설치 화면에서 [Add python.exe to PATH] 를 꼭 체크하세요.
echo.
echo   2) 윈도우 터미널(또는 PowerShell)에서 한 줄로 설치
echo        winget install -e --id Python.Python.3.12
echo.
echo   설치 후에는 이 창을 닫았다가 다시 열어야 할 수 있습니다.
echo.
pause
exit /b 1

:venv_failed
echo.
echo   [가상환경을 만들지 못했습니다]
echo.
echo   폴더 경로에 한글이나 특수문자가 있거나, 백신이 막았을 수 있습니다.
echo   예: C:\FlashwatchKR 처럼 단순한 경로에 압축을 풀고 다시 실행해 보세요.
echo.
pause
exit /b 1

:deps_failed
echo.
echo   [패키지 설치에 실패했습니다]
echo.
echo   인터넷 연결을 확인한 뒤 다시 실행해 주세요.
echo   회사나 학교 네트워크에서 막힌 경우 집에서 해 보시면 대부분 해결됩니다.
echo   계속 실패하면 이 창의 마지막 오류 문구를 그대로 알려 주세요.
echo.
pause
exit /b 1
