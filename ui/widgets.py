# ui/widgets.py
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
    QLabel, QProgressBar, QStackedLayout, QGridLayout, QFrame
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPixmap

class GameUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("MainWidget")
        
        # --- SAHNE YÖNETİCİSİ (STACK LAYOUT) ---
        # Bu yapı sayesinde sayfalar arası (Oyun <-> Karne) geçiş yapacağız
        self.stack = QStackedLayout(self)
        
        # 1. Sayfa: Oyun Ekranı
        self.page_game = QWidget()
        self.setup_game_ui()
        self.stack.addWidget(self.page_game)
        
        # 2. Sayfa: Karne Ekranı
        self.page_report = QWidget()
        self.setup_report_ui()
        self.stack.addWidget(self.page_report)

    def setup_game_ui(self):
        """Oyun sırasındaki ekran tasarımı"""
        layout = QVBoxLayout(self.page_game)
        layout.setSpacing(8)
        layout.setContentsMargins(15, 10, 15, 10)
        
        # Başlık
        self.lbl_title = QLabel("🤖 Renk Dedektifi")
        self.lbl_title.setObjectName("Title")
        self.lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_title)
        
        # Soru Alanı
        self.lbl_question = QLabel("Hazır mısın? Oyunu başlat!")
        self.lbl_question.setObjectName("Question")
        self.lbl_question.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_question)
        
        # Video Ekranı
        self.video_screen = QLabel()
        self.video_screen.setObjectName("VideoScreen")
        self.video_screen.setFixedSize(400, 300) 
        self.video_screen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.video_screen, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Kontroller
        control_layout = QHBoxLayout()
        self.btn_sound = QPushButton("🔊 Dinle")
        self.btn_sound.setObjectName("ControlBtn")
        self.btn_sound.setFixedSize(90, 35)
        
        self.lbl_hearts = QLabel("❤️❤️❤️")
        self.lbl_hearts.setFont(QFont("Segoe UI Emoji", 18))
        
        self.btn_hint = QPushButton("💡 İpucu")
        self.btn_hint.setObjectName("ControlBtn")
        self.btn_hint.setFixedSize(90, 35)
        
        control_layout.addWidget(self.btn_sound)
        control_layout.addStretch()
        control_layout.addWidget(self.lbl_hearts)
        control_layout.addStretch()
        control_layout.addWidget(self.btn_hint)
        layout.addLayout(control_layout)
        
        # İstatistikler
        stats_layout = QHBoxLayout()
        self.lbl_score = QLabel("⭐ Skor: 0")
        self.lbl_score.setObjectName("ScoreLabel")
        layout.addWidget(self.lbl_score)
        
        # İlerleme Çubuğu
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("GameProgress")
        self.progress_bar.setMaximum(10)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)
        
        # Durum Mesajı
        self.lbl_status = QLabel("Robot seni bekliyor...")
        self.lbl_status.setObjectName("Status")
        self.lbl_status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_status)
        
        # Başlat Butonu
        self.btn_action = QPushButton("🚀 OYUNU BAŞLAT")
        self.btn_action.setObjectName("PrimaryBtn")
        self.btn_action.setFixedSize(220, 55)
        layout.addWidget(self.btn_action, alignment=Qt.AlignmentFlag.AlignCenter)

    def setup_report_ui(self):
        """Oyun sonu karne ekranı tasarımı"""
        layout = QVBoxLayout(self.page_report)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Karne Başlığı
        lbl_report_title = QLabel("🎓 OYUN KARNESİ")
        lbl_report_title.setStyleSheet("font-size: 32px; font-weight: bold; color: #2C3E50; margin-bottom: 10px;")
        lbl_report_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(lbl_report_title)
        
        # Büyük Skor Göstergesi
        self.lbl_final_score = QLabel("0 / 10")
        self.lbl_final_score.setStyleSheet("""
            font-size: 64px; 
            font-weight: bold; 
            color: #FF6B6B; 
            background-color: white; 
            border-radius: 20px; 
            padding: 15px;
            border: 2px dashed #FF6B6B;
        """)
        self.lbl_final_score.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.lbl_final_score)
        
        layout.addSpacing(20)
        
        # Sonuç Listesi (Grid içinde düzenli görünsün)
        # Bunu bir Frame içine alıp beyaz zemin yapalım
        results_frame = QFrame()
        results_frame.setStyleSheet("background-color: white; border-radius: 15px;")
        self.results_layout = QGridLayout(results_frame)
        self.results_layout.setContentsMargins(20, 20, 20, 20)
        self.results_layout.setSpacing(15)
        
        layout.addWidget(results_frame)
        
        layout.addStretch()
        
        # Tekrar Oyna Butonu
        self.btn_restart = QPushButton("🔄 TEKRAR OYNA")
        self.btn_restart.setObjectName("PrimaryBtn") # Aynı stili kullansın
        self.btn_restart.setFixedSize(250, 60)
        layout.addWidget(self.btn_restart, alignment=Qt.AlignmentFlag.AlignCenter)

    # --- YARDIMCI METODLAR ---

    def update_status(self, text, is_error=False):
        self.lbl_status.setText(text)

    def update_score(self, score, progress_val):
        self.lbl_score.setText(f"⭐ Skor: {score}")
        self.progress_bar.setValue(progress_val)

    def update_hearts(self, lives):
        self.lbl_hearts.setText("❤️" * lives if lives > 0 else "💔")

    def set_camera_image(self, pixmap):
        self.video_screen.setPixmap(pixmap)

    def show_game_page(self):
        """Oyun sahnesine geç"""
        self.stack.setCurrentWidget(self.page_game)
        self.reset_view()

    def reset_view(self):
        """Oyun arayüzünü sıfırla"""
        self.progress_bar.setValue(0)
        self.lbl_score.setText("⭐ Skor: 0")
        self.btn_action.setText("❌ ÇIKIŞ")
        self.lbl_hearts.setText("❤️❤️❤️")
        self.lbl_status.setText("Oyun Başlıyor...")

    def show_report_page(self, results, score):
        """Karne sahnesine geç ve sonuçları doldur"""
        self.lbl_final_score.setText(f"{score} / 10")
        
        # Eski sonuçları temizle (Widget'ları sil)
        while self.results_layout.count():
            item = self.results_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        # Yeni sonuçları ekle (2 Sütun halinde)
        # Örnek: Kırmızı ✅   |   Mavi ❌
        row, col = 0, 0
        for color, is_success in results:
            icon = "✅" if is_success else "❌"
            bg_color = "#E8F5E9" if is_success else "#FFEBEE" # Yeşilimsi veya Kırmızımsı arka plan
            text_color = "#2E7D32" if is_success else "#C62828"
            
            lbl = QLabel(f"{icon} {color}")
            lbl.setStyleSheet(f"""
                font-size: 16px; 
                font-weight: bold; 
                padding: 8px; 
                background-color: {bg_color}; 
                color: {text_color};
                border-radius: 8px;
            """)
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            self.results_layout.addWidget(lbl, row, col)
            
            # Grid mantığı (2 sütunlu)
            col += 1
            if col > 1:
                col = 0
                row += 1
        
        # Sahneyi değiştir
        self.stack.setCurrentWidget(self.page_report)