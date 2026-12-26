import pygame

class Scoreboard(pygame.sprite.Sprite):
    def __init__(self, x=10, y=10):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.x = x
        self.y = y

    def add_points(self, points):
        self.score += points

    def update(self, dt):
        # We don't need frame-by-frame updates yet,
        # but it satisfies the updatable interface!
        pass

    def draw(self, screen):
        surface = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(surface, (self.x, self.y))
