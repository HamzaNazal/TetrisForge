import pygame

pygame.init()

screen = pygame.display.set_mode((500, 1000))
pygame.display.set_caption("Game")
block_size = 50
block_color = (255, 255, 255)

block_x = 250
block_y = 100
block_speed = 1

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    block = pygame.Rect(block_x, block_y, block_size, block_size)

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, block_color, block)
    block_y += block_speed 

    pygame.display.flip()  # Update the display


pygame.quit()