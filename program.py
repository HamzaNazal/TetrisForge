import pygame
import random

pygame.init()

colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

screen = pygame.display.set_mode((400, 800))
pygame.display.set_caption("Game")
block_size = 40
block_color = colors[random.randint(0, len(colors) - 1)]

block_x = 0
block_y = 0

blockSpeed = 1 # Number of blocks to move down each time

grid = [[0 for _ in range(10)] for _ in range(19)]

current_pos = [4, 0]
past_pos = [4, 0]

running = True
freeze = False

drop_delay = 500
last_drop_time = pygame.time.get_ticks()

move_delay = 75
last_move_time = pygame.time.get_ticks()

def MovingSystem():
    global last_move_time
    if freeze == False:
        current_move_time = pygame.time.get_ticks()
        if current_move_time - last_move_time >= move_delay:
            if keys[pygame.K_d] and current_pos[0] < 9:
                current_pos[0] += 1
            elif keys[pygame.K_a] and current_pos[0] > 0:
                current_pos[0] -= 1

            last_move_time = current_move_time

def FallingSystem():
    global last_drop_time
    current_drop_time = pygame.time.get_ticks()
    if current_drop_time - last_drop_time >= drop_delay:
        if current_pos[1] < 18:
            current_pos[1] += 1
        else:
            return True

        last_drop_time = current_drop_time

    return False

def DisplayGrid():
    for y in range(len(grid)):
        print(grid[y])

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    block_x = current_pos[0] * block_size
    block_y = (current_pos[1] * block_size) + block_size

    block = pygame.Rect(block_x, block_y, block_size, block_size)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, block_color, block)
    keys = pygame.key.get_pressed()

    freeze = FallingSystem()

    MovingSystem()

    if keys[pygame.K_w]:
        block_speed = 10
    else:
        block_speed = 1

    drop_delay = 500 // block_speed  # Adjust drop delay based on speed

    # Current code:
    if grid[current_pos[1]][current_pos[0]] != 1:
        grid[current_pos[1]][current_pos[0]] = 1
        grid[past_pos[1]][past_pos[0]] = 0

    if current_pos != past_pos:
        print("Current Position:", current_pos[0], current_pos[1])
        print("Past Position:", past_pos[0], past_pos[1])

        DisplayGrid()

    pygame.display.flip()  # Update the display
    past_pos = current_pos.copy()


pygame.quit()
