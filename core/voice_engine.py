import threading
import os
import time
import pygame
from gtts import gTTS
import random

class VoiceEngine:
    def __init__(self):
        try:
            pygame.mixer.init()
        except:
            print("Pygame mixer başlatılamadı")
        self.is_processing = False
    
    def speak(self, text, priority=False):
        """Metni Türkçe sesle söyle"""
        def run():
            try:
                if self.is_processing and not priority:
                    return
                
                self.is_processing = True
                ts = int(time.time())
                rand = random.randint(1, 1000)
                filename = f"voice_{ts}_{rand}.mp3"
                
                # gTTS ile Türkçe ses oluştur
                tts = gTTS(text=text, lang='tr', slow=False)
                tts.save(filename)
                
                # Pygame ile oynat
                if pygame.mixer.get_init():
                    if pygame.mixer.music.get_busy():
                        pygame.mixer.music.stop()
                    
                    pygame.mixer.music.load(filename)
                    pygame.mixer.music.play()
                    
                    while pygame.mixer.music.get_busy():
                        time.sleep(0.1)
                    
                    pygame.mixer.music.unload()
                
                # Dosyayı sil
                try:
                    if os.path.exists(filename):
                        os.remove(filename)
                except:
                    pass
                
                self.is_processing = False
                
            except Exception as e:
                print(f"Ses Hatası: {e}")
                self.is_processing = False
        
        threading.Thread(target=run, daemon=True).start()
    
    def cleanup(self):
        """Temizlik yapılsın"""
        if pygame.mixer.get_init():
            pygame.mixer.quit()