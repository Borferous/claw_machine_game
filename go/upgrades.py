from typing import TYPE_CHECKING, Callable

import pyxel

from constants import FPS
from go.text_image import TextImage
from utils import draw_frame

if TYPE_CHECKING: from game import Game

class UpgradeManager:
    def __init__(self, game : "Game"):
        self.game = game
        
        cx, cy = pyxel.width // 2, pyxel.height // 2 - 25
        
        def move_speed_increase(self : Upgrade):
            self.game.claw.speed += 0.5
            
        
        def time_increase(self: Upgrade):
            self.game.game_timer.start_time += 5
            
        def token_discount(self: Upgrade):
            self.game.token.conversion -= 5
        
        def negative_effect_decrease(self: Upgrade):
            self.game.claw.negative_effect_percent = round(self.game.claw.negative_effect_percent - 0.1, 1)
            
        def decay_speed_decrese(self: Upgrade):
            self.game.combo.decay_speed += 2
            
        
            
        
        self.upgrades : list[Upgrade] = [
            Upgrade(
                self.game,
                position=[cx - 100, cy],
                key=['1', pyxel.KEY_1],
                tooltip="Increase Claw Move speed",
                sprite=(0, 0, 2),
                on_upgrade=move_speed_increase,
                inital_cost=10,
                cost_mult=1.30
                
            ),
            Upgrade(
                self.game,
                position=[cx - 50, cy],
                key=['2', pyxel.KEY_2],
                tooltip="Increase Total Time",  
                sprite=(64, 160, 2),
                on_upgrade=time_increase,
                inital_cost=10,
                cost_mult=1.20
            ),
            Upgrade(
                self.game,
                position=[cx, cy],
                key=['3', pyxel.KEY_3],
                tooltip="Token Discount",
                sprite=(0, 48, 4),
                on_upgrade=token_discount,
                inital_cost=5,
                cost_mult=1.75
            ),
            Upgrade(
                self.game,
                position=[cx + 50, cy],
                key=['4', pyxel.KEY_4],
                tooltip="Reduce Negative Effects",
                sprite=(64, 80, 2),
                on_upgrade=negative_effect_decrease,
                inital_cost=20,
                cost_mult=1.25
            ),
            Upgrade(
                self.game,
                position=[cx + 100, cy],
                key=['5', pyxel.KEY_5],
                tooltip="Reduce Combo Decay Speed",  
                sprite=(48, 0, 1),
                on_upgrade=decay_speed_decrese,
                inital_cost=20,
                cost_mult=1.75
            ),
            
        ]
        pass
    
    def update(self):
        for u in self.upgrades:
            u.update()
    
    def draw(self):
        for u in self.upgrades:
            u.draw()
    
class Upgrade:
    
    level_sprites = [
        (96, 16),
        (96, 24),
        (96, 32),
        (96, 40),
        (96, 48),
        (96, 56),
    ]
    
    size = (32, 8)
    max_level = 5
    hitbox = [40, 80]
    
    def __init__(self, game : "Game", position : list, key : list[str, any], sprite : list = (0, 0), tooltip: str = 'Hello', on_upgrade : Callable = lambda e: print(), inital_cost: float = 10, cost_mult: float = 1.10):
        self.game = game
        self.tooltip = tooltip
        self.sprite = sprite
        self.key = key
        self.level = 0
        self.cost = inital_cost
        self.cost_mult = cost_mult
        self.position = position.copy()
        self.level_image = TextImage("Lvl 0",[self.position[0], self.position[1] + 15])
        self.cost_image = TextImage(f"-{self.cost}", [self.position[0], self.position[1] + 30])
        self.on_upgrade = on_upgrade
        
    
    def upgrade(self):
        if self.game.token.token >= self.cost and self.level < self.max_level:
            self.game.token.change(-self.cost)
            self.level += 1
            self.cost = pyxel.floor(self.cost * self.cost_mult)
            self.level_image.text = f"Lvl {self.level}"
            self.cost_image.text = f"-{self.cost}"
            self.on_upgrade(self)
    
    def update(self):
        
        x, y = self.position
        w, h = self.hitbox
        mx, my = pyxel.mouse_x, pyxel.mouse_y
        
        pressed = pyxel.btnp(self.key[1])
        hover = abs(x - mx) < w / 2 and abs(y - my) < h / 2
        clicked = pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) and hover
        
        if hover:
            x, y = self.position[0], self.position[1] + 48
            self.game.tooltip.set_tooltip(self.tooltip, (x, y))
        
        if pressed or clicked:
            self.upgrade()
    
    def draw(self):
        x, y = self.position
        w, h = self.size
        u, v = self.level_sprites[self.level]
        ix, iy = self.position[0], self.position[1] - 16
        iu, iv, ifr = self.sprite
        draw_frame((iu, iv), (ix, iy), (16, 16), ifr)
        pyxel.blt(x - w // 2, y - h // 2 , 0, u, v, w, h, 13)
        pyxel.blt(x - w // 2, y - h // 2 , 0, u, v, w, h, 13)
        self.level_image.draw()
        self.cost_image.draw()
        
        