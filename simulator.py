#!/usr/bin/env python3
"""
Smart Health IoT — Patient Vital-Sign Simulator
Publishes synthetic vital signs to an MQTT broker every 2 seconds.

Usage:
    python simulator.py              # Normal vitals
    python simulator.py --abnormal   # Tachycardia simulation (HR mean ~ 115)
"""

import paho.mqtt.client as mqtt
import json
import time
import random
import argparse

# ── Configuration ────────────────────────────────────────────────
BROKER       = "broker.hivemq.com"
PORT         = 1883
TOPIC_VITALS = "smarthealth/patient/001/vitals"
TOPIC_ALERTS = "smarthealth/patient/001/alerts"
CLIENT_ID    = "simulator-P-001"
QOS          = 1
INTERVAL     = 2  # seconds


# ── Detect paho-mqtt major version ──────────────────────────────
_PAHO_V2 = hasattr(mqtt, "CallbackAPIVersion")


# ── MQTT callbacks ──────────────────────────────────────────────
if _PAHO_V2:
    def on_connect(client, userdata, flags, rc, properties=None):
        # In paho v2, rc is a ReasonCode object
        if rc.value == 0:
            print("[OK] Connected to MQTT broker successfully")
        else:
            print(f"[FAIL] Connection failed with return code {rc}")

    def on_publish(client, userdata, mid, reason_code=None, properties=None):
        print(f"  └─ Message {mid} delivered")
else:
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("[OK] Connected to MQTT broker successfully")
        else:
            print(f"[FAIL] Connection failed with return code {rc}")

    def on_publish(client, userdata, mid):
        print(f"  └─ Message {mid} delivered")


# ── Vital-sign generator ───────────────────────────────────────
def generate_vitals(abnormal=False):
    """Return a tuple of synthetic vital signs using Gaussian noise."""
    hr_mean = 115 if abnormal else 75
    heart_rate  = round(random.gauss(hr_mean, 3), 1)
    spo2        = round(min(100, random.gauss(98, 0.5)), 1)
    temperature = round(random.gauss(36.8, 0.1), 2)
    return heart_rate, spo2, temperature


def check_alerts(heart_rate, spo2, temperature):
    """Return a list of alert strings for threshold breaches."""
    alerts = []
    if heart_rate > 100:
        alerts.append(f"!! HIGH HEART RATE: {heart_rate} bpm")
    if heart_rate < 50:
        alerts.append(f"!! LOW HEART RATE: {heart_rate} bpm")
    if spo2 < 94:
        alerts.append(f"!! CRITICAL SpO2: {spo2}%")
    if temperature > 38:
        alerts.append(f"!! FEVER: {temperature} C")
    return alerts


# ── Main loop ───────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Smart Health IoT Simulator")
    parser.add_argument(
        "--abnormal",
        action="store_true",
        help="Simulate tachycardia (HR mean ~ 115 bpm)",
    )
    args = parser.parse_args()

    if args.abnormal:
        print("[!] ABNORMAL MODE: simulating tachycardia (HR mean ~ 115 bpm)")

    if _PAHO_V2:
        client = mqtt.Client(
            mqtt.CallbackAPIVersion.VERSION2,
            client_id=CLIENT_ID,
        )
    else:
        client = mqtt.Client(CLIENT_ID)
    client.on_connect = on_connect
    client.on_publish = on_publish

    print(f"Connecting to {BROKER}:{PORT} ...")
    client.connect(BROKER, PORT, keepalive=60)
    client.loop_start()

    sequence = 0
    try:
        while True:
            sequence += 1
            heart_rate, spo2, temperature = generate_vitals(abnormal=args.abnormal)
            timestamp = time.strftime("%Y-%m-%dT%H:%M:%S")

            payload = {
                "patient_id":  "P-001",
                "sequence":    sequence,
                "timestamp":   timestamp,
                "heart_rate":  heart_rate,
                "spo2":        spo2,
                "temperature": temperature,
            }

            client.publish(TOPIC_VITALS, json.dumps(payload), qos=QOS)
            print(
                f"[{sequence:04d}] HR={heart_rate} bpm | "
                f"SpO2={spo2}% | Temp={temperature} C"
            )

            # ── Extra: publish alerts on a dedicated topic ──────
            alerts = check_alerts(heart_rate, spo2, temperature)
            if alerts:
                alert_payload = {
                    "patient_id": "P-001",
                    "sequence":   sequence,
                    "timestamp":  timestamp,
                    "alerts":     alerts,
                }
                client.publish(TOPIC_ALERTS, json.dumps(alert_payload), qos=QOS)
                for a in alerts:
                    print(f"  >> {a}")

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nShutting down gracefully ...")
        client.loop_stop()
        client.disconnect()
        print("[OK] Disconnected.")


if __name__ == "__main__":
    main()
