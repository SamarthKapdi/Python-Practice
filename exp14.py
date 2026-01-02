print('Samarth Kapdi, 0863CS231141')  

import pygame
import math

# Initialize Pygame
pygame.init()

# Set up display
width, height = 800, 600
win = pygame.display.set_mode((width, height))
pygame.display.set_caption('Elliptical Orbit Simulation')

# Ellipse parameters
center_x, center_y = width // 2, height // 2
radius_x, radius_y = 250, 150
angle = 0
speed = 0.01

run = True
paused = False

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_UP:
                speed += 0.005
            elif event.key == pygame.K_DOWN:
                speed -= 0.005

    win.fill((0, 0, 0))  # Clear screen
    # Draw ellipse
    pygame.draw.ellipse(win, (255, 255, 255), (center_x - radius_x, center_y - radius_y, 2 * radius_x, 2 * radius_y), 1)
    # Calculate position on ellipse
    x = center_x + radius_x * math.cos(angle)
    y = center_y + radius_y * math.sin(angle)
    # Draw orbiting object
    pygame.draw.circle(win, (0, 255, 0), (int(x), int(y)), 15)
    
    if not paused:
        angle += speed

    pygame.display.update()
    pygame.time.delay(10)

pygame.quit()
