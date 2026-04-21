from typing import TYPE_CHECKING
import pyxel

from classes.sprite import Sprite
from go.coin import Item
from utils import clamp

if TYPE_CHECKING:
    from game import Game

class Claw(Sprite):
    size = (16, 16)
    particle_color = pyxel.COLOR_WHITE
    def __init__(self, game : "Game"):
        self.game = game
        self.claw_ceil = 75
        self.total_poops_collected = 0
        super().__init__()
        self.speed = 5
        self.negative_effect_percent = 1
        self.reset()
        
    def reset(self):
        self.position = [pyxel.width // 2, pyxel.height // 2, self.claw_ceil]
        self.grabbing = False
        self.slow_tick = 0
        self.radius = 16
        
    def slow_speed(self):
        self.slow_tick = 60 * (2 * self.negative_effect_percent)
    
    def update(self):
        
        left = pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_A)
        right = pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D)
        up = pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_W)
        down = pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S)
        
        move_x, move_y = right - left, down - up
        
        speed = self.speed
        if self.slow_tick > 0:
            self.slow_tick -= 1
            speed = self.speed * 0.25
        
        self.accelerate(move_x, move_y, speed / 10)
        self.move()
        self.dampen(0.9)
            
        if self.grabbing:
            self.position[2] -= speed
            if self.position[2] <= 0:
                self.grabbing = False
                coins : list["Item"] = self.within(self.game.coins, self.radius)
                coins.sort(key=lambda e: e.collect_priority, reverse=True)
                for c in coins:
                    c.collect()
        else:
            self.position[2] += speed
            if pyxel.btnp(pyxel.KEY_SPACE) and self.position[2] >= self.claw_ceil:
                self.grabbing = True
                
            
        self.position[0] = clamp(self.position[0], self.size[0] / 2, pyxel.width - self.size[0] / 2)
        self.position[1] = clamp(self.position[1], self.size[1] / 2 + self.claw_ceil, pyxel.height - self.size[1] / 2)
        self.position[2] = clamp(self.position[2], 0, self.claw_ceil)
        
    def draw(self):
        x, y, z = self.position
        w, h = self.size
        # pyxel.line(x, 0, x, y - h / 2 - z, 7)
        
        pyxel.rect(x - 3, 0, 6, y - h / 2 - z, 0)
        pyxel.rect(x - 1, 0, 2, y - h / 2 - z, 7)
        
        super().draw()
        
        
        
        