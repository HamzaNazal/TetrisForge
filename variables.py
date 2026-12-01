import pygame
pygame.mixer.init()

ORANGE = (240, 160, 0)
YELLOW = (240, 240, 0)
PURPLE = (160, 0, 240)
GREEN = (0, 240, 0)
RED = (240, 0, 0)
BLUE = (0, 0, 240)
CYAN = (0, 240, 240)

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

moveSFX = pygame.mixer.Sound("SFX/moveSFX.wav")
moveSFX.set_volume(0.2)

rotateSFX = pygame.mixer.Sound("SFX/rotateSFX.wav")
rotateSFX.set_volume(0.15)

hardDropSFX = pygame.mixer.Sound("SFX/hardDropSFX.wav")
hardDropSFX.set_volume(0.2)

lockSFX = pygame.mixer.Sound("SFX/lockSFX.wav")
lockSFX.set_volume(0.2)

interactSFX = pygame.mixer.Sound("SFX/InteractSFX.wav")
interactSFX.set_volume(0.5)

holdSFX = pygame.mixer.Sound("SFX/holdSFX.wav")
holdSFX.set_volume(0.4)

swapSFX = pygame.mixer.Sound("SFX/swapSFX.wav")
swapSFX.set_volume(0.4)

lineClearSFX = pygame.mixer.Sound("SFX/lineClearSFX.wav")
lineClearSFX.set_volume(0.7)

COLORS = [CYAN, YELLOW, PURPLE, GREEN, RED, BLUE, ORANGE]
SHAPES = [I_SHAPE, O_SHAPE, T_SHAPE, S_SHAPE, Z_SHAPE, J_SHAPE, L_SHAPE]
SOUNDS = [moveSFX, rotateSFX, hardDropSFX, lockSFX, interactSFX, holdSFX, swapSFX, lineClearSFX]