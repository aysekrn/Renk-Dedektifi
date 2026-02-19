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

# --- HASSASİYET AYARLARI (GÜNCELLENDİ: DAHA HIZLI TEPKİ) ---

# Görüntü İşleme Hassasiyeti (Piksel Sayısı)
# Bu değerden fazla ise "Doğru Renk" kabul edilir.
# ESKİ: 7000 -> YENİ: 4500 (Daha küçük renk alanlarını da hemen yakalar)
DETECT_THRESHOLD = 4500    

# Bu değerden fazla başka bir renk varsa "Yanlış Renk" uyarısı verilir.
# Mavi/Turuncu karışıklığını önlemek için yüksek tutuyoruz.
WRONG_THRESHOLD = 15000    

# --- ZAMANLAMA AYARLARI (Orta Seviye) ---

# Doğru bilince sevinme ve sonucu görme süresi 
# (2 saniye çok hızlı gelmiş olabilir, 3 saniye idealdir)
WAIT_TIME_CORRECT = 3000  

# Yanlış bilince uyarıyı okuma ve hazırlanma süresi
# (3 saniye çok kısa olabilir, 5 saniye nefes aldırır)
WAIT_TIME_WRONG = 5000

# Soru biter bitmez hemen başlamasın, 1 saniye de çocuk hazırlansın
# (3.5 saniyeden 4.5 saniyeye çektik)
QUESTION_DELAY = 4500