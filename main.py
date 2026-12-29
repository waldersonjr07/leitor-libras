import numpy as np
import cv2 as cv

cap = cv.VideoCapture(0)
if not cap.isOpened():
    print('Falha ao abrir a câmera')
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print('Falha ao ler o frame')
        break

    frame = cv.flip(frame, 1)

    frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    cv.imshow('frame', frame)
    if cv.waitKey(1) == ord('q'):
        break

cap.release()
cv.destroyAllWindows()