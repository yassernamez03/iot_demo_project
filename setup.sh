#!/bin/bash
set -e

echo "=== Smart Health IoT — Automated Setup ==="

# 1. Python dependencies
echo "[1/4] Installing Python dependencies..."
pip install -r requirements.txt

# 2. Node-RED global install (skip if already installed)
echo "[2/4] Installing Node-RED..."
npm list -g node-red &>/dev/null || npm install -g --unsafe-perm node-red

# 3. Dashboard plugin
echo "[3/4] Installing Node-RED dashboard plugin..."
mkdir -p ~/.node-red
cd ~/.node-red
npm list node-red-dashboard &>/dev/null || npm install node-red-dashboard
cd -

# 4. Import flows
echo "[4/4] Copying flows.json to Node-RED userdir..."
cp flows.json ~/.node-red/flows.json

echo ""
echo "✓ Setup complete."
echo ""
echo "TO RUN:"
echo "  Terminal 1: node-red"
echo "  Terminal 2: python simulator.py"
echo "  Browser:    http://127.0.0.1:1880/ui"
