import numpy as np
import cv2 as cv
import mediapipe as mp
import time

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1,
)

cap = cv.VideoCapture(0)
if not cap.isOpened():
    print('Falha ao abrir a câmera')
    exit()

with HandLandmarker.create_from_options(options) as landmarker:

    while True:
        ret, frame = cap.read()

        if not ret:
            print('Falha ao ler o frame')
            break

        frame = cv.flip(frame, 1)

        frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
        timestamp_ms = int(time.time() * 1000)

        resultado = landmarker.detect_for_video(mp_image, timestamp_ms)

        if resultado.hand_landmarks:
                altura, largura, _ = frame.shape
                for mao in resultado.hand_landmarks:
                    for ponto in mao:
                        cx, cy = int(ponto.x * largura), int(ponto.y * altura)
                        cv.circle(frame, (cx, cy), 5, (0, 255, 0), -1)

        cv.imshow('frame', frame)
        if cv.waitKey(1) == ord('q'):
                break

cap.release()
cv.destroyAllWindows()