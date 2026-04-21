from typing import TYPE_CHECKING, Callable
import pyxel
if TYPE_CHECKING: from game import Game
from go.text_image import TextImage
from utils import GAMEBOY_FONT, lerp

class Button():
    def __init__(self, game : "Game", key : list[str, any], label : str = "Click Me", position : list | None = None, callback : Callable = lambda e: print('Clicked!'), description : str = ""):
        
        if position is None:
            position = [pyxel.width // 2, pyxel.height // 2]
        
        self.description = description
        self.game = game
        self.text = label
        self.label = TextImage(label, position)
        self.position = position
        self.offset_y = 0
        self.size = GAMEBOY_FONT.text_width(label) + 8, 8 + 8
        self.pressed = False
        self.callback = callback
        self.key = key
        self.hover = False
        
    def set_position(self, x, y):
        self.position = [x, y]
        self.label.position = [x, y]
    
    def update(self):
        
        mx, my = pyxel.mouse_x, pyxel.mouse_y
        x, y = self.position
        w, h = self.size
        self.hover =  abs(mx - x) < w // 2 and abs(my - y) < h // 2
        
        if self.hover:
            self.label.color = 10
            self.label.text = f"- {self.text} -"
            x, y = self.position
            y += 16
            tooltip = f"{self.key[0]} - {self.description}"
            self.game.tooltip.set_tooltip(tooltip, (x, y))
        else:
            self.label.color = 7
            self.label.text = self.text
            
        self.offset_y = lerp(self.offset_y, 0, 0.5)
        
        if (self.hover and pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT)) or pyxel.btnp(self.key[1]):
            self.pressed = True
            self.offset_y = 5
        elif (self.pressed and pyxel.btnr(pyxel.MOUSE_BUTTON_LEFT)) or pyxel.btnr(self.key[1]):
            self.pressed = False
            self.callback(self)
        
    def draw(self):
        self.label.draw(0, self.offset_y)