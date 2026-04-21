from typing import TYPE_CHECKING
import pyxel
from utils import GAMEBOY_FONT, OFFSETS
if TYPE_CHECKING: from game import Game

class FloatText:
    def __init__(self, game : "Game", text : str, position : list, color: int):
        self.game = game
        self.text = text
        self.position = position.copy()
        self.position[0] += pyxel.rndi(-3, 3)
        self.position[1] += pyxel.rndi(-3, 3)
        self.y_vel = 5
        self.color = color
        self.life = 30
        
    def update(self):
        self.position[1] -= self.y_vel
        self.y_vel *= 0.9
        
        self.life -= 1
        if self.life <= 0: self.game.float_text.remove(self)
    
    def draw(self):
        x, y = self.position
        tw = GAMEBOY_FONT.text_width(self.text)
        
        for ox, oy in OFFSETS: pyxel.text(x - tw // 2 + ox, y + oy, self.text, 0, GAMEBOY_FONT)
        pyxel.text(x - tw // 2, y, self.text, self.color, GAMEBOY_FONT)
        