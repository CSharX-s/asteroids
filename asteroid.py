import circleshape, constants
import pygame
from logger import log_event
import random
from debris import Debris

class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen: pygame.Surface) -> None:
       pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float ) -> None:
        self.position += self.velocity * dt
        self.wrap_position()

    def split(self):
        self.kill()
        points = 0
        if self.radius >= constants.ASTEROID_MAX_RADIUS:
            points = 1
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
        if self.radius < constants.ASTEROID_MAX_RADIUS and self.radius > constants.ASTEROID_MIN_RADIUS:
            points = 2
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            points = 5
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            Debris(self.position.x, self.position.y)
            return points
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        pos_angle = self.velocity.rotate(angle)
        neg_angle = self.velocity.rotate(-angle)
        new_rad = self.radius - constants.ASTEROID_MIN_RADIUS
        small_1 = Asteroid(self.position.x, self.position.y, new_rad)
        small_2 = Asteroid(self.position.x, self.position.y, new_rad)
        small_1.velocity = pos_angle * 1.2
        small_2.velocity = neg_angle * 1.2
        return points
