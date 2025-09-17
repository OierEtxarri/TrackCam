from ultralytics import YOLO

# Modelo por defecto (descarga automática la primera vez)
model = YOLO('yolov8n.pt')

# Track desde la webcam (device 0). Ajusta conf y persistencia de resultados.
model.track(source=0, conf=0.25, show=True, agnostic_nms=False, classes=None)
