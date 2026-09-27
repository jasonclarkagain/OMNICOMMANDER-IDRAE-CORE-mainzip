#!/bin/bash

# 1. Fix Docker Permissions & Service
export DOCKER_HOST=unix:///var/run/docker.sock
sudo systemctl unmask docker >/dev/null 2>&1
sudo systemctl start docker

# 2. Enter the Project Directory
cd ~/omnicommander_project

# 3. Activate Virtual Environment
if [ -d "venv" ]; then
    source venv/bin/activate
    echo "[✅] Virtual Environment Activated"
else
    echo "[!] venv not found. Creating one..."
    python3 -m venv venv
    source venv/bin/activate
fi

# 4. Self-Healing Dependency Check
if ! command -v streamlit &> /dev/null; then
    echo "[!] Streamlit missing in venv. Installing requirements..."
    pip install streamlit psutil pandas requests aiohttp beautifulsoup4 bandit
fi

# 5. Clear VRAM and Reset Ollama
echo "[*] Purging VRAM & Resetting Ollama..."
sudo pkill -f "ollama serve"
nohup ollama serve > /dev/null 2>&1 &
sleep 2

# 6. Verify Docker Connectivity
if docker ps > /dev/null 2>&1; then
    echo "[✅] Docker Sandbox: Connected"
else
    echo "[⚠️] Permission issue? Running fix..."
    sudo chmod 666 /var/run/docker.sock
fi

# 7. Launch the Dashboard
echo "[*] Starting OMNICOMMANDER Dashboard..."
streamlit run omni_dash.py
