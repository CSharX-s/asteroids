from shutil import move
from shot import Shot
import pygame
import circleshape
import constants
class Player(circleshape.CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0
        self.velocity = pygame.Vector2(0, 0)
        self.friction:float = constants.PLAYER_FRICTION # slight drag cuz we gay (so we don't drift for literal eternity or something like that yes)
        self.invulnerability_timer = 0
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        # Blink while invulnerable!
        if self.invulnerability_timer > 0 and int(self.invulnerability_timer * 10) % 2 == 0:
            return
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        acceleration = constants.PLAYER_ACCELERATION
        rotated_with_speed_vector = rotated_vector * acceleration * dt
        self.velocity += rotated_with_speed_vector

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.position += self.velocity * dt
        self.velocity *= self.friction
        if self.invulnerability_timer > 0:
            self.invulnerability_timer -= dt
        if keys[pygame.K_a]:
            self.rotate(- dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(- dt)
        self.shoot_timer -= dt
        if keys[pygame.K_SPACE]:
            self.shoot()
        self.wrap_position()
    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * constants.PLAYER_SHOOT_SPEED
    def take_damage(self):
        if self.invulnerability_timer > 0:
            return False
        self.invulnerability_timer = 1.5
        return True
