@echo off
title 数学建模智能体
echo 正在激活虚拟环境...
call venv\Scripts\activate.bat
echo 正在启动项目...
streamlit run main.py
pause
