# Lose 500 points in a single run
# Get blinded in a total of 60 seconds
# Destroy 5 items at once with a bomb
# Lost 1000 points in total

from typing import TYPE_CHECKING, Callable

import pyxel

from utils import draw_frame
if TYPE_CHECKING: from game import Game


class AchivementManager:
    def __init__(self, game : "Game"):
        self.game = game
        self.achievements : list[Achievement] = []
        
        def total_points(e: Achievement): return e.game.score.total_score >= 10000
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(0, 32, 4),
            tooltip="Earn 10000 points total",
            condition=total_points,
        ))
        
        def total_tokens(e : Achievement): return e.game.token.total_token >= 1000
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(0, 48, 4),
            tooltip="Earn 1000 tokens total",
            condition=total_tokens
        ))
        
        def max_combo(e: Achievement): return e.game.combo.max_combo >= 10
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(48, 0, 1),
            tooltip="Reach 10x combo",
            condition=max_combo,
        ))
        
        def max_token(e: Achievement): return e.game.token.high_token >= 100
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(0, 48, 4),
            tooltip="Gain 100 tokens in a single run",
            condition=max_token
        ))
        
        def max_score(e: Achievement): return e.game.score.high_score >= 1000
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(0, 16, 4),
            tooltip="Earn 1000 coins in a single run",
            condition=max_score
        ))
        
        def total_poops(e: Achievement): return e.game.claw.total_poops_collected >= 67
        
        self.achievements.append(Achievement(
            self.game,
            sprite=(64, 80, 2),
            tooltip="Collect 67 poops",
            condition=total_poops
        ))
        
        a_len = len(self.achievements)
        spacing = 24
        px, py = (pyxel.width // 2) - (a_len * spacing) // 2, pyxel.height // 2
        for a in self.achievements:
            a.position = [px, py]
            px += spacing
        
    def update(self):
        for a in self.achievements: a.update()
    
    def draw(self):
        for a in self.achievements: a.draw()
    
class Achievement:
    
    lock_sprite = (0, 128, 2)
    size = (16, 16)
    
    def __init__(self, game : "Game", sprite : list, condition : Callable, tooltip : str):
        self.game = game
        self.sprite = sprite
        self.tooltip = tooltip
        self.condition = condition
        self.unlocked = False
        self.position = [0, 0]
    
    def update(self):
        
        x, y = self.position
        w, h = self.size
        mx, my = pyxel.mouse_x, pyxel.mouse_y
        
        hover = abs(x - mx) < w // 2 and abs(y - my) < h // 2
        
        if hover: self.game.tooltip.set_tooltip(self.tooltip, [x, y + 24])
        
        if not self.unlocked and self.condition(self):
            self.unlocked = True
    
    def draw(self):
        u, v, fr = self.sprite if self.unlocked else self.lock_sprite
    
        draw_frame((u, v), self.position, self.size, fr)