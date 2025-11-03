from ultralytics import YOLO
import cv2

# 미리 학습된 가벼운 YOLOv8 모델 불러오기
model = YOLO("yolov8n.pt")

def detect_objects(input_path, output_path):
    """
    input_path: 입력 이미지 경로
    output_path: 결과 이미지 저장 경로
    """
    results = model.predict(source=input_path, save=False)
    annotated_img = results[0].plot()  # 탐지 결과 그리기
    cv2.imwrite(output_path, annotated_img)
