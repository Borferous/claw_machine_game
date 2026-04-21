from typing import TYPE_CHECKING
import pyxel
if TYPE_CHECKING: from game import Game
from utils import lerp

class SceneManager:
    def __init__(self, game : "Game"):
        self.game = game
        self.transition = pyxel.Image(pyxel.width, pyxel.height)
        self.opacity = 0
        self.radius = (pyxel.width + pyxel.height) // 2
        self.state = 'done'
        self.transition_tick = 0
        self.transition_speed = 0.25
        self.scene = ''
        self.new_scene = ''
    
    def set_scene(self, new_scene : str, transition : bool = True):
        if transition:
            self.new_scene = new_scene
            self.state = 'in'
            self.transition_tick = 30
        else:
            self.scene = new_scene
            self.game.init()
            
    
    def update(self):
        if self.state == "in":
            self.radius = lerp(self.radius, 0, self.transition_speed)
            self.opacity = lerp(self.opacity, 1, self.transition_speed)
            self.transition_tick -= 1
            if self.transition_tick <= 0:
                self.state = 'out'
                self.scene = self.new_scene
                self.game.init()
                self.transition_tick = 30
        elif self.state == 'out':
            self.radius = lerp(self.radius, (pyxel.width + pyxel.height) // 2, self.transition_speed / 2)
            self.opacity = lerp(self.opacity, 0, self.transition_speed / 2)
            self.transition_tick -= 1
            if self.transition_tick <= 0:
                self.state = 'done'
            
    def draw(self):
        if self.state != 'done':
            self.transition.cls(0)
            self.transition.circ(pyxel.width // 2, pyxel.height // 2, self.radius, 1)
            if self.radius < 1:
                pyxel.rect(0, 0, pyxel.width, pyxel.height, 0)
            else:
                pyxel.dither(self.opacity)
                pyxel.blt(0, 0, self.transition, 0, 0, pyxel.width, pyxel.height, 1)
                pyxel.dither(1)