
import pyxel

from go.coin import Item
from go.float_text import FloatText





class BronzeCoin(Item):
    sprite = (0, 16)
    frame_count = 4
    collect_priority = 2
    particle_color = pyxel.COLOR_BROWN
    combo_value = 5
    description = "5 pts"
    def __init__(self, game):
        super().__init__(game, 5)
        
class SilverCoin(Item):
    sprite = (0, 32)
    frame_count = 4
    collect_priority = 2
    particle_color = pyxel.COLOR_LIGHT_BLUE
    combo_value = 8
    description = "10 pts"
    def __init__(self, game):
        super().__init__(game, 10)
        
class GoldCoin(Item):
    sprite = (0, 48)
    frame_count = 4
    collect_priority = 2
    combo_value = 10
    description = "20 pts"
    particle_color = pyxel.COLOR_YELLOW
    def __init__(self, game):
        super().__init__(game, 20)
        
class Diamond(Item):
    sprite = (0, 64)
    frame_count = 4
    particle_color = pyxel.COLOR_CYAN
    radius = 50
    collect_priority = 3
    combo_value = 13
    description = "x2 pts of nearby items"
    
    def __init__(self, game):
        super().__init__(game, 10)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        for coin in coins: coin.change_reward(5)
        
class Skull(Item):
    sprite = (64, 16)
    frame_count = 2
    particle_color = pyxel.COLOR_WHITE
    collect_priority = 1
    description = "-25 pts"
    def __init__(self, game):
        super().__init__(game, -25)
        
class RedSkull(Item):
    sprite = (64, 32)
    frame_count = 2
    collect_priority = 1
    particle_color = pyxel.COLOR_RED
    description = "-50 pts"
    def __init__(self, game):
        super().__init__(game, -50)

class Bomb(Item):
    sprite = (64, 48)
    frame_count = 2
    particle_color = pyxel.COLOR_RED
    radius = 40
    collect_priority = 1
    description = "Destroys items in its range rfc"
    
    def __init__(self, game):
        super().__init__(game, -25)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        for coin in coins:
            if self.spawning_tick <= 0:
                coin.life = 5
            
class Poo(Item):
    sprite = (64, 80)
    frame_count = 2
    particle_color = pyxel.COLOR_BROWN
    collect_priority = 1
    description = "Slows claw movement"
    
    def __init__(self, game):
        super().__init__(game, -25)
        
    def on_collect(self):
        self.game.claw.total_poops_collected += 1
        self.game.claw.slow_speed()
        x, y, _ = self.position
        self.game.float_text.append(FloatText(self.game, "Slowed", [x, y - 16], pyxel.COLOR_BROWN))
    
class Eye(Item):
    sprite = (64, 64)
    frame_count = 2
    particle_color = pyxel.COLOR_WHITE
    collect_priority = 1
    description = "Reduce vision"
    def __init__(self, game):
        super().__init__(game, -25)

    def on_collect(self):
        self.game.vision.visible(True)
        x, y, _ = self.position
        self.game.float_text.append(FloatText(self.game, "Blinded", [x, y - 16], pyxel.COLOR_DARK_BLUE))
        
class Magnet(Item):
    sprite = (64, 96)
    frame_count = 2
    particle_color = pyxel.COLOR_CYAN
    radius = 40
    collect_priority = 3
    combo_value = 3
    description = "Collects items in its range too"
    
    def __init__(self, game):
        super().__init__(game, 0)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        coins.sort(key=lambda e: e.collect_priority, reverse=True)
        for coin in coins: coin.collect()
        
class Rock(Item):
    sprite = (64, 112)
    radius = 40
    particle_color = pyxel.COLOR_NAVY
    collect_priority = 1
    combo_value = 3
    description = "Stun nearby items"
    
    def __init__(self, game):
        super().__init__(game, 0)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        for coin in coins:
            coin.stun()
            
class Chest(Item):
    sprite = (64, 128)
    frame_count = 2
    collect_priority = 2
    particle_color = pyxel.COLOR_YELLOW
    radius = 50
    combo_value = 15
    description = "x2 pts of nearby items"
    
    def __init__(self, game):
        super().__init__(game, 10)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        for coin in coins:
            coin.mult_reward(2)

class Mystery(Item):
    sprite = (0, 112)
    frame_count = 4
    particle_color = pyxel.COLOR_RED
    collect_priority = 2
    combo_value = 3
    description = "random pts"
    
    def __init__(self, game):
        super().__init__(game, pyxel.rndi(-10, 20))
        

class GiftBox(Item):
    sprite = (64, 176)
    frame_count = 2
    particle_color = pyxel.COLOR_WHITE
    collect_priority = 1
    combo_value = 3
    description = "spawns 3 items"
    
    def __init__(self, game):
        super().__init__(game, 0)
        
    def on_collect(self):
        for _ in range(3):
            new_coin : Item = self.game.spawn_items()    
            if new_coin is not None:
                new_coin.position[0] = self.position[0] + pyxel.rndi(-5, 5)
                new_coin.position[1] = self.position[1] + pyxel.rndi(-5, 5)
            
    
class Mimic(Item):
    sprite = (64, 144)
    frame_count = 2
    collect_priority = 1
    particle_color = pyxel.COLOR_YELLOW
    radius = 40
    description = "reduce pts value of nearby items"
    
    def __init__(self, game):
        super().__init__(game, -50)
        
    def on_collect(self):
        coins : list["Item"] = self.within(self.game.coins, self.radius)
        for coin in coins:
            coin.mult_reward(0.5)


class CoinTypes:
    useful = [
        BronzeCoin,
        SilverCoin,
        GoldCoin,
        Diamond,
        Chest
    ]
    harmful = [
        Skull,
        RedSkull,
        Bomb,
        Eye,
        Poo,
        Mimic
    ]
    neutral = [
        Magnet,
        Rock,
        Mystery,
        GiftBox,
    ]