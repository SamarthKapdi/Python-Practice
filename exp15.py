print('Samarth Kapdi, 0863CS231141')  

import pygame

# Initialize Pygame
pygame.init()

# Set up display
width, height = 800, 600
win = pygame.display.set_mode((width, height))
pygame.display.set_caption('Bouncing Ball Simulation')

# Ball parameters
x, y = width // 2, height // 2
radius = 20
vel_x, vel_y = 5, 4

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    win.fill((0, 0, 0))  # Clear screen
    # Move ball
    x += vel_x
    y += vel_y
    # Bounce off walls
    if x - radius <= 0 or x + radius >= width:
        vel_x = -vel_x  #~* Reverse x velocity
    if y - radius <= 0 or y + radius >= height:
        vel_y = -vel_y  # Reverse y velocity
    # Draw ball
    pygame.draw.circle(win, (255, 0, 0), (x, y), radius)
    pygame.display.update()
    pygame.time.delay(10)

pygame.quit()
