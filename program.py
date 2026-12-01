# Importing essential libraries
import pygame
import random
import copy
import json

import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# Importing variables from variables.py
from variables import COLORS, SHAPES, SOUNDS, I_KICKS, JLSTZ_KICKS
pygame.init()

# Setting up the music
pygame.mixer.music.load(resource_path("SFX/background.mp3"))
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# Making the screen
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("TetrisForge")

# Positions and offsets
current_index = random.randrange(0, len(SHAPES))
current_positions = copy.deepcopy(SHAPES[current_index][0])
ghost_positions = None
future_positions = [[pos[0], pos[1] + 1] for pos in current_positions]
flash_positions = []
flash_index = 0

offset_x = 0
offset_y = 0
lowest_y = 0

# Block and grid information
block_size = 40
block_x = 0
block_y = 0
block_color = COLORS[current_index]
grid = [[0 for _ in range(10)] for _ in range(20)]

# Rotation index and bag
rotation_index = 0
bag = []

# Basic game states
running = True
freeze = False
pause = False

# Scoring constants and booleans
combo = -1
b2b_active = False
move_count = 0
score = 0

# Movement
move_direction = 0
direction = 0

# Game timing variables
drop_delay = 1000
locked_delay = 250
das_delay = 160
arr_delay = 25

last_drop_time = pygame.time.get_ticks()
last_move_time = pygame.time.get_ticks()
start_ticks = pygame.time.get_ticks()
lock_start_time = None
key_press_time = pygame.time.get_ticks()

total_time = 0
flash_start_time = 0
flash_duration = 500

# Fonts
font = pygame.font.SysFont("couriernew, consolas, monospace", 28, bold=True)
highScoreFont = pygame.font.SysFont("couriernew, consolas, monospace", 19, bold=True)
pauseFont = pygame.font.SysFont("couriernew, consolas, monospace", 45, bold=True)

exiting_text = pauseFont.render("     Are you sure?\n(Click ESCAPE to exit)", True, (255, 255, 255))
end_text = pauseFont.render("   GAME OVER!\n(Click any key)", True, (255, 255, 255))

# Holding system variables
held = False
holding_index = None
holding_positions = []

# Score saving system
filename = "highScore.json"

def LoadHighScore():
    # Setting the default
    default_data = {"high score": 0}

    try:
        with open(filename, "r") as file:
            loaded_data = json.load(file)

        if not isinstance(loaded_data, dict):
            return default_data

        high_score = loaded_data.get("high score", 0)

        if (
            isinstance(high_score, bool)
            or not isinstance(high_score, (int, float))
            or high_score < 0
        ):
            return default_data

        return {"high score": int(high_score)}

    except (FileNotFoundError, json.JSONDecodeError, OSError, TypeError, ValueError):
        return default_data


# Loading the high score at the start of the game
data = LoadHighScore()

def IsValidPosition(positions):
    for x, y in positions:
        # Validates whether that position is within the grid boundaries
        if x < 0 or x >= 10:
            return False

        if y < 0 or y >= 20:
            return False

        # Validates whether that positions is already occupied
        if grid[y][x] != 0:
            return False

    return True

def MovingSystem():
    global last_move_time
    if freeze or move_direction == 0:
        return

    # Manages the DAS and ARR delays
    current_time = pygame.time.get_ticks()
    if current_time - key_press_time >= das_delay:
        if current_time - last_move_time >= arr_delay:
            MoveHorizontally(move_direction)
            last_move_time = current_time

def MoveHorizontally(x):
    global offset_x, move_count, last_drop_time

    # Calculates a temporary new position
    new_positions = [[pos[0] + x, pos[1]] for pos in current_positions]
    if not IsValidPosition(new_positions):
        return

    # Implements the movement
    for i in range(len(current_positions)):
        current_positions[i][0] += x
    offset_x += x
    move_count += 1

    UpdateFuturePositions()

    # Plays the movement sound effect
    SOUNDS[0].play()


def FallingSystem():
    global last_drop_time, offset_y, drop_delay, score, locked_delay
    current_drop_time = pygame.time.get_ticks()

    UpdateFuturePositions()

    if current_drop_time - last_drop_time >= drop_delay:
        # Checks whether the future position is valid
        if IsValidPosition(future_positions):
            last_drop_time = current_drop_time

            # Moves the block down
            for pos in current_positions:
                pos[1] += 1
            offset_y += 1
            # Adds to the score if the drop of a soft lock
            if drop_delay == 40:
                score += 1
        else:
            if current_drop_time - last_drop_time >= locked_delay:
                for pos in current_positions:
                    # Locks the block in place and plays the lock sound effect
                    grid[pos[1]][pos[0]] = block_color
                SOUNDS[3].play()
                return True

    return False


def DrawBlock(width, x, y, color, size=block_size):
    # Draws the block based on the screen and grid size
    rect = pygame.Rect(int(x) + 200, int(y), int(size), int(size))
    
    # 1. Draw the main filled block
    pygame.draw.rect(screen, color, rect)
    
    # 2. Calculate a slightly darker shade
    border_color = tuple(max(0, int(c * 0.6)) for c in color)
    
    # 3. Use a 1px border for small blocks, 2px for full blocks
    border_width = width
    if width != 0:
        pygame.draw.rect(screen, border_color, rect, width=border_width)

def Hold():
    global holding_index, current_index, held

    # Holds the block and spawns a new one
    holding_index = current_index
    NewBlock()

    held = True

def UpdateFuturePositions():
    global future_positions

    # Initializes the position of the block after moving downwards by one step
    future_positions = [
        [pos[0], pos[1] + 1]
        for pos in current_positions]

def Release():
    global offset_x, offset_y, rotation_index, current_index, holding_index, current_positions, block_color, held

    x = current_index

    # Validates the released block
    for x_pos, y_pos in SHAPES[holding_index][0]:
        if grid[y_pos][x_pos] != 0:
            return None

    # Resets offsets
    offset_x = 0
    offset_y = 0

    current_index = holding_index
    rotation_index = 0

    current_positions = copy.deepcopy(SHAPES[current_index][0])
    block_color = COLORS[current_index]

    holding_index = x
    held = True



def DrawLocked():
    # Draws all ofthe locked blocks in the grid
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != 0:
                DrawBlock(2, x * block_size, y * block_size, grid[y][x])

def CheckLines():
    global score, combo, b2b_active, flash_positions, flash_start_time, grid

    lines_cleared = 0
    y = 0

    while y < len(grid):
        # Calculates the lines cleared and updates the grid accordingly
        if all(cell != 0 for cell in grid[y]):
            del grid[y]
            grid.insert(0, [0 for _ in range(10)])
            lines_cleared += 1
        else:
            y += 1

    if lines_cleared > 0:
        # Plays the line clear sound effect
        SOUNDS[7].play()
        # Manages the combo and back-to-back scoring system
        combo += 1
        if combo >= 1:
            score += combo * 50

        if b2b_active == False:
            if lines_cleared == 1:
                score += 40
            elif lines_cleared == 2:
                score += 100
            elif lines_cleared == 3:
                score += 300
            elif lines_cleared == 4:
                score += 1200
        else:
            if lines_cleared == 1:
                score += 60
            elif lines_cleared == 2:
                score += 150
            elif lines_cleared == 3:
                score += 450
            elif lines_cleared == 4:
                score += 1800

        if grid == [[0 for _ in range(10)] for _ in range(20)]:
            if lines_cleared == 1:
                score += 800
            elif lines_cleared == 2:
                score += 1200
            elif lines_cleared == 3:
                score += 1800
            else:
                score += 3500

        if lines_cleared == 4:
            b2b_active = True
        else:
            b2b_active = False

    else:
        combo = -1

def ManageUI():
    # Blits texts based on the current game state
    global score, screen, holding_index, font, highScoreFont, data, pauseFont, pause
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (5, 5))

    next_text = font.render(f"Next:", True, (255, 255, 255))
    screen.blit(next_text, (650, 25))

    if holding_index != None:
        holding_text = font.render(f"Holding:", True, (255, 255, 255))
        screen.blit(holding_text, (5, 115))

    highscore = data["high score"]
    highscore_text = highScoreFont.render(f"Highscore: {highscore}", True, (255, 255, 255))
    screen.blit(highscore_text, (5, 40))

    pause_text = pauseFont.render("      Paused!\n(Click P to resume)", True, (255, 255, 255))

    if pause:
        screen.blit(pause_text, (140, 300))

def RotatePiece():
    global rotation_index, current_positions, move_count, last_drop_time, future_positions, offset_x, offset_y


    next_rotation = (rotation_index + 1) % len(SHAPES[current_index])
    base_shape = SHAPES[current_index][next_rotation]
    new_positions = [[pos[0] + offset_x, pos[1] + offset_y] for pos in base_shape]

    # This saves time if the piece cannot be rotated
    if current_index == 1 or freeze or pause:
        return

    if current_index == 0:
        kicks = I_KICKS[rotation_index]
    else:
        kicks = JLSTZ_KICKS[rotation_index]

    # SRS rotation system with wall kicks
    for kick_x, kick_y in kicks:
        test_positions = [[pos[0] + kick_x, pos[1] + kick_y] for pos in new_positions]
        if IsValidPosition(test_positions):
            new_positions = test_positions

            move_count += 1
            rotation_index = next_rotation
            current_positions = new_positions

            offset_x += kick_x
            offset_y += kick_y

            if move_count <= 15 and not IsValidPosition(future_positions):
                last_drop_time = pygame.time.get_ticks()

            # Plays the rotation sound effect
            SOUNDS[1].play()
            break

def DrawBackground():
    # Background and grid line colors
    screen.fill((18, 18, 24))
    grid_color = (55, 55, 55)

    # Draws the background
    for y in range(20):
        for x in range(10):
            rect = pygame.Rect((x * block_size) + 200, y * block_size, block_size, block_size)
            pygame.draw.rect(screen, grid_color, rect, width=2)

def NewBlock():
    global offset_x, offset_y, rotation_index, current_positions, block_color, freeze, held, current_index, bag, lowest_y

    # Resets the offsets and rotation index for the new block
    offset_x = 0
    offset_y = 0
    lowest_y = max(pos[1] for pos in current_positions)

    SevenBagRandomizer()

    current_index = bag.pop(0)
    rotation_index = 0

    current_positions = copy.deepcopy(SHAPES[current_index][0])
    block_color = COLORS[current_index]
    freeze = False
    held = False

    # Checks whether the game has ended
    for x, y in current_positions:
        if y >= 0 and grid[y][x] != 0:
            EndGame()

def HardLock():
    global offset_y, current_positions, freeze, last_drop_time, key_press_time, last_move_time, score, flash_positions, flash_start_time, flash_index  

    if freeze or pause:
        return

    # Continues to move the block down until it reaches the bottom or collides with another block
    while IsValidPosition(future_positions):
        for pos in current_positions:
            pos[1] += 1

        offset_y += 1
        score += 2

        UpdateFuturePositions()

    # Initializes the flash effect
    flash_positions = copy.deepcopy(current_positions)
    flash_index = copy.deepcopy(current_index)
    flash_start_time = pygame.time.get_ticks()

    for pos in current_positions:
        grid[pos[1]][pos[0]] = block_color

    # Resets timing variables and freezes the block in place
    freeze = True
    last_drop_time = pygame.time.get_ticks()
    key_press_time = pygame.time.get_ticks()
    last_move_time = pygame.time.get_ticks()

    # Plays the hard lock sound effect
    SOUNDS[2].play()


def get_dimmed_color(rgb):
    # Calculated the dimmed color
    return tuple(int(channel * 0.3) for channel in rgb)

def ShowGhost():
    # Showing the ghost allows the user to accurately deduce where the block will land
    global current_positions, grid, ghost_positions
    ghost_positions = copy.deepcopy(current_positions)
    while IsValidPosition([[pos[0], pos[1] + 1] for pos in ghost_positions]):
        # Same logic used for hard locks
        for pos in ghost_positions:
            pos[1] += 1

    for pos in ghost_positions:
        # Draws the ghost piece with a dimmed color
        DrawBlock(2, pos[0] * block_size, pos[1] * block_size, get_dimmed_color(block_color))

def ScoreSystem():
    # Saves the high score if the current score exceeds it
    global score
    if data["high score"] < score:
        data["high score"] = score
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

clock = pygame.time.Clock()

def SevenBagRandomizer():
    # Uses the modern Tetris algorithm for fair piece distribution
    global bag
    if len(bag) <= 3:
        temporary_bag = list(range(len(SHAPES)))
        random.shuffle(temporary_bag)
        bag.extend(temporary_bag)

def Quitting():
    global exiting_text, screen, clock, last_drop_time, pause

    screen.blit(exiting_text, (90, 300))
    pygame.display.flip()

    # Ensures that the user wants to quit the game and doesn't accidentally press escape
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                SOUNDS[4].play()
                if event.key == pygame.K_ESCAPE:
                    pause = False
                    return False 
                else:
                    last_drop_time = pygame.time.get_ticks()
                    return True

        # Ensures that the frame rate caps at 60 fps
        clock.tick(60)

def EndGame():
    global score, grid, end_text, screen, clock, last_drop_time, lowest_y, combo, b2b_active, move_count, pause

    pygame.mixer.music.pause()

    # Calculates the lowest y position reached
    lowest_y = max(pos[1] for pos in current_positions)

    # Resets variables for a new game
    grid = [[0 for _ in range(10)] for _ in range(20)]
    score = 0
    combo = -1
    b2b_active = False
    move_count = 0
    ResetTime()

    screen.blit(end_text, (195, 300))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                pygame.mixer.music.unpause()
                if event.key == pygame.K_ESCAPE:
                    pause = False
                    # Plays the sound effect for interacting with the game
                    SOUNDS[4].play()
                    return None
                else:
                    last_drop_time = pygame.time.get_ticks()
                    return None

        clock.tick(60)

def ResetTime():
    # Simply resets time
    global start_ticks
    start_ticks = pygame.time.get_ticks()

def Flash():
    # Calculates the rate of color change based on flash duratiom
    elapsed = pygame.time.get_ticks() - flash_start_time
    
    if elapsed < flash_duration:
        progress = min(1.0, elapsed / flash_duration)
        # Changes the color
        current_color = pygame.Color(COLORS[flash_index]).lerp((0, 0, 0), progress)
        
        for pos in flash_positions:
            DrawBlock(2, pos[0] * block_size, pos[1] * block_size, current_color)

while running:
    for event in pygame.event.get():
        # Quits the game
        if event.type == pygame.QUIT:
            running = False

        # Manages all of th eplayer inputs and sound effects according
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                SOUNDS[4].play()
                if pause == False:
                    pygame.mixer.music.pause()
                    pause = True
                else:
                    pygame.mixer.music.unpause()
                    pause = False
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                SOUNDS[0].play()

            if event.key == pygame.K_ESCAPE and not pause:
                pause = False
                SOUNDS[4].play()
                pygame.mixer.music.pause()
                running = Quitting()
                pygame.mixer.music.unpause()

            if pause == False:
                if event.key == pygame.K_w or event.key == pygame.K_UP:
                    RotatePiece()
                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    move_direction = 1
                    key_press_time = pygame.time.get_ticks()
                    last_move_time = key_press_time
                    MoveHorizontally(1)
                elif event.key in (pygame.K_a, pygame.K_LEFT):
                    move_direction = -1
                    key_press_time = pygame.time.get_ticks()
                    last_move_time = key_press_time
                    MoveHorizontally(-1)
                elif event.key == pygame.K_SPACE:
                    HardLock()
                elif held == False:
                    if event.key in (pygame.K_LSHIFT, pygame.K_c) and holding_index == None:
                        SOUNDS[5].play()
                        Hold()
                    elif event.key in (pygame.K_LSHIFT, pygame.K_c) and holding_index != None:
                        SOUNDS[6].play()
                        Release()

        if event.type == pygame.KEYUP:
            keys = pygame.key.get_pressed()
            # If you release one key while still holding the other, switch to the held one
            if event.key in (pygame.K_a, pygame.K_LEFT):
                if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                    move_direction = 1
                    key_press_time = pygame.time.get_ticks()
                else:
                    move_direction = 0
            elif event.key in (pygame.K_d, pygame.K_RIGHT):
                if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                    move_direction = -1
                    key_press_time = pygame.time.get_ticks()
                else:
                    move_direction = 0
    if holding_index != None:
        holding_positions = SHAPES[holding_index][0]

    # Calls functions
    UpdateFuturePositions()
    DrawBackground()
    ShowGhost()
    SevenBagRandomizer()

    # Continuously draws both the current block and the held block
    for pos in current_positions:
        block_x = pos[0] * block_size
        block_y = pos[1] * block_size
        DrawBlock(2, block_x, block_y, block_color)

    if holding_index != None:
        for pos in holding_positions:
            DrawBlock(2, (pos[0] - 8) * block_size, (pos[1] + 4.5) * block_size, COLORS[holding_index])

    # Draws the next three blocks to come
    for y in range(3):
        shape_index = bag[y]
        for pos in SHAPES[shape_index][0]:
            DrawBlock(2, 
                (pos[0] + 19) * (block_size // 2),
                (pos[1] + 4 + (y * 6)) * (block_size // 2),
                COLORS[shape_index],
                block_size // 2
            )

    keys = pygame.key.get_pressed()

    # Uses the FallingSystem() function to calculate whether the block has froze in place or not
    if not freeze and not pause:
        freeze = FallingSystem()

    # Only allows the player to move the block if the game is not paused
    if pause == False:
        MovingSystem()

    # Calls ofr more functions
    DrawLocked()
    Flash()
    ScoreSystem()
    ManageUI()

    # Manages the game's progressively faster pace and timing
    if (keys[pygame.K_s] or keys [pygame.K_DOWN]) and freeze == False and pause == False:
        drop_delay = 40
    else:
        elapsed = max(0.0, total_time)
        speed_base = max(0.1, 0.8 - ((elapsed / 27) * 0.007))
        drop_delay = max(15, int(1000 * (speed_base ** (elapsed / 35))))

    current_lowest_y = max(pos[1] for pos in current_positions)

    # Calculates the lowest_y
    if current_lowest_y > lowest_y:
        lowest_y = current_lowest_y
        move_count = 0

    # Flashes the current piece when frozen
    if freeze:
        flash_positions = copy.deepcopy(current_positions)
        flash_index = copy.deepcopy(current_index)
        flash_start_time = pygame.time.get_ticks()
        CheckLines()
        move_count = 0
        NewBlock()

    # Updates the display
    pygame.display.flip()

    if pause == False:
        total_time = (pygame.time.get_ticks() - start_ticks) / 1000.0

    # Caps the frame rate at 60 fps
    clock.tick(60)

# Saves the high score
file = open(filename, "w")
json.dump(data, file, indent=4)
file.close()

# Quits the game and stops the music
pygame.mixer.music.stop()
pygame.quit()
