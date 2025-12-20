from ultralytics import YOLO
import os
# 1️⃣ Load YOLOv8 pre-trained (nhẹ, nhanh)
# model = YOLO("yolov8n.pt")  # có thể đổi yolov8s/m nếu muốn chính xác hơn

# dataset_path = "D:/ChuyenDeTrain/dataset"
# labels_train = os.listdir(os.path.join(dataset_path, "labels/train"))
# labels_val = os.listdir(os.path.join(dataset_path, "labels/val"))
# labels_train = [f for f in labels_train if f.lower().endswith(".txt")]
# labels_val = [f for f in labels_val if f.lower().endswith(".txt")]
# total_labels = 0
# for label_file in labels_train:
#     with open(os.path.join(dataset_path, "labels/train", label_file)) as f:
#         total_labels += len(f.readlines())
# print(f"Total object labels in train: {total_labels}")
#
#
#
# model.train(
#     data="dataset.yaml",    # file yaml chuẩn YOLO
#     epochs=200,             # tăng epoch vì dataset nhỏ
#     imgsz=640,              # kích thước ảnh
#     batch=4,                # dataset nhỏ nên batch nhỏ
#     name="coca_yolov8_small",
#     device='cpu',               # GPU=0, CPU='cpu'
#     augment=True            # bật augmentation để nhân số ảnh
# )
#
# # 3️⃣ Sau khi train xong, weights sẽ nằm tại:
# # runs/train/coca_yolov8_small/weights/best.pt


# # Load model cũ
# model = YOLO("runs/detect/coca_yolov8_small9/weights/best.pt")
#
# # Train tiếp
# model.train(
#     data="dataset.yaml",
#     epochs=100,   # số epoch train tiếp
#     batch=4,
#     imgsz=640,
#     name="coca_yolov8_small9_continued",
#     pretrained=True
# )