import math
import pyxel

class Sprite:
    
    size = (16, 16)
    hitbox = (16, 16, 16)
    sprite = (0, 0)
    colkey = 13
    frame_count = 2
    anim_speed = 0.2
    
    def __init__(self):
        cx, cy = pyxel.width // 2, pyxel.height // 2
        self.position = [cx, cy, 0] # x, y, z
        self.velocity = [0, 0]
    
    def update(self):
        pass
    
    def move(self):
        self.position[0] += self.velocity[0]
        self.position[1] += self.velocity[1]
            
    def accelerate(self, ax = 0, ay = 0, mult = 1):
        self.velocity[0] += ax * mult
        self.velocity[1] += ay * mult
    
    def dampen(self, d = 0.8):
        self.velocity[0] *= d
        self.velocity[1] *= d
    
    
        
    def collision_2d(self, other : "Sprite"):
        sx, sy, _ = self.position
        ox, oy, _ = other.position
        sw, sh, _ = self.hitbox
        ow, oh, _ = other.hitbox
        return abs(sx - ox) < (sw + ow) // 2 and abs(sy - oy) < (sh + oh) // 2
    
    def within(self, others : list["Sprite"], radius : int = 100) -> list["Sprite"]:
        sx, sy, _ = self.position
        targets = []
        for other in others:
            if other == self: continue
            ox, oy, _ = other.position
            dist = math.sqrt((ox - sx) ** 2 + (oy - sy) ** 2)
            if dist <= radius:
                targets.append(other)
        return targets
                
    def draw_hitbox(self):
        x, y, z = self.position
        w, h, _ = self.hitbox
        pyxel.rectb(x - w // 2, y - h // 2 - z, w, h, 8)
    
    def draw(self):
        x, y, z = self.position
        w, h = self.size
        u, v = self.sprite
        ck = self.colkey
        fr = int(pyxel.frame_count * self.anim_speed) % self.frame_count
        pyxel.blt(x - w / 2, y - h - z, 0, u + (w * fr), v, w, h, ck)
        
    def draw_shadow(self):
        x, y, _ = self.position
        w, h = self.size
        sw, sh = w * 1.1, h * 0.9
        pyxel.elli(x - sw / 2, y - (sh // 2), sw, sh, 1)
        