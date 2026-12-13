
import pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")
clock = pygame.time.Clock()

ball = pygame.Rect(100, 100, 40, 40)
dx, dy = 5, 4                        # speed in x and y

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ball.x += dx
    ball.y += dy
    if ball.left <= 0 or ball.right >= WIDTH:
        dx = -dx                     # bounce off left/right walls
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        dy = -dy                     # bounce off top/bottom walls

    screen.fill((20, 20, 35))
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()