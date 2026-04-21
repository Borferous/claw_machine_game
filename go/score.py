from typing import TYPE_CHECKING
import pyxel
if TYPE_CHECKING: from game import Game
from go.text_image import TextImage
from utils import lerp

class Token:
    def __init__(self, game : "Game"):
        self.game = game
        self.position = [pyxel.width // 2, 50]
        self.image = TextImage("0", self.position)
        self.token = 0
        self.token_display = 0
        self.conversion = 75
        self.high_token = 0
        self.total_token = 0
        
    def convert(self):
        score = self.game.score.score
        token_earned = score / self.conversion
        self.high_token = max(self.high_token, token_earned)
        self.change(token_earned)
        
    def update(self):
        self.token_display = lerp(self.token_display, self.token, 0.1)
        self.image.update()
        self.image.text = f"Token: {round(self.token_display, 2)}"    
        
    def change(self, amount = 0):
        self.image.scale = 1.10
        self.token = max(self.token + amount, 0)
        
        if amount > 0:
            self.total_token += amount
            self.image.flash_text(pyxel.COLOR_YELLOW)
        elif amount < 0:
            self.image.flash_text(pyxel.COLOR_RED)
        else:
            self.image.flash_text(pyxel.COLOR_WHITE)
    
    def draw(self):
        self.image.draw()

class Score:
    def __init__(self):
        self.position = [pyxel.width // 2, 25]
        self.image = TextImage("0", self.position)
        self.total_score = 0
        self.high_score = 0
        self.reset()
        
    def reset(self):
        self.score = 0
        self.score_display = 0
        
    def update(self):
        self.score_display = lerp(self.score_display, self.score, 0.1)
        self.image.update()
        self.image.text = f"Score: {round(self.score_display)}"    

    def change(self, amount = 0):
        self.image.scale = 1.10
        self.score = max(self.score + amount, 0)
        
        self.high_score = max(self.high_score, self.score)
        
        if amount > 0:
            self.total_score += amount
            self.image.flash_text(pyxel.COLOR_YELLOW)
        elif amount < 0:
            self.image.flash_text(pyxel.COLOR_RED)
        else:
            self.image.flash_text(pyxel.COLOR_WHITE)
    
    def draw(self):
        self.image.draw()

    
