from typing import TYPE_CHECKING
import pyxel
from classes.sprite import Sprite
from constants import FPS
from go.float_text import FloatText
from go.particle import ParticleBatch
from utils import draw_frame, tern
if TYPE_CHECKING: from game import Game

class Item(Sprite):
    
    size = (16, 16)
    sprite = (0, 16)
    frame_count = 2
    particle_color = 7
    radius = 0
    collect_priority = 0
    combo_value = 0
    description = ''
    
    def __init__(self, game : "Game", reward = 0):
        self.game = game
        sx, sy = pyxel.width // 2 + pyxel.rndi(-100, 100), pyxel.height // 2 + pyxel.rndi(-100, 100)
        super().__init__()
        self.position = [sx, sy, 0]
        self.vel_z = 3
        self.collected = False
        self.reward = reward
        self.life = 60 * 10
        self.tick = pyxel.rndi(0, FPS)
        self.stun_tick = 0
        self.spawning_tick = 30
        
    def on_collect(self):
        pass
    
    def stun(self):
        if self.spawning_tick <= 0:
            self.stun_tick = 60 * 3
        
    def collect(self):
        if not self.collected and self.spawning_tick <= 0:
            self.collected = True
            self.on_collect()
            total_reward = self.reward
            if self.reward > 0: total_reward *= self.game.combo.value
            self.game.score.change(total_reward)
            pos = [self.position[0], self.position[1]]
            col = tern(self.reward >= 0, 10, 8)
            if self.reward != 0: self.game.float_text.append(FloatText(self.game, str(total_reward), pos, col))
            self.game.particles.append(ParticleBatch(self.game, pos, 3, self.particle_color))
            self.game.combo.fill_combo_meter(self.combo_value)
            self.game.game_timer.add_time(pyxel.floor(self.game.combo.value / 2))
            
        
    def change_reward(self, amount = 0):
        if self.spawning_tick <= 0:
            self.reward += amount
            px, py, _ = self.position
            self.game.float_text.append(FloatText(self.game, str(amount), [px, py], pyxel.COLOR_GREEN))
    
    def mult_reward(self, mult = 1):
        if self.spawning_tick <= 0 and self.reward > 0:
            self.reward *= mult
            px, py, _ = self.position
            self.game.float_text.append(FloatText(self.game, f"x{str(mult)}", [px, py], pyxel.COLOR_GREEN))
        
    def draw_hitbox(self):
        super().draw_hitbox()
        x, y, _ = self.position
        pyxel.text(x - 8, y - 16, str(self.life), 8)
    
    def update(self):
        
        self.spawning_tick -= 1
        if self.spawning_tick > 0:
            return
        
        cx, cy, _ = self.position
        mx, my = pyxel.mouse_x, pyxel.mouse_y
        w, h, _ = self.hitbox
        hover = abs(cx - mx) < w // 2 and abs(cy - my) < h // 2
        if hover:
            self.game.tooltip.set_tooltip(self.description, (cx, cy + 16))
        
        self.position[2] += self.vel_z
        self.vel_z -= 0.5
        self.position[2] = max(self.position[2], 0)

        self.tick += 1
        if self.tick % 60 == 0:
            dir = pyxel.rndi(0, 360)
            spd = pyxel.rndf(0.25, 0.75)
            self.velocity[0] = pyxel.sin(dir) * spd
            self.velocity[1] = pyxel.cos(dir) * spd
            
        self.life -= 1
        
        if self.life <= 0:
            pos = [self.position[0], self.position[1]]
            self.game.particles.append(ParticleBatch(self.game, pos, 1, self.particle_color))
            
        if self.stun_tick > 0:
            self.stun_tick -= 1
        else:
            self.move()
        
        if self.collected or self.life <= 0:
            self.game.coins.remove(self)
            
    def draw(self):
        px, py, pz = self.position
        if self.spawning_tick > 0:
            draw_frame((0, 96), (px, py - self.size[1] // 2), (16, 16), 4, 0.9)
        else:
            super().draw()
            if self.stun_tick > 0: draw_frame((0, 80), (px, py - 4), (16, 16), 4)
        

