# Real-Time Smart Surveillance System

An AI-powered security and surveillance system built with Python, OpenCV, and Ultralytics YOLO. It combines real-time human detection, motion tracking, facial recognition, automated alerts, and a web dashboard to monitor spaces and reduce false alarms.

## Features

* **Dual-Verification Intruder Detection:** Combines frame-differencing motion detection with YOLOv11 human-only filtering so pets, shadows, or moving objects do not trigger false alarms.
* **Facial Recognition (`trusted_faces/`):** Differentiates authorized individuals from unknown visitors before sounding an alarm or logging an intruder snapshot (`intruders/`).
* **Instant Alerts & Audio Alarm:** Triggers a crisp local siren (`alarm.wav`) via Pygame and dispatches real-time notifications via bot/messaging integration (`bot.py`).
* **Web Dashboard (`app.py`):** Provides a browser interface to monitor system status, review event logs (`logs.txt`), and manage subscribers (`subscribers.json`).

## Project Structure

```text
Real-Time-Surveillance-System/
└── Smart_Surveillance/
    ├── main.py            # Core surveillance loop (YOLO + motion + alarm trigger)
    ├── app.py             # Web dashboard server
    ├── bot.py             # Automated alert/messaging handler
    ├── tracker.py         # Detection & event tracking utilities
    ├── alarm.wav          # Local security siren audio
    ├── subscribers.json   # Alert recipient configuration
    ├── logs.txt           # System activity and alert logs
    ├── trusted_faces/     # Reference images of authorized people
    └── intruders/         # Captured snapshots of unrecognized detections
