import pyxel

from constants import FPS

# Outline Offsets for text
OFFSETS = [
    (ox, oy)
    for ox in range(-2, 3)
    for oy in range(-2, 3)
    if not (ox == 0 and oy == 0)
]

GAMEBOY_FONT = pyxel.Font('assets/game_boy.ttf', 8) 

def rand_chance(c = 0.5):
    return pyxel.rndf(0, 1) <= c

def clamp(v, mi, mx):
    return min(max(v, mi), mx)

def lerp(a, b, t):
    return a + ( b - a ) * t

def every_sec(sec = 1):
    return pyxel.frame_count % int(sec * FPS) == 0

def after_sec(sec = 1):
    return pyxel.frame_count >= int(sec * FPS)

# I know this is useless, but python ternary operator is confusing af coming from a different language
def tern(cond, va, vb):
    return va if cond else vb

def draw_text(text : str, x : int, y : int, col : int = 7, centered : bool = True):
    if centered:
        x -= GAMEBOY_FONT.text_width(text) // 2
        y -= 8 // 2
    for ox, oy in OFFSETS:
        pyxel.text(x + ox, y + oy, text, 0, GAMEBOY_FONT)
    pyxel.text(x, y, text, col, GAMEBOY_FONT)

def draw_frame(sprite : list, position : list, size : list, frame_count : int = 2, anim_speed : float = 0.25, img = 0, colkey = 13, scale = 1.0):
    u, v = sprite
    x, y = position
    w, h = size
    fr = int(pyxel.frame_count * anim_speed) % frame_count
    pyxel.blt(x - w // 2, y - h // 2, img, u + (w * fr), v, w, h, colkey, scale=scale)
    
def sin_wave(speed, range):
    return pyxel.sin(pyxel.frame_count / speed) * range