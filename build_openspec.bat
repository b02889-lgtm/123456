@echo off
chcp 65001 > nul
echo ========================================
echo 正在构建 OpenSpec.exe
echo ========================================
echo.

REM 检查是否安装了 PyInstaller
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 正在安装 PyInstaller...
    python -m pip install pyinstaller
    echo.
)

REM 构建 exe 文件
echo 正在打包程序...
pyinstaller --onefile --name openspec --clean openspec.py

if errorlevel 1 (
    echo.
    echo 构建失败！
    pause
    exit /b 1
)

REM 复制到桌面
echo.
echo 正在复制到桌面...
copy /Y "dist\openspec.exe" "C:\Users\test\Desktop\openspec.exe"

if errorlevel 1 (
    echo 复制失败！
    pause
    exit /b 1
)

echo.
echo ========================================
echo 构建完成！
echo openspec.exe 已复制到桌面
echo ========================================
echo.
echo 您可以运行以下命令测试:
echo   C:\Users\test\Desktop\openspec.exe --help
echo   C:\Users\test\Desktop\openspec.exe --version
echo   C:\Users\test\Desktop\openspec.exe --info
echo.
pause