# 🏥 Smart Health IoT — Patient Monitoring System

Real-time patient vital-sign monitoring using MQTT, Python, and Node-RED.

---

## Architecture

```
┌──────────────┐       MQTT (port 1883)       ┌──────────────────┐
│              │  ───────────────────────────► │                  │
│  simulator   │   topic: smarthealth/        │    Node-RED      │
│   .py        │    patient/001/vitals        │    Dashboard     │
│              │                               │                  │
│  (Python)    │   topic: smarthealth/        │  ┌────────────┐  │
│              │    patient/001/alerts ───────►│  │  Gauges    │  │
└──────────────┘                               │  │  Chart     │  │
       │                                       │  │  Alerts    │  │
       ▼                                       │  └────────────┘  │
  HiveMQ Public Broker                        └──────────────────┘
  broker.hivemq.com:1883                       http://127.0.0.1:1880/ui
```

---

## Prerequisites

| Tool       | Version  | Check command        |
|------------|----------|----------------------|
| Python     | ≥ 3.8    | `python --version`   |
| Node.js    | ≥ 18     | `node --version`     |
| npm        | ≥ 9      | `npm --version`      |

---

## Setup & Quick Start

Follow these steps in order before running the project for the first time.

### Step 1 — Install Python dependencies

```bash
pip install -r requirements.txt
```

### Step 2 — Install Node-RED globally

```bash
npm install -g --unsafe-perm node-red
```

### Step 3 — Install the Node-RED Dashboard plugin

```bash
# Linux / macOS
cd ~/.node-red
npm install node-red-dashboard

# Windows (Command Prompt)
cd %USERPROFILE%\.node-red
npm install node-red-dashboard
```

### Step 4 — Import the flow

Copy `flows.json` into your Node-RED user directory:

```bash
# Linux / macOS
cp flows.json ~/.node-red/flows.json

# Windows (Command Prompt)
copy /Y flows.json %USERPROFILE%\.node-red\flows.json
```

Or import it manually via the UI — see **Manual Flow Import** below.

### Step 5 — Start Node-RED (Terminal 1)

```bash
node-red
```

### Step 6 — Start the simulator (Terminal 2)

```bash
python simulator.py
```

Then open **http://127.0.0.1:1880/ui** in your browser.

---

## Alert Demo (The Highlight 🎯)

To trigger tachycardia alerts during your live presentation, run:

```bash
python simulator.py --abnormal
```

This sets the heart-rate Gaussian mean to **115 bpm**, which will:
- Fire `⚠ HIGH HEART RATE` alerts on every reading
- Turn the HR gauge **red** on the dashboard
- Show a toast notification for critical events

Press `Ctrl+C` to stop, then restart normally with `python simulator.py`.

---

## Project Structure

```
├── simulator.py        # Python MQTT vital-sign publisher
├── flows.json          # Node-RED flow (import via Menu → Import)
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Manual Flow Import (if you skipped Step 4)

1. Open Node-RED at `http://127.0.0.1:1880`
2. Click the **☰ Menu** → **Import** → **Clipboard**
3. Paste the contents of `flows.json`
4. Click **Import** → **Deploy**

---

## Troubleshooting

| # | Problem | Solution |
|---|---------|----------|
| 1 | `ModuleNotFoundError: No module named 'paho'` | Run `pip install -r requirements.txt` |
| 2 | Node-RED shows "not connected" for MQTT | Check your internet connection — the demo uses the public HiveMQ broker |
| 3 | Dashboard page is blank at `/ui` | Ensure `node-red-dashboard` is installed: `cd ~/.node-red && npm install node-red-dashboard` then restart Node-RED |
| 4 | Gauges not updating | Click **Deploy** in the Node-RED editor after importing `flows.json` |
| 5 | Port 1880 already in use | Kill the existing process: `npx kill-port 1880` or change port with `node-red -p 1881` |
| 6 | Python script connects but no data on dashboard | Verify topics match exactly: `smarthealth/patient/001/vitals` in both simulator and flow |

---

## Extra Features Implemented

- **`--abnormal` CLI flag** — switches to tachycardia simulation without editing code
- **Dedicated alert topic** — `smarthealth/patient/001/alerts` publishes alert-only payloads on threshold breach
- **Toast notifications** — `ui_toast` node fires a popup on critical SpO2 values

---

## License

Academic demo — free to use for educational purposes.