@echo off
chcp 65001 >nul
echo ========================================
echo 初始化Git仓库并启用AI提交功能
echo ========================================
echo.

echo [步骤1] 检查Git是否已安装...
git --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Git，请先安装Git
    echo 下载地址: https://git-scm.com/download/win
    pause
    exit /b 1
)
echo [完成] Git已安装
echo.

echo [步骤2] 初始化Git仓库...
if exist .git (
    echo [警告] .git目录已存在，跳过初始化
) else (
    git init
    echo [完成] Git仓库初始化成功
)
echo.

echo [步骤3] 配置Git用户信息（如果未配置）...
git config user.name >nul 2>&1
if errorlevel 1 (
    echo 请输入您的Git用户名:
    set /p username=
    git config --global user.name "%username%"
)

git config user.email >nul 2>&1
if errorlevel 1 (
    echo 请输入您的Git邮箱:
    set /p email=
    git config --global user.email "%email%"
)
echo [完成] Git配置完成
echo.

echo [步骤4] 创建.gitignore文件（如果不存在）...
if not exist .gitignore (
    (
        echo # Python
        echo __pycache__/
        echo *.py[cod]
        echo *$py.class
        echo *.so
        echo .Python
        echo build/
        echo develop-eggs/
        echo dist/
        echo downloads/
        echo eggs/
        echo .eggs/
        echo lib/
        echo lib64/
        echo parts/
        echo sdist/
        echo var/
        echo wheels/
        echo *.egg-info/
        echo .installed.cfg
        echo *.egg
        echo.
        echo # Virtual Environment
        echo venv/
        echo ENV/
        echo env/
        echo.
        echo # IDE
        echo .vscode/
        echo .idea/
        echo *.swp
        echo *.swo
        echo *~
        echo.
        echo # OS
        echo .DS_Store
        echo Thumbs.db
        echo.
        echo # Node
        echo node_modules/
        echo package-lock.json
    ) > .gitignore
    echo [完成] .gitignore文件已创建
) else (
    echo [完成] .gitignore文件已存在
)
echo.

echo [步骤5] 添加所有文件到Git...
git add .
echo [完成] 文件已暂存
echo.

echo [步骤6] 创建初始提交...
git commit -m "Initial commit: 项目初始化"
if errorlevel 1 (
    echo [警告] 提交失败或无更改
) else (
    echo [完成] 初始提交成功
)
echo.

echo ========================================
echo Git仓库初始化完成！
echo ========================================
echo.
echo 接下来的步骤：
echo 1. 重新打开PyCharm或刷新项目
echo 2. 进入 VCS ^> Enable Version Control Integration
echo 3. 选择 "Git" 并确认
echo 4. 现在AI生成提交消息的按钮应该可以使用了
echo.
echo 如需使用AI功能，请确保：
echo - PyCharm版本为2023.3或更高
echo - 已安装AI Assistant插件（可选）
echo - 网络连接正常（AI功能需要联网）
echo.
pause