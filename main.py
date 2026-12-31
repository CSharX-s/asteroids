
from asyncio import constants
from shlex import split
import sys
from turtle import position
from logger import log_event
import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, DEBRIS_VALUE
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot
from scoreboard import Scoreboard
from debris import Debris
def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt: float = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    debris = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    player_character = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField()
    Shot.containers = (updatable, drawable, shots)
    Scoreboard.containers = (updatable, drawable)
    scoreboard = Scoreboard()
    Debris.containers = (debris, updatable, drawable)
    while True:
        log_state()
        screen.fill("black")
        dt = clock.tick(60) / 1000
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player_character):
                if player_character.take_damage():
                    game_over = scoreboard.lose_life()
                    if game_over:
                        log_event("player_hit")
                        print("Game over!")
                        sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    points = asteroid.split()
                    scoreboard.add_points(points)

        for one_debris in debris:
            if one_debris.collides_with(player_character):
                scoreboard.add_points(DEBRIS_VALUE)
                one_debris.kill()

        for draw_obj in drawable:
            draw_obj.draw(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.display.flip()


if __name__ == "__main__":
    main()
