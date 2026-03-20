#!/bin/bash
echo "正在激活虚拟环境..."
source venv/bin/activate
echo "正在启动项目..."
streamlit run main.py
