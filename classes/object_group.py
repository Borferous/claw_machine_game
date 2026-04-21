
from classes.sprite import Sprite


class ObjectGroup(list):
    def update(self):
        for o in reversed(self):
            o.update()
            
    def draw(self):
        for o in self:
            o.draw()

class SpriteGroup(ObjectGroup[Sprite]):
    def draw_hitbox(self):
        for s in self:
            s.draw_hitbox()
    
    def draw_shadow(self):
        for s in self:
            s.draw_shadow()
    