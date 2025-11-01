@echo off
chcp 65001
title Telegram Grabber
echo ===============================
echo     TELEGRAM GRABBER v1.0
echo ===============================
echo.

if not exist config.yaml (
    echo ❌ config.yaml не найден!
    pause
    exit
)

if not exist sessions (
    mkdir sessions
)

if not exist logs (
    mkdir logs
)

echo 🚀 Запуск системы...
python main.py

if errorlevel 1 (
    echo ❌ Ошибка запуска!
    pause
)