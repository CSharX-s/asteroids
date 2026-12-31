import random
import pygame
import constants
from circleshape import CircleShape


class Debris(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.DEBRIS_RADIUS)
        self.lifetime = constants.DEBRIS_LIFETIME
        speed = random.uniform(constants.DEBRIS_MIN_SPEED, constants.DEBRIS_MAX_SPEED)
        direction = pygame.Vector2(1, 0).rotate(random.uniform(0, 360))
        self.velocity = direction * speed

    def draw(self, screen):
        pygame.draw.circle(screen, (0, 200, 80), self.position, self.radius)

    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
