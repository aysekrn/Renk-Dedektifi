import sys
import cv2
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtCore import QTimer

# Modüllerimiz
from core.detector import ColorDetector
from core.voice_engine import VoiceEngine
from core.game_manager import GameManager
from core.camera import Camera
from core.config import DETECT_THRESHOLD, WRONG_THRESHOLD, WAIT_TIME_CORRECT, WAIT_TIME_WRONG
from ui.widgets import GameUI
from ui.styles import MAIN_STYLE

class RenkDedektifiApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🤖 Renk Dedektifi")
        self.setCentralWidget(GameUI())
        self.ui = self.centralWidget()
        self.setStyleSheet(MAIN_STYLE)
        
        self.camera = Camera()
        self.detector = ColorDetector()
        self.voice = VoiceEngine()
        self.game = GameManager()
        
        # Buton Bağlantıları
        self.ui.btn_action.clicked.connect(self.toggle_game)
        self.ui.btn_sound.clicked.connect(lambda: self.voice.speak(self.ui.lbl_question.text()))
        self.ui.btn_hint.clicked.connect(self.show_hint)
        self.ui.btn_restart.clicked.connect(self.restart_game)
        
        self.timer = QTimer()
        self.timer.timeout.connect(self.game_loop)
        self.timer.start(30)
        self.show()

    def game_loop(self):
        frame = self.camera.get_frame()
        if frame is None: return
        
        if self.game.is_active and not self.game.is_paused:
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            target = self.game.get_current_target()
            
            if self.detector.detect_color(hsv, target) > DETECT_THRESHOLD:
                self.handle_event(self.game.handle_correct(), success=True)
            else:
                colors = self.detector.get_detected_colors(hsv)
                for color, count in colors.items():
                    if color != target and count > WRONG_THRESHOLD:
                        msg, lost = self.game.handle_wrong()
                        self.handle_event(msg, success=False, round_lost=lost)
                        break

        self.ui.set_camera_image(self.camera.convert_to_pixmap(frame))

    def handle_event(self, msg, success=False, round_lost=False):
        """Olay olduğunda (Doğru/Yanlış) çalışır"""
        self.game.is_paused = True
        self.ui.update_hearts(self.game.lives)
        self.ui.update_status(msg, is_error=not success)
        self.voice.speak(msg, priority=True)
        
        # --- DÜZELTME BURADA YAPILDI ---
        # Eskiden sadece 'if success:' vardı. 
        # Artık tur kaybedilse de (round_lost) ilerleme çubuğu güncellenecek.
        if success or round_lost: 
            self.ui.update_score(self.game.score, self.game.current_index + 1)
        # -------------------------------
        
        if success or round_lost:
            delay = WAIT_TIME_CORRECT
            next_func = self.next_level
        else:
            delay = WAIT_TIME_WRONG
            next_func = self.resume_game_after_wrong

        QTimer.singleShot(delay, next_func)

    def toggle_game(self):
        if not self.game.is_active or self.game.game_over:
            self.game.start_game()
            self.ui.show_game_page() 
            self.ask_question()
        else:
            self.close()

    def restart_game(self):
        self.game.start_game()
        self.ui.show_game_page() 
        self.ask_question()

    def ask_question(self):
        self.game.is_paused = True
        self.ui.update_hearts(self.game.lives)
        
        # Emniyet kemeri: Yeni soruya başladığımızda çubuğun doğru yerde olduğundan emin olalım
        self.ui.progress_bar.setValue(self.game.current_index)
        
        target = self.game.get_current_target()
        msg = f"Bana {target} rengini gösterir misin?"
        
        self.ui.lbl_question.setText(msg)
        self.ui.lbl_status.setText("🎧 Hazırlan...") 
        self.voice.speak(msg, priority=True)
        
        QTimer.singleShot(10000, self.resume_game)

    def next_level(self):
        if self.game.next_level(): 
            self.ask_question()
        else: 
            self.finish_game()

    def finish_game(self):
        final_msg = f"🏆 Bitti! Skor: {self.game.score}"
        self.voice.speak("Oyun bitti, işte karnen!", priority=True)
        self.ui.show_report_page(self.game.results, self.game.score)

    def resume_game(self):
        self.game.is_paused = False
        self.ui.lbl_status.setText(f"🔍 {self.game.get_current_target()} aranıyor...")

    def resume_game_after_wrong(self):
        if self.game.is_active:
            self.game.is_paused = False
            self.ui.lbl_status.setText(f"🔍 Tekrar dene: {self.game.get_current_target()} aranıyor...")

    def show_hint(self):
        if self.game.is_active: 
            self.voice.speak(self.game.get_hint(), priority=True)
            
    def closeEvent(self, e):
        self.camera.release()
        self.voice.cleanup()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RenkDedektifiApp()
    sys.exit(app.exec())