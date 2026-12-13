
import random
import pygame

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch The Gold")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colors
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
RED = (255, 80, 80)

PLAYER_SPEED = 7
COIN_SPEED = 5


def reset_game():
    global player, coin, score, lives

    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)

    coin = pygame.Rect(
        random.randint(0, WIDTH - 40),
        0,
        40,
        40
    )

    score = 0
    lives = 3


def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"

running = True

# ---------- Game Loop ----------
while running:

    # ===== EVENTS =====
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

    # ===== UPDATE =====
    if state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED

        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Move coin
        coin.y += COIN_SPEED

        # Catch coin
        if player.colliderect(coin):
            score += 1

            coin.x = random.randint(0, WIDTH - 40)
            coin.y = 0

        # Missed coin
        if coin.y > HEIGHT:
            lives -= 1

            coin.x = random.randint(0, WIDTH - 40)
            coin.y = 0

        # Game Over
        if lives <= 0:
            state = "game_over"

    # ===== DRAW =====
    screen.fill(BG)

    if state == "start":

        draw_text("CATCH THE GOLD", big_font, GOLD, 220)
        draw_text("Use Arrow Keys to Move", font, WHITE, 320)
        draw_text("Catch the Falling Gold Coins", font, WHITE, 360)
        draw_text("Press SPACE to Start", font, WHITE, 420)

    elif state == "playing":

        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            player,
            border_radius=8
        )

        pygame.draw.ellipse(screen, GOLD, coin)

        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (10, 10)
        )

        screen.blit(
            font.render(f"Lives: {lives}", True, WHITE),
            (10, 50)
        )

    else:

        draw_text("GAME OVER", big_font, RED, 220)
        draw_text(f"Final Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to Play Again", font, WHITE, 380)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()