@echo off
echo ========================================
echo 近视眼PPT生成工具
echo ========================================
echo.

echo [1/2] 正在安装 python-pptx 库...
python -m pip install python-pptx
if %errorlevel% neq 0 (
    echo 安装失败，请检查网络连接
    pause
    exit /b 1
)

echo.
echo [2/2] 正在生成PPT...
python create_myopia_ppt.py

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo PPT生成成功！
    echo 文件位置: d:\daima\aicode\近视眼的形成.pptx
    echo ========================================
) else (
    echo.
    echo PPT生成失败
)

echo.
pause
