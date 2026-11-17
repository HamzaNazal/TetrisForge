import pygame
import random
import copy
from shapes import COLORS, SHAPES

pygame.init()

screen = pygame.display.set_mode((400, 800))
pygame.display.set_caption("Game")
block_size = 40

block_x = 0
block_y = 0

blockSpeed = 1 # Number of blocks to move down each time

grid = [[0 for _ in range(10)] for _ in range(20)]

rotation_index = 0
random_pos_list = random.randrange(0, len(SHAPES))
block_color = COLORS[random_pos_list]
current_positions = copy.deepcopy(SHAPES[random_pos_list][0])

future_positions = [[pos[0], pos[1] + 1] for pos in current_positions]

running = True
freeze = False

drop_delay = 500
last_drop_time = pygame.time.get_ticks()

move_delay = 80
last_move_time = pygame.time.get_ticks()

offset_x = 0
offset_y = 0

def MovingSystem():
    global last_move_time, offset_x
    current_move_time = pygame.time.get_ticks()
    if freeze == False:
        if current_move_time - last_move_time >= move_delay:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_d]:
                if all(pos[0] < 9 and grid[pos[1]][pos[0] + 1] == 0 for pos in current_positions):
                    for pos in current_positions:
                        pos[0] += 1
                    offset_x += 1
            elif keys[pygame.K_a]:
                if all(pos[0] > 0 and grid[pos[1]][pos[0] - 1] == 0 for pos in current_positions):
                    for pos in current_positions:
                        pos[0] -= 1
                    offset_x -= 1

            last_move_time = current_move_time

def FallingSystem():
    global last_drop_time, offset_y
    current_drop_time = pygame.time.get_ticks()

    if current_drop_time - last_drop_time >= drop_delay:

        last_drop_time = current_drop_time

        if all(pos[1] < 19 and grid[pos[1] + 1][pos[0]] == 0 for pos in current_positions):
            for pos in current_positions:
                pos[1] += 1
            offset_y += 1
        else:
            for pos in current_positions:
                grid[pos[1]][pos[0]] = block_color
            return True

    return False


def DrawBlock(x, y, size, color):
    padding = 1
    rect = pygame.Rect(x , y, size , size)
    pygame.draw.rect(screen, color, rect)


def DisplayGrid():
    for y in range(len(grid)):
        print(grid[y])

def DrawLocked():
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != 0:
                DrawBlock(x * block_size, y * block_size, block_size, grid[y][x])

def CheckLines():
    for y in range(len(grid)):
        if all(grid[y][x] != 0 for x in range(len(grid[y]))):
            del grid[y]
            grid.insert(0, [0 for _ in range(10)])

def RotatePiece():
    global rotation_index, current_positions

    if rotation_index >= len(SHAPES[random_pos_list]):
        next_rotation = 1
    else:
        next_rotation = rotation_index + 1

    base_shape = SHAPES[random_pos_list][next_rotation - 1]
    new_positions = [[pos[0] + offset_x, pos[1] + offset_y] for pos in base_shape]

    if all(0 <= pos[0] <= 9 and 0 <= pos[1] <= 19 and grid[pos[1]][pos[0]] == 0 for pos in new_positions):
        rotation_index = next_rotation
        current_positions = new_positions


        

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                RotatePiece()

    future_positions = [[pos[0], pos[1] + 1] for pos in current_positions]

    screen.fill((0, 0, 0))

    for pos in current_positions:
        block_x = pos[0] * block_size
        block_y = pos[1] * block_size
        DrawBlock(block_x, block_y, block_size, block_color)

    keys = pygame.key.get_pressed()

    freeze = FallingSystem()

    MovingSystem()
    CheckLines()
    DrawLocked()

    print("Rotation index:",rotation_index)

    if keys[pygame.K_w]:
        block_speed = 20
    else:
        block_speed = 1

    drop_delay = 500 // block_speed  # Adjust drop delay based on speed

    if freeze:
        offset_x = 0
        offset_y = 0

        random_pos_list = random.randrange(0, len(SHAPES))
        rotation_index = 0

        current_positions = copy.deepcopy(SHAPES[random_pos_list][0])
        block_color = COLORS[random_pos_list]
        freeze = False

    pygame.display.flip()  # Update the display

pygame.quit()
