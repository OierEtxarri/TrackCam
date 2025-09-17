Minimal webcam tracker using Ultralytics YOLO

Prerequisites

- Python 3.9+
- A webcam available as device 0

Install

pip install -r requirements.txt

Run

python webcam_tracker.py

Notes

- The first run will download `yolov8n.pt` (small model).
- To run headless (no window), set `show=False` in the script and use `save=True` to save results.
