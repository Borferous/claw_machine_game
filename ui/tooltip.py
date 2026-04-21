import pyxel

from utils import GAMEBOY_FONT, lerp


class ToolTip:
    def __init__(self):
        self.text = ""
        self.show = False
        self.position = [0, 0]
        self.offset_y = 0
        self.size = [0, 0]
    
    def set_tooltip(self, text, position : list):
        if self.text != text:
            self.offset_y = 10
        self.text = text
        self.show = True
        self.size[0] = GAMEBOY_FONT.text_width(text) + 8
        self.size[1] = 8 + 8
        self.position[0] = position[0] - self.size[0] // 2
        self.position[1] = position[1] - self.size[1] // 2
        
        
    def update(self):
        self.offset_y = lerp(self.offset_y, 0, 0.25)
        self.show = False
    
    def draw(self):
        if self.show:
            x, y = self.position
            w, h = self.size
            y += self.offset_y
            pyxel.rect(x, y, w, h, 0)
            pyxel.text(x + 4, y + 4, self.text, 7, GAMEBOY_FONT)