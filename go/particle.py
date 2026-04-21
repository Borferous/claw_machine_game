from typing import TYPE_CHECKING
import pyxel
if TYPE_CHECKING: from game import Game

class Particle:
    def __init__(self, position: list, velocity: list):
        self.position = position
        self.velocity = velocity

class ParticleBatch:
    
    size = (16, 16)
    sprite = (32, 0)
    
    def __init__(self, game : "Game", position : list, amount : int = 1, color : int = 7):
        self.game = game
        self.particle_batch : list[Particle] = []
        self.color = color
        self.life = 60 * 3
        
        x, y = position.copy()
        for i in range(amount):
            nx, ny = x + pyxel.rndi(-2, 2), y + pyxel.rndi(-2, 2)
            vx, vy = pyxel.rndi(-2, 2), pyxel.rndi(-3, 3)
            self.particle_batch.append(Particle(
                position = [nx, ny],
                velocity = [vx, vy],
            ))
    
    def update(self):
        self.life -= 1
        if self.life <= 0: self.game.particles.remove(self)
        
        for particle in self.particle_batch:
            pos = particle.position
            vel = particle.velocity
            vel[1] += 0.25
            pos[0] += vel[0]
            pos[1] += vel[1]
    
    def draw(self):
        w, h = self.size
        u, v = self.sprite
        pyxel.pal(7, self.color)
        for particle in self.particle_batch:
            x, y = particle.position
            pyxel.blt(x - w // 2, y - h // 2, 0, u, v, w, h, 13)
        pyxel.pal()