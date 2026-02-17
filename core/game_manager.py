# core/game_manager.py
from core.config import QUESTION_LIST, HINTS, MAX_LIVES

class GameManager:
    def __init__(self):
        self.reset_game()

    def reset_game(self):
        self.is_active = False
        self.is_paused = False
        self.current_index = 0
        self.score = 0
        self.wrong_count = 0
        self.lives = MAX_LIVES
        self.game_over = False
        self.results = []  # <--- YENİ: Karne için sonuç listesi

    def start_game(self):
        self.reset_game()
        self.is_active = True

    def get_current_target(self):
        if self.current_index < len(QUESTION_LIST):
            return QUESTION_LIST[self.current_index]
        return None

    def get_hint(self):
        target = self.get_current_target()
        return HINTS.get(target, "Dikkatli bak!")

    def handle_correct(self):
        """Doğru cevap"""
        target = self.get_current_target()
        self.score += 1
        self.results.append((target, True)) # <--- YENİ: Karneye 'Doğru' notu düş
        return f"Harika! Doğru bildin, bu {target}."

    def handle_wrong(self):
        """Yanlış cevap"""
        self.lives -= 1
        is_round_lost = False
        
        if self.lives > 0:
            msg = f"Hayır, bu {self.get_current_target()} değil."
        else:
            # Hak bitti, bu turu kaybetti
            target = self.get_current_target()
            self.wrong_count += 1
            self.results.append((target, False)) # <--- YENİ: Karneye 'Yanlış' notu düş
            msg = "Hakkın bitti."
            is_round_lost = True
            
        return msg, is_round_lost

    def next_level(self):
        self.current_index += 1
        if self.current_index >= len(QUESTION_LIST):
            self.game_over = True
            self.is_active = False
            return False 
        
        self.lives = MAX_LIVES
        return True