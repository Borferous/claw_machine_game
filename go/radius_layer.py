
from typing import TYPE_CHECKING
import pyxel

from go.coin import Item

if TYPE_CHECKING:
    from game import Game

class RadiusLayer:
    def __init__(self, game : "Game"):
        self.game = game
        self.image = pyxel.Image(pyxel.width, pyxel.height)
    
    def update(self):
        pass
    
    def draw(self):
        self.image.cls(0)
        
        cx, cy, _ = self.game.claw.position
        cr = self.game.claw.radius
        cc = self.game.claw.particle_color
        
        self.image.dither(1)
        for i in self.game.coins:
            item : Item = i
            r = item.radius
            if r <= 0 or item.spawning_tick > 0: continue
            x, y, _ = item.position
            c = item.particle_color
            self.image.circ(x, y, r + 2, c)
            
        self.image.circ(cx, cy, cr + 2, cc)
        
        self.image.dither(0.9)
        for i in self.game.coins:
            item : Item = i
            r = item.radius
            if r <= 0 or item.spawning_tick > 0: continue
            x, y, _ = item.position
            c = item.particle_color
            self.image.circ(x, y, r, 0)
        
        self.image.circ(cx, cy, cr, 0)
            
        pyxel.blt(0, 0, self.image, 0, 0, pyxel.width, pyxel.height, 0)
            
            
        
        