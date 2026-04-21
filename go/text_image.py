import pyxel

from utils import GAMEBOY_FONT, OFFSETS, lerp


class TextImage:
    def __init__(self, text : str, position : list):
        self.text = text
        self.image = pyxel.Image(150, 12)
        self.colkey = 13
        self.position = position.copy()
        
        self.scale = 1
        self.color = 7
        self.flash = 7
        self.flash_tick = 0
        
    def update(self):
        self.scale = lerp(self.scale, 1, 0.1)
        self.flash_tick -= 1
        
        
    def flash_text(self, col = 7):
        self.flash = col
        self.flash_tick = 15
    
    def draw(self, offset_x : int = 0, offset_y : int = 0):
        outline = 2
        self.image.cls(self.colkey)
        font = GAMEBOY_FONT
        x, y = self.position[0] + offset_x, self.position[1] + offset_y
        for ox, oy in OFFSETS: self.image.text(outline + ox, outline + oy, self.text, 0, font)
        self.image.text(outline, outline, self.text, self.color, font)
        if self.flash_tick > 0: self.image.text(outline, outline, self.text, self.flash, font)
        tw, th = font.text_width(self.text) + (outline * 2), 8 + (outline * 2)
        pyxel.blt(x - tw / 2, y - th / 2, self.image, 0, 0, tw, th, self.colkey, 0, self.scale)
