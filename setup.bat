@echo off
title Установщик Digital Liberator (Maximum Edition)
color 0b
echo ====================================================
echo            УСТАНОВКА DIGITAL LIBERATOR
echo ====================================================
echo.

echo [1/3] Обновление pip...
python -m pip install --upgrade pip

echo.
echo [2/3] Установка библиотеки customtkinter (для красивого интерфейса)...
pip install customtkinter

echo.
echo [3/3] Установка библиотеки requests (для проверки соединения)...
pip install requests

echo.
echo ====================================================
echo УСТАНОВКА ЗАВЕРШЕНА!
echo Теперь нажмите ПКМ на liberator.py -> Запуск от имени Администратора.
echo ====================================================
pause