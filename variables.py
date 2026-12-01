## All sound effects are produced by me without any audio processing, except the music that's in program.py

import pygame
pygame.mixer.init()

import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# All of the colors
ORANGE = (240, 160, 0)
YELLOW = (240, 240, 0)
PURPLE = (160, 0, 240)
GREEN = (0, 240, 0)
RED = (240, 0, 0)
BLUE = (0, 0, 240)
CYAN = (0, 240, 240)

# The kicks
JLSTZ_KICKS = {
    0: [(0, 0), (-1, 0), (-1, -1), (0, 2), (-1, 2)],
    1: [(0, 0), (1, 0), (1, 1), (0, -2), (1, -2)],
    2: [(0, 0), (1, 0), (1, -1), (0, 2), (1, 2)],
    3: [(0, 0), (-1, 0), (-1, 1), (0, -2), (-1, -2)]
}

I_KICKS = {
    0: [(0, 0), (-2, 0), (1, 0), (-2, 1), (1, -2)],
    1: [(0, 0), (-1, 0), (2, 0), (-1, -2), (2, 1)],
    2: [(0, 0), (2, 0), (-1, 0), (2, -1), (-1, 2)],
    3: [(0, 0), (1, 0), (-2, 0), (1, 2), (-2, -1)]
}

# The shapes of the blocks
I_SHAPE = [
    [[5, 0], [5, 1], [5, 2], [5, 3]],
    [[4, 1], [5, 1], [6, 1], [7, 1]],
    [[6, 0], [6, 1], [6, 2], [6, 3]],
    [[4, 2], [5, 2], [6, 2], [7, 2]]
]

O_SHAPE = [
    [[4, 0], [5, 0], [4, 1], [5, 1]]
]

T_SHAPE = [
    [[4, 1], [5, 1], [6, 1], [5, 0]],
    [[5, 0], [5, 1], [6, 1], [5, 2]],
    [[4, 1], [5, 1], [6, 1], [5, 2]],
    [[5, 0], [5, 1], [4, 1], [5, 2]]
]

S_SHAPE = [
    [[4, 1], [5, 1], [5, 0], [6, 0]],
    [[5, 0], [5, 1], [6, 1], [6, 2]],
    [[4, 2], [5, 2], [5, 1], [6, 1]],
    [[4, 0], [4, 1], [5, 1], [5, 2]]
]

Z_SHAPE = [
    [[4, 0], [5, 0], [5, 1], [6, 1]],
    [[6, 0], [6, 1], [5, 1], [5, 2]],
    [[4, 1], [5, 1], [5, 2], [6, 2]],
    [[5, 0], [5, 1], [4, 1], [4, 2]]
]

J_SHAPE = [
    [[4, 0], [4, 1], [5, 1], [6, 1]],
    [[5, 0], [6, 0], [5, 1], [5, 2]],
    [[4, 1], [5, 1], [6, 1], [6, 2]],
    [[5, 0], [5, 1], [5, 2], [4, 2]]
]

L_SHAPE = [
    [[6, 0], [4, 1], [5, 1], [6, 1]],
    [[5, 0], [5, 1], [5, 2], [6, 2]],
    [[4, 1], [5, 1], [6, 1], [4, 2]],
    [[4, 0], [5, 0], [5, 1], [5, 2]]
]

# All of the sound effects
moveSFX = pygame.mixer.Sound(resource_path("SFX/moveSFX.wav"))
moveSFX.set_volume(0.2)

rotateSFX = pygame.mixer.Sound(resource_path("SFX/rotateSFX.wav"))
rotateSFX.set_volume(0.15)

hardDropSFX = pygame.mixer.Sound(resource_path("SFX/hardDropSFX.wav"))
hardDropSFX.set_volume(0.2)

lockSFX = pygame.mixer.Sound(resource_path("SFX/lockSFX.wav"))
lockSFX.set_volume(0.2)

interactSFX = pygame.mixer.Sound(resource_path("SFX/InteractSFX.wav"))
interactSFX.set_volume(0.5)

holdSFX = pygame.mixer.Sound(resource_path("SFX/holdSFX.wav"))
holdSFX.set_volume(0.4)

swapSFX = pygame.mixer.Sound(resource_path("SFX/swapSFX.wav"))
swapSFX.set_volume(0.4)

lineClearSFX = pygame.mixer.Sound(resource_path("SFX/lineClearSFX.wav"))
lineClearSFX.set_volume(0.7)

COLORS = [CYAN, YELLOW, PURPLE, GREEN, RED, BLUE, ORANGE]
SHAPES = [I_SHAPE, O_SHAPE, T_SHAPE, S_SHAPE, Z_SHAPE, J_SHAPE, L_SHAPE]
SOUNDS = [moveSFX, rotateSFX, hardDropSFX, lockSFX, interactSFX, holdSFX, swapSFX, lineClearSFX]