from typing import TYPE_CHECKING
import pyxel

from constants import FPS
if TYPE_CHECKING: from game import Game
from go.float_text import FloatText
from go.text_image import TextImage

class GameTimer:
    def __init__(self, game : "Game"):
        self.game = game
        self.position = [pyxel.width // 2, 45]
        self.image = TextImage("Time: 60", self.position)
        self.warn_time = 20
        self.start_time = 60
        self.reset()
    
    def reset(self):
        self.time_left = self.start_time
        self.tick = 0
        self.warned = False
    
    def add_time(self, amount = 1):
        self.time_left += amount
        if self.time_left > self.warn_time:
            self.warned = False
    
    def update(self):
        self.tick += 1
        self.image.update()
        if self.tick % FPS == 0:
            self.time_left -= 1
            self.image.scale = 1.10
            if self.time_left < self.warn_time:
                self.image.flash_text(pyxel.COLOR_RED)
            
            if self.time_left <= 0:
                self.game.token.convert()          
                self.game.scene_manager.set_scene("lose")
                
        self.image.text = f"Time: {self.time_left}"
        
        if self.time_left <= 20 and not self.warned:
            self.warned = True
            self.game.float_text.append(FloatText(self.game, f"{self.warn_time} sec remaining", [pyxel.width // 2, pyxel.height // 2], 8))
    
    def draw(self):
        self.image.draw()