# core/detector.py
import cv2
import numpy as np

class ColorDetector:
    def __init__(self):
        # HSV Formatı: (H: Renk Özü, S: Doygunluk, V: Parlaklık)
        # Doygunluk (S) değerlerini artırarak "soluk" renk hatalarını engelledik.
        self.RENKLER_HSV = {
            # Kırmızı: İki aralığı var (0-10 ve 170-180 arası)
            "Kırmızı": [([0, 140, 70], [10, 255, 255]), ([170, 140, 70], [180, 255, 255])],
            
            # Yeşil: 40-80 arası
            "Yeşil": [([40, 80, 40], [80, 255, 255])],
            
            # Mavi: Doygunluk (S) 50'den 130'a çıkarıldı (Gölgeleri mavi sanmasın)
            "Mavi": [([100, 130, 50], [130, 255, 255])],
            
            # Sarı: Parlaklık isteğini artırdık
            "Sarı": [([20, 100, 100], [35, 255, 255])],
            
            # Turuncu: Doygunluk 100'den 150'ye çıktı (Ten rengini turuncu sanmasın)
            "Turuncu": [([5, 150, 150], [15, 255, 255])],
            
            # Mor
            "Mor": [([130, 60, 50], [160, 255, 255])],
            
            # Pembe
            "Pembe": [([140, 60, 100], [165, 255, 255])],
            
            # Kahverengi: Çok dar bir aralık
            "Kahverengi": [([10, 50, 20], [20, 200, 120])],
            
            # Siyah: Çok düşük parlaklık
            "Siyah": [([0, 0, 0], [180, 255, 40])],
            
            # Beyaz: Çok düşük doygunluk, yüksek parlaklık
            "Beyaz": [([0, 0, 200], [180, 30, 255])]
        }

    def detect_color(self, hsv, color_name):
        """Tek bir rengin piksel sayısını döndürür"""
        if color_name not in self.RENKLER_HSV:
            return 0
        
        mask = None
        for (lower, upper) in self.RENKLER_HSV[color_name]:
            lower_np = np.array(lower, dtype="uint8")
            upper_np = np.array(upper, dtype="uint8")
            curr_mask = cv2.inRange(hsv, lower_np, upper_np)
            mask = curr_mask if mask is None else cv2.bitwise_or(mask, curr_mask)
        
        if mask is not None:
            # Gürültü temizleme (Küçük noktaları yok et)
            kernel = np.ones((5, 5), np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
            return cv2.countNonZero(mask)
        return 0

    def get_detected_colors(self, hsv):
        """Tüm renkleri tarar"""
        results = {}
        for renk in self.RENKLER_HSV.keys():
            results[renk] = self.detect_color(hsv, renk)
        return results