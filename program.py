import pygame
import random

pygame.init()

colors = [(0, 255, 255), (255, 255, 0), (128, 0, 128), (0, 255, 0), (255, 0, 0), (0, 0, 255), (255, 165, 0)]

screen = pygame.display.set_mode((400, 800))
pygame.display.set_caption("Game")
block_size = 40
block_color = colors[random.randint(0, len(colors) - 1)]

block_x = 0
block_y = 0

blockSpeed = 1 # Number of blocks to move down each time

grid = [[0 for _ in range(10)] for _ in range(20)]

current_pos = [4, 0]
future_pos = [4, 1]

running = True
freeze = False

drop_delay = 500
last_drop_time = pygame.time.get_ticks()

move_delay = 80
last_move_time = pygame.time.get_ticks()

def MovingSystem():
    global last_move_time
    current_move_time = pygame.time.get_ticks()
    if freeze == False:
        if current_move_time - last_move_time >= move_delay:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_d]:
                if current_pos[0] < 9 and grid[current_pos[1]][current_pos[0] + 1] == 0:
                    current_pos[0] += 1
            elif keys[pygame.K_a]:
                if current_pos[0] > 0 and grid[current_pos[1]][current_pos[0] - 1] == 0:
                    current_pos[0] -= 1

            last_move_time = current_move_time

def FallingSystem():
    global last_drop_time
    current_drop_time = pygame.time.get_ticks()

    if current_drop_time - last_drop_time >= drop_delay:
        if current_pos[1] < 19 and grid[future_pos[1]][future_pos[0]] == 0:
            current_pos[1] += 1
            
        else:
            grid[current_pos[1]][current_pos[0]] = block_color
            return True
        
        last_drop_time = current_drop_time

    return False


def DisplayGrid():
    for y in range(len(grid)):
        print(grid[y])

def DrawLocked():
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != 0:
                locked_block = pygame.Rect(x * block_size, y * block_size, block_size, block_size)
                pygame.draw.rect(screen, grid[y][x], locked_block)

def CheckLines():
    for y in range(len(grid)):
        if all(grid[y][x] != 0 for x in range(len(grid[y]))):
            del grid[y]
            grid.insert(0, [0 for _ in range(10)])

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    future_pos = [current_pos[0], current_pos[1] + 1]

    block_x = current_pos[0] * block_size
    block_y = (current_pos[1] * block_size)

    block = pygame.Rect(block_x, block_y, block_size, block_size)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, block_color, block)
    keys = pygame.key.get_pressed()

    freeze = FallingSystem()

    MovingSystem()
    CheckLines()
    DrawLocked()

    if keys[pygame.K_w]:
        block_speed = 20
    else:
        block_speed = 1

    drop_delay = 500 // block_speed  # Adjust drop delay based on speed

    if freeze:
        current_pos = [4, 0]
        block_color = colors[random.randint(0, len(colors) - 1)]
        freeze = False

    pygame.display.flip()  # Update the display

pygame.quit()
