# core/camera.py
import cv2
import numpy as np
from PyQt6.QtGui import QImage, QPixmap

class Camera:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.is_simulation = not self.cap.isOpened()

    def get_frame(self):
        if self.is_simulation:
            frame = np.zeros((300, 400, 3), dtype=np.uint8)
            cv2.putText(frame, "Kamera Yok", (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
            return frame
        
        ret, frame = self.cap.read()
        if not ret: return None
        
        # Aynalama ve Boyutlandırma
        frame = cv2.flip(frame, 1)
        return cv2.resize(frame, (400, 300))

    def convert_to_pixmap(self, frame):
        """OpenCV formatını PyQt formatına çevirir"""
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        img = QImage(rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
        return QPixmap.fromImage(img)

    def release(self):
        if self.cap: self.cap.release()