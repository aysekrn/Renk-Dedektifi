# 🤖 Renk Dedektifi - Premium Eğitim Robotu

Minik eğitim robotları için geliştirilmiş, renk tanıma ve öğrenmeye dayalı interaktif bir eğitim uygulaması.

## 🎮 Oyun Mekanizması

### Temel Kurallar
- **10 Renk Sorusu**: Uygulamada 10 farklı temel renk bulunur
  - Kırmızı, Mavi, Yeşil, Sarı, Turuncu
  - Mor, Pembe, Kahverengi, Siyah, Beyaz

- **3 Hak Sistemi**: Her soru için 3 hak tanınır
  - Doğru renk gösterilirse sıradaki soruya geçilir
  - Yanlış renk gösterilirse "Bu [hedef renk] değil" denir
  - Hak tamamlansa soru atlanır

- **Bekleme Süresi**: 
  - Soru sorulduktan sonra 15 saniye dinleme süresi
  - Yanlış cevaptan sonra 15 saniye bekleme
  - Doğru cevaptan sonra 5 saniye ara

### Oyun Akışı
1. **Başlangıç**: "🚀 OYUNU BAŞLAT" butonuna tıkla
2. **Soru Aşaması**: Robot "...rengini gösterir misin?" sorusu sorar
3. **Hazırlanma**: 15 saniye dinleme ve hazırlık süresi
4. **Algılama**: "Şimdi rengini göster!" diyerek algılamayı başlatır
5. **Tepki**: Çocuk rengi gösterir ve sistem algılar
6. **Geri Bildirim**: Doğru/Yanlış mesajı verilir
7. **Sonraki Soru**: Bir sonraki soruya geçilir

### Skor Sistemi
- ✅ Doğru cevap: +1 puan
- ❌ Yanlış cevap: Kaydedilir ama puan vermez
- 📊 Başarı Oranı: %80+ = Mükemmel, %60-80 = İyi, <60% = Tekrar Et
- ⏱️ Tepki Süresi: Her doğru cevap için harcanan zamanı kaydeder

## 🎨 Arayüz Özellikleri

### Ana Bileşenler
1. **Başlık**: "🤖 Renk Dedektifi Eğitim Robotu 🌈"
2. **Soru Alanı**: Hangi rengi göstereceğini söyleyen etkileşimli robot avatarı
3. **Video Ekranı**: Kameradan canlı olarak gelen görüntü (640x480)
4. **Kontrol Paneli**:
   - 🔊 **Tekrar Dinle**: Soruyu tekrar sesli söyle
   - ❤️ **Hak Göstergesi**: Kalan deneme hakları (3 kalp)
   - 💡 **İpucu**: Renk hakkında ipucu al

### Durum Göstergeleri
- 📊 **İlerleme Çubuğu**: 10 sorudan kaçını bitirdiğini gösterir
- 📝 **Durum Mesajı**: Mevcut durumu açıklar (Hazırlanıyor, Algılanıyor, vb.)
- ⭐ **Skor**: Doğru ve yanlış cevap sayısı
- ⏱️ **Tepki Süresi**: Son doğru cevap için harcanan zaman

## 🎤 Ses Özellikleri

- Tüm soru ve mesajlar Türkçe sesle söylenir (gTTS)
- Pygame mixer ile yüksek kalitede ses oynatma
- İnternetli ses sentezi (gTTS)
- Ses dosyaları otomatik olarak temizlenir

## 📱 Teknoloji Stack

- **PyQt6**: Modern, platformlar arası arayüz
- **OpenCV**: Gerçek zamanlı kamera işleme ve renk algılama
- **NumPy**: Görüntü işleme hesaplamaları
- **gTTS**: Google Text-to-Speech API
- **Pygame**: Ses çalma sistemi

## 🚀 Kurulum ve Çalıştırma

### Gereksinimler
```bash
pip install -r requirements.txt
```

### Çalıştırma
```bash
python main.py
```

## 🔧 Proje Yapısı

```
color_app2/
├── main.py                 # Ana uygulama (PyQt6 GUI + Oyun Mekanizması)
├── requirements.txt        # Bağımlılıklar
├── core/
│   ├── __init__.py
│   ├── detector.py        # Renk algılama motoru (OpenCV + HSV)
│   ├── camera.py          # Kamera yönetimi
│   └── voice_engine.py    # Ses sistemi (gTTS + Pygame)
└── ui/
    ├── __init__.py
    ├── widgets.py         # PyQt6 UI bileşenleri
    └── styles.py          # Modern QSS stilleri
```

## 🎯 İyileştirmeler

### Orijinal Tkinter'dan PyQt6'ya Taşınanlar
✅ Modüler mimari (core & ui ayrımı)  
✅ Geliştirilmiş HSV renk algılama (10 renk)  
✅ Morfoloji işlemleri (noise reduction)  
✅ Güvenilirlik sistemi (dinamik eşik değerleri)  
✅ Kapsamlı soru-cevap mekanizması  
✅ 3 hak sistemi  
✅ Tepki süresi ölçümü  
✅ Oyun sonu karne ve analiz  
✅ Modern PyQt6 arayüzü  
✅ Simülasyon modu (kamera yok ise)  
✅ Video overlay ve renk işleme  

## 🎓 Eğitim Özellikleri

- **İnteraktif Öğrenme**: Gerçek zamanlı geri bildirim
- **Sesli Talimatlar**: Türkçe sesli yönergeler
- **İpucu Sistemi**: Renk hakkında ipuçları
- **Performans Analizi**: Başarı oranı ve tepki zamanı
- **Motivasyon**: Övgü sözleri ve emoticon'lar

## 📊 Başarı Kriterleri

```
%80+ ⭐ MÜKEMMEL
%60-79 👍 İYİ
<60% 💪 TEKRAR DENE
```

## 🐛 Bilinen Limitasyonlar

- Kamera bağlantısı başarısız olursa simülasyon moduna geçer
- İnternet olmadan ses sentezi çalışmaz
- HSV değerleri değişken ışık koşullarında ayarlanması gerekebilir

## 🔍 Teknik Detaylar

### Renk Algılama (HSV)
- Dönüştürülen HSV color space'te aralıklar tanımlanır
- Morfoloji işlemleri (opening, closing) ile gürültü azaltılır
- Piksel sayısı dinamik eşik değerleri ile karşılaştırılır

### Kamera Bağlantısı
- OpenCV ile DirectShow desteği
- Başarısız olursa simülasyon modu etkinleştirilir
- 640x480 çözünürlükte 30 FPS

### Performans
- 30ms frame işleme süresi
- Gerçek zamanlı renk algılama
- Threading ile ses işlemleri (UI bloke olmuyor)

## 📝 Notlar

Bu uygulama, minik eğitim robotlarına renk tanıma becerisi öğretmek için tasarlanmıştır.
Çocuğa eğlenceli ve interaktif bir şekilde temel renkler hakkında bilgi verir.

---

Geliştirici: Kopilot  
Versiyon: 1.0  
Tarih: 2026
