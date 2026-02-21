import pygame

from main import create_random_obstacle, create_random_target, reset_game
from player import Player
from settings import (
    HEIGHT,
    MAX_MISSES,
    OBSTACLE_COUNT,
    OBSTACLE_SIZE,
    PLAYER_SIZE,
    TARGET_SIZE,
    WIDTH,
)


def test_create_random_target_within_bounds():
    for _ in range(300):
        target = create_random_target()
        assert isinstance(target, pygame.Rect)
        assert target.width == TARGET_SIZE
        assert target.height == TARGET_SIZE
        assert 20 <= target.x <= WIDTH - TARGET_SIZE - 20
        assert 80 <= target.y <= HEIGHT - TARGET_SIZE - 20


def test_create_random_obstacle_within_spawn_area():
    for _ in range(300):
        obstacle = create_random_obstacle()
        assert isinstance(obstacle, pygame.Rect)
        assert obstacle.width == OBSTACLE_SIZE
        assert obstacle.height == OBSTACLE_SIZE
        assert 0 <= obstacle.x <= WIDTH - OBSTACLE_SIZE
        assert -200 <= obstacle.y <= -OBSTACLE_SIZE


def test_reset_game_returns_expected_initial_state():
    player, target, obstacles, score, misses, state = reset_game()

    assert isinstance(player, Player)
    assert isinstance(player.rect, pygame.Rect)
    assert player.rect.width == PLAYER_SIZE
    assert player.rect.height == PLAYER_SIZE
    assert player.rect.x == WIDTH // 2 - PLAYER_SIZE // 2
    assert player.rect.y == HEIGHT - 90

    assert isinstance(target, pygame.Rect)
    assert len(obstacles) == OBSTACLE_COUNT
    assert all(isinstance(obstacle, pygame.Rect) for obstacle in obstacles)

    assert score == 0
    assert misses == 0
    assert misses < MAX_MISSES
    assert state == "playing"
