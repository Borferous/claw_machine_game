
from typing import TYPE_CHECKING

import pyxel

from utils import lerp

if TYPE_CHECKING:
    from game import Game

class Vision:
    def __init__(self, game : "Game"):
        self.game = game
        self.position = self.game.claw.position.copy()
        self.vision_image = pyxel.Image(pyxel.width, pyxel.height)
        self.reset()
        
    def reset(self):
        self.opacity = 0
        self.is_visible = False
        self.radius = 75
        self.target_radius = 500
        self.blind_tick = 0
        
    def visible(self, is_visible : bool = False):
        self.is_visible = is_visible
        self.target_radius = 75 if self.is_visible else 500
        if is_visible:
            self.blind_tick = 60 * (5 * self.game.claw.negative_effect_percent)    
        
    def update(self):
        self.position = self.game.claw.position.copy()
        self.opacity = lerp(self.opacity, int(self.is_visible), 0.1)
        self.radius = lerp(self.radius, self.target_radius, 0.1)
        if self.is_visible and self.blind_tick > 0:
            self.blind_tick -= 1
            if self.blind_tick <= 0:
                self.visible(False)
        
    def draw(self):
        self.vision_image.cls(0)
        x, y, _ = self.position
        
        self.vision_image.dither(0.5)
        self.vision_image.circ(x, y - self.game.claw.claw_ceil // 2, self.radius, 7)
        self.vision_image.dither(0.75)
        self.vision_image.circ(x, y - self.game.claw.claw_ceil // 2, self.radius * 0.9, 7)
        self.vision_image.dither(1)
        self.vision_image.circ(x, y - self.game.claw.claw_ceil // 2, self.radius * 0.8, 7)
        
        pyxel.dither(self.opacity)
        pyxel.blt(0, 0, self.vision_image, 0, 0, pyxel.width, pyxel.height, 7)
        pyxel.dither(1)
        
        
    
    