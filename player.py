import pygame

from settings import (
    BLUE,
    BULLET_HEIGHT,
    BULLET_WIDTH,
    HEIGHT,
    PLAYER_MIN_Y,
    PLAYER_SIZE,
    PLAYER_SPEED,
    WIDTH,
)


class Player:
    def __init__(self) -> None:
        self.rect = pygame.Rect(0, 0, PLAYER_SIZE, PLAYER_SIZE)
        self.reset_position()

    def reset_position(self) -> None:
        self.rect.x = WIDTH // 2 - PLAYER_SIZE // 2
        self.rect.y = HEIGHT - 90

    def handle_input(self, keys: pygame.key.ScancodeWrapper) -> None:
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += PLAYER_SPEED

        self._clamp_to_game_area()

    def _clamp_to_game_area(self) -> None:
        self.rect.x = max(0, min(WIDTH - PLAYER_SIZE, self.rect.x))
        self.rect.y = max(PLAYER_MIN_Y, min(HEIGHT - PLAYER_SIZE, self.rect.y))

    def collides_with(self, other: pygame.Rect) -> bool:
        """Return True if player intersects with another rectangle."""
        return self.rect.colliderect(other)

    def draw(self, surface: pygame.Surface) -> None:
        """Draw player on the provided surface."""
        pygame.draw.rect(surface, BLUE, self.rect, border_radius=8)

    def shoot(self) -> pygame.Rect:
        """Create a bullet at player's top center."""
        bullet_x = self.rect.centerx - BULLET_WIDTH // 2
        bullet_y = self.rect.top - BULLET_HEIGHT
        return pygame.Rect(bullet_x, bullet_y, BULLET_WIDTH, BULLET_HEIGHT)
