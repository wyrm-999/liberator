@echo off
title Запуск Digital Liberator
color 0b

:: Проверка на права администратора (UAC)
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Права администратора подтверждены. Запуск...
    goto run_python
) else (
    echo Запрос прав администратора...
    powershell -Command "Start-Process '%~f0' -Verb RunAs"
    exit /b
)

:run_python
:: Переходим в папку, где лежит этот батник
cd /d "%~dp0"

:: Ищем Python в системе
where python >nul 2>&1
if %errorLevel% == 0 (
    python liberator.py
    goto end
)

:: Если питон не найден как "python", пробуем "py" (стандартный лаунчер Windows)
where py >nul 2>&1
if %errorLevel% == 0 (
    py liberator.py
    goto end
)

:: Если ничего не нашли
color 0c
echo ОШИБКА: Python не найден в системе!
echo Установите Python с официального сайта и добавьте его в PATH.
pause

:end
exit