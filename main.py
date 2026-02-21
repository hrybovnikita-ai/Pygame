import sys
import random
import pygame

from player import Player
from settings import (
    BLACK,
    BULLET_SPEED,
    FONT_NAME,
    FONT_SIZE,
    FPS,
    GREEN,
    HEIGHT,
    HUD_BG,
    HUD_HEIGHT,
    MAX_MISSES,
    OBSTACLE_COUNT,
    OBSTACLE_SIZE,
    OBSTACLE_SPEED,
    RED,
    SMALL_FONT_SIZE,
    TARGET_SIZE,
    PURPLE,
    WHITE,
    WIDTH,
    WINDOW_TITLE,
    WIN_SCORE,
    YELLOW,
)


def draw_text(surface, text, font, color, x, y, center=False):
    image = font.render(text, True, color)
    rect = image.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(image, rect)


def create_random_target():
    x = random.randint(20, WIDTH - TARGET_SIZE - 20)
    y = random.randint(80, HEIGHT - TARGET_SIZE - 20)
    return pygame.Rect(x, y, TARGET_SIZE, TARGET_SIZE)


def create_random_obstacle():
    x = random.randint(0, WIDTH - OBSTACLE_SIZE)
    y = random.randint(-200, -OBSTACLE_SIZE)
    return pygame.Rect(x, y, OBSTACLE_SIZE, OBSTACLE_SIZE)


def reset_game():
    player = Player()
    target = create_random_target()
    obstacles = [create_random_obstacle() for _ in range(OBSTACLE_COUNT)]
    score = 0
    misses = 0
    state = "playing"  
    return player, target, obstacles, score, misses, state


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)
    small_font = pygame.font.SysFont(FONT_NAME, SMALL_FONT_SIZE)

    player, target, obstacles, score, misses, state = reset_game()
    bullets = []

    running = True
    while running:
        dt = clock.tick(FPS)
        _ = dt  

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and state == "playing":
                if event.key == pygame.K_SPACE:
                    bullets.append(player.shoot())
            elif event.type == pygame.KEYDOWN and state in ("win", "lose"):
                if event.key == pygame.K_r:
                    player, target, obstacles, score, misses, state = reset_game()
                    bullets = []

        keys = pygame.key.get_pressed()
        if state == "playing":
            player.handle_input(keys)

         
            if player.collides_with(target):
                score += 1
                target = create_random_target()
                if score >= WIN_SCORE:
                    state = "win"

    
            for obstacle in obstacles:
                obstacle.y += OBSTACLE_SPEED
                if obstacle.top > HEIGHT:
                    obstacle.x = random.randint(0, WIDTH - OBSTACLE_SIZE)
                    obstacle.y = random.randint(-180, -OBSTACLE_SIZE)

                if player.collides_with(obstacle):
                    misses += 1
                    obstacle.x = random.randint(0, WIDTH - OBSTACLE_SIZE)
                    obstacle.y = random.randint(-180, -OBSTACLE_SIZE)
                    if misses >= MAX_MISSES:
                        state = "lose"

            for bullet in bullets[:]:
                bullet.y -= BULLET_SPEED
                if bullet.bottom < 0:
                    bullets.remove(bullet)
                    continue

                for obstacle in obstacles:
                    if bullet.colliderect(obstacle):
                        bullets.remove(bullet)
                        obstacle.x = random.randint(0, WIDTH - OBSTACLE_SIZE)
                        obstacle.y = random.randint(-180, -OBSTACLE_SIZE)
                        score += 1
                        if score >= WIN_SCORE:
                            state = "win"
                        break

       
        screen.fill(WHITE)


        pygame.draw.rect(screen, HUD_BG, (0, 0, WIDTH, HUD_HEIGHT))
        draw_text(screen, f"Score: {score}/{WIN_SCORE}", small_font, BLACK, 16, 16)
        draw_text(screen, f"Hits: {misses}/{MAX_MISSES}", small_font, RED, WIDTH - 160, 16)

      
        player.draw(screen)
        pygame.draw.rect(screen, YELLOW, target, border_radius=6)
        for obstacle in obstacles:
            pygame.draw.rect(screen, RED, obstacle, border_radius=6)
        for bullet in bullets:
            pygame.draw.rect(screen, PURPLE, bullet, border_radius=4)

        if state == "win":
            draw_text(screen, "YOU WIN!", font, GREEN, WIDTH // 2, HEIGHT // 2 - 20, center=True)
            draw_text(screen, "Press R to restart", small_font, BLACK, WIDTH // 2, HEIGHT // 2 + 20, center=True)
        elif state == "lose":
            draw_text(screen, "GAME OVER", font, RED, WIDTH // 2, HEIGHT // 2 - 20, center=True)
            draw_text(screen, "Press R to restart", small_font, BLACK, WIDTH // 2, HEIGHT // 2 + 20, center=True)

        pygame.display.flip()

    pygame.quit()


def run_tests():
    import pytest
    import test_game

    return pytest.main([test_game.__file__])


if __name__ == "__main__":
    if "--test" in sys.argv:
        raise SystemExit(run_tests())
    main()
