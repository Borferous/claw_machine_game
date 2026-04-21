from classes.object_group import ObjectGroup
from ui.button import Button

class MenuOption:
    def __init__(self, options : list[Button] = [], position : list = [50, 50]):
        self.options = ObjectGroup(options)
        x, y = position
        for option in self.options:
            o : Button = option
            o.set_position(x, y)
            y += 16
        
    def update(self):
        self.options.update()
    
    def draw(self):
        self.options.draw()
        