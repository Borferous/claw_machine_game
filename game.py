import random
import pyxel
from classes.object_group import ObjectGroup, SpriteGroup
from go.achievements import AchivementManager
from go.claw import Claw
from go.coin_types import BronzeCoin, CoinTypes
from go.combo import Combo
from go.game_timer import GameTimer
from go.radius_layer import RadiusLayer
from go.score import Score, Token
from go.text_image import TextImage
from go.upgrades import UpgradeManager
from go.vision import Vision
from scene_manager import SceneManager
from ui.button import Button
from ui.menu_option import MenuOption
from ui.tooltip import ToolTip
from utils import draw_frame, draw_text, every_sec, rand_chance

class Scenes:
    Game = 'game'
    Upgrades = 'upgrades'
    Achievements = 'achievements'
    Menu = 'menu'
    Settings = 'settings'
    Lose = 'lose'

class Game:
    def __init__(self):
        self.scene_manager = SceneManager(self)
        
        self.tooltip = ToolTip()
        self.token = Token(self)
        
        # Game Scene
        self.debug = False
        self.claw = Claw(self)
        self.coins = SpriteGroup()
        self.score = Score()
        self.game_timer = GameTimer(self)
        self.combo = Combo()
        self.vision = Vision(self)
        self.float_text = ObjectGroup()
        self.particles = ObjectGroup()
        self.radius_layer = RadiusLayer(self)
        self.upgrade_manager = UpgradeManager(self)
        
        self.game_entt_group = SpriteGroup([
            self.coins,
            self.claw,
        ])
        
        self.update_group = ObjectGroup([
            self.particles,
            self.vision,
            self.float_text,
            self.score,
            self.game_timer,
            self.combo,
        ])
        
        # Menu Scene
        
        self.menu_ui = MenuOption([
            Button(
                self,
                label = "New Game",
                callback=  lambda e: self.scene_manager.set_scene(Scenes.Upgrades),
                description="Create New Game",
                key=["Space",pyxel.KEY_SPACE]
            ),
            Button(
                self,
                label = "Achievements",
                callback=lambda e: self.scene_manager.set_scene(Scenes.Achievements),
                description="An excuse to make the game slightly replayable",
                key=["A", pyxel.KEY_A]
            ),
            Button(
                self,
                label="Settings",
                callback=lambda e: self.scene_manager.set_scene(Scenes.Settings),
                description="Set some things",
                key=["S", pyxel.KEY_S]
            )
        ], [pyxel.width // 2, pyxel.height // 2])
        
        
        def go_home(e):
            if self.scene_manager.scene == Scenes.Game:
                self.token.convert()          
                self.scene_manager.set_scene(Scenes.Lose)
            else:
                self.scene_manager.set_scene(Scenes.Menu)
        
        self.home = Button(
            self,
            label="Home",
            position=[75, 20],
            callback= go_home,
            description="Back to Menu",
            key=["H", pyxel.KEY_H]
        )
        
        self.start_game = Button(
            self,
            label="Start Game",
            position=[pyxel.width // 2, pyxel.height // 2 + 50],
            callback=lambda e: self.scene_manager.set_scene(Scenes.Game),
            description="Starts The Game",
            key=['SPACE', pyxel.KEY_SPACE]
        )
        
        self.play_again = Button(
            self,
            label="Play Again?",
            position=[pyxel.width // 2, pyxel.height // 2 + 50],
            callback=lambda e: self.scene_manager.set_scene(Scenes.Upgrades),
            description="Starts Another Game",
            key=['SPACE', pyxel.KEY_SPACE]
        )
        
        self.scene_manager.set_scene(Scenes.Menu, False)
        
        self.screen_mode = 0
        self.full_screen = False
        
        def change_screen_mode(e):
            self.screen_mode = (self.screen_mode + 1) % 3
            pyxel.screen_mode(self.screen_mode)
            
        def change_screen_size(e):
            self.full_screen = not self.full_screen
            pyxel.fullscreen(self.full_screen)
        
        self.settings_menu = MenuOption([
            Button(
                self,
                label="Change Screen Mode",
                callback=change_screen_mode,
                key=['S', pyxel.KEY_S],
                description="Toggle screen modes"
            ),
            Button(
                self,
                label="Fullscreen",
                callback=change_screen_size,
                key=['F', pyxel.KEY_F],
                description="Toggle fullscreen mode"
            ),
        ], position=[pyxel.width // 2, pyxel.height // 2])
        
        
        self.achievement_manager = AchivementManager(self)
        
        self.title_image = TextImage('Claw Machine Game', [pyxel.width // 2, pyxel.height // 2 - 50])
        
    def init(self):
        
        self.float_text.clear()
        self.particles.clear()
        
        if self.scene_manager.scene == Scenes.Game:
            self.claw.reset()
            self.score.reset()
            self.game_timer.reset()
            self.combo.reset()
            self.vision.reset()
            self.coins.clear()
            
        elif self.scene_manager.scene == Scenes.Upgrades:
            
            pass
        
        elif self.scene_manager.scene == Scenes.Lose:

            pass
            
        elif self.scene_manager.scene == Scenes.Menu:
            pass
        elif self.scene_manager.scene == Scenes.Settings:
            pass
        
    def update(self):
        
        self.scene_manager.update()
        self.tooltip.update()
        
        if not self.scene_manager.scene == Scenes.Menu:
            self.home.update()
        
        if self.scene_manager.scene == Scenes.Game:
            self.game_entt_group.update()
            self.update_group.update()
            if every_sec(2):
                for _ in range(pyxel.rndi(3, 5)): self.spawn_items()
            if pyxel.btnp(pyxel.KEY_P) and pyxel.btnp(pyxel.KEY_O): self.debug = not self.debug
            
            
        elif self.scene_manager.scene == Scenes.Upgrades:
            self.token.update()
            self.start_game.update()
            self.upgrade_manager.update()
        
        elif self.scene_manager.scene == Scenes.Lose:
            self.score.update()
            self.token.update()
            self.play_again.update()
        
        elif self.scene_manager.scene == Scenes.Menu:
            self.menu_ui.update()
        
        elif self.scene_manager.scene == Scenes.Settings:
            self.settings_menu.update()
            
        elif self.scene_manager.scene == Scenes.Achievements:
            self.achievement_manager.update()
        
                    
    def draw(self):
        
        if not self.scene_manager.scene == Scenes.Menu:
            self.home.draw()
        
        if self.scene_manager.scene == Scenes.Game:
            self.radius_layer.draw()
            self.game_entt_group.draw_shadow()
            self.game_entt_group.draw()
            self.update_group.draw()
            if self.debug: self.game_entt_group.draw_hitbox()
        
        elif self.scene_manager.scene == Scenes.Upgrades:
            self.token.draw()
            self.start_game.draw()
            self.upgrade_manager.draw()
            
        elif self.scene_manager.scene == Scenes.Lose:
            self.score.draw()
            self.token.draw()
            self.play_again.draw()
            
        elif self.scene_manager.scene == Scenes.Menu:
            self.title_image.draw()
            self.menu_ui.draw()
            
        elif self.scene_manager.scene == Scenes.Settings:
            self.settings_menu.draw()
            
        elif self.scene_manager.scene == Scenes.Achievements:
            self.achievement_manager.draw()
        
        self.tooltip.draw()
        self.scene_manager.draw()
        
    def spawn_items(self):
        if len(self.coins) < 30:
            selected_coin = BronzeCoin
            if rand_chance(0.5): selected_coin = random.choice(CoinTypes.useful)
            elif rand_chance(0.25): selected_coin = random.choice(CoinTypes.neutral)
            else: selected_coin = random.choice(CoinTypes.harmful)
            new_coin = selected_coin(self)
            self.coins.append(new_coin)
            return new_coin
        
def draw_item_desc(sprite : list, position : list, size : list, frame_count : int, description: str):
    draw_frame(sprite, position, size, frame_count)
    draw_text(description, position[0], position[1] + size[1])
