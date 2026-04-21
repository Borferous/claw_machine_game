import os
import sys
import pyxel

from constants import FPS
from game import Game

w, h = 720, 360
scale = 1

class App:
    def __init__(self):
        pyxel.init(w * scale, h * scale, title="Claw Machine Game", fps = FPS, display_scale=1)
        pyxel.load("assets/res.pyxres")
        pyxel.mouse(True)
        # pyxel.screen_mode(1)
        # pyxel.fullscreen(True)
        self.game = Game()
        pyxel.run(self.update, self.draw)
    
    def update(self):
        self.game.update()
        
    def draw(self):
        pyxel.cls(5)
        self.game.draw()
        
App()