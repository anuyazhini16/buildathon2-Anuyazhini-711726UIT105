
import random

import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Press SPACE")
clock = pygame.time.Clock()

color = (30, 30, 46)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

    screen.fill(color)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

