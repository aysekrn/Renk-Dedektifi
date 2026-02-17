# core/config.py

# --- OYUN İÇERİĞİ ---

# Sorulacak Renklerin Listesi
QUESTION_LIST = [
    "Kırmızı", "Mavi", "Yeşil", "Sarı", "Turuncu", 
    "Mor", "Pembe", "Kahverengi", "Siyah", "Beyaz"
]

# Her Renk İçin İpuçları
HINTS = {
    "Kırmızı": "Elma gibi bir renk! 🍎", 
    "Mavi": "Gökyüzü bu renktir! ☁️", 
    "Yeşil": "Ağaçların yaprakları gibi! 🌿", 
    "Sarı": "Güneşin rengi! ☀️",
    "Turuncu": "Portakalın rengi! 🍊", 
    "Mor": "Patlıcanın rengi! 🍆",
    "Pembe": "Pamuk şeker gibi! 🍭", 
    "Siyah": "Gece gibi karanlık! 🌑",
    "Beyaz": "Kar gibi tertemiz! ❄️", 
    "Kahverengi": "Toprak ve çikolata! 🍫"
}

# --- OYUN AYARLARI ---

# Oyuncunun toplam hakkı
MAX_LIVES = 3

# Görüntü İşleme Hassasiyeti (Piksel Sayısı)
# Bu değerden fazla ise "Doğru Renk" kabul edilir
DETECT_THRESHOLD = 7000   

# Bu değerden fazla başka bir renk varsa "Yanlış Renk" uyarısı verilir
# NOT: Mavi/Turuncu karışıklığını önlemek için bu değeri 10.000'den 15.000'e yükselttik.
# Artık kameraya rengi daha büyük ve net göstermeleri gerekecek.
WRONG_THRESHOLD = 15000   

# --- ZAMANLAMA AYARLARI (Milisaniye) ---

# Doğru bilince bir sonraki soruya geçmeden önceki bekleme süresi (4 saniye)
WAIT_TIME_CORRECT = 4000  

# Yanlış bilince tekrar denemeden önceki bekleme süresi (10 saniye)
WAIT_TIME_WRONG = 10000