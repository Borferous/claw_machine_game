import pyxel
from go.text_image import TextImage

class Combo:
    def __init__(self):
        self.position = [pyxel.width // 2, 75]
        self.size = [100, 4]
        x, y = self.position
        self.image = TextImage('x1', [x + self.size[0] // 2 + 16 , y - self.size[1] // 2])
        self.decay_speed = 10
        self.max_combo = 0
        self.reset()
        
    def reset(self):
        self.value = 1
        self.combo_bar = [0, 100]
           
    def fill_combo_meter(self, amount):
        self.combo_bar[0] += amount
        if self.combo_bar[0] > self.combo_bar[1]:
            self.combo_bar[0] = 10
            self.value += 1
            self.image.text = f"x{self.value}"
            self.max_combo = max(self.value, self.max_combo)
        
    def reduce_combo_meter(self, amount = 1):
        if self.value >= 1 and self.combo_bar[0] > 0:
            self.combo_bar[0] -= amount
        if self.value > 1 and self.combo_bar[0] <= 0:
            self.combo_bar[0] = self.combo_bar[1]
            self.value -= 1
            self.image.text = f"x{self.value}"
            
    
    def update(self):
        if pyxel.frame_count % self.decay_speed == 0:
            self.reduce_combo_meter(1)
    
    def draw(self):
        self.image.draw()
        draw_bar(self.combo_bar, self.position, self.size)
        
def draw_bar(bar : list, position : list, size : list):
    value, max_value = bar
    x, y = position
    w, h = size
    
    x -= w // 2
    y -= h // 2
    
    dv = (value / max_value) * w
    pyxel.rect(x - 2, y - 2, w + 4, h + 4, 0)
    pyxel.rect(x, y , w, h, 8)
    pyxel.rect(x, y, dv, h , 7)
    