from ultralytics import YOLO
import cv2

# 1. Load model đã train
model = YOLO("runs/detect/coca_yolov8_small9_continued2/weights/best.pt")  # đường dẫn tới file .pt của bạn

# 2. Load ảnh
img_path = "test111.png"  # ảnh bất kỳ
img = cv2.imread(img_path)

# 3. Predict
results = model.predict(img)

# 4. Hiển thị kết quả với bounding box
for r in results:
    r.plot(show=True)  # show=True sẽ hiện cửa sổ ảnh với box, label, confidence


