import pygame
import constants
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
        # QTE Timers
        self.recharge_timer = 10.0     # Time between QTE windows
        self.qte_window = 0.0          # Active window countdown
        self.qte_duration = 0.5        # How long the window stays open (0.5s)

        self.font = pygame.font.Font(None, 36)
        self.alert_font = pygame.font.Font(None, 28)
        self.lives = 1
        self.max_lives = 3
    def get_multiplier(self):
        # 1 life = 3x, 2 lives = 2x, 3 lives = 1x
        if self.lives == 1:
            return 3
        elif self.lives == 2:
            return 2
        return 1


    def add_points(self, points):
        multiplier = self.get_multiplier()
        self.score += points * multiplier

    def lose_life(self):
        self.lives -= 1
        return self.lives <= 0

    def update(self, dt):
        # Handle the 10-second recharge countdown
        if self.lives < self.max_lives:
            if self.qte_window > 0:
                self.qte_window -= dt
            else:
                self.recharge_timer -= dt
                if self.recharge_timer <= 0:
                    # Trigger the 0.5s opportunity window!
                    self.qte_window = self.qte_duration
                    self.recharge_timer = 10.0
        else:
            # At max lives, hold timer at 10s
            self.recharge_timer = 10.0
            self.qte_window = 0.0

            # Check for LSHIFT input during the active window
        keys = pygame.key.get_pressed()
        if self.qte_window > 0 and keys[pygame.K_LSHIFT]:
            self.lives += 1
            self.qte_window = 0.0  # Successfully claimed!
            self.recharge_timer = 10.0

    def draw(self, screen):
        # 1. Top-Left: Score, Multiplier, and Lives (Your original display upgraded!)
        multiplier = self.get_multiplier()
        text = f"Score: {self.score} (x{multiplier})   Lives: {self.lives}"
        surface = self.font.render(text, True, (255, 255, 255))
        screen.blit(surface, (self.x, self.y))  # (10, 10) by default

        # 2. Top-Center: Emergency QTE Alert or Countdown
        center_x = constants.SCREEN_WIDTH // 2

        if self.qte_window > 0:
            # Flashing yellow warning right in top-center!
            alert = self.alert_font.render(">> [L-SHIFT] RECHARGE LIFE! <<", True, (255, 255, 0))
            rect = alert.get_rect(center=(center_x, 25))
            screen.blit(alert, rect)
        elif self.lives < self.max_lives:
            # Subtle countdown showing how close you are to the next chance
            timer_text = self.alert_font.render(f"Recharge in: {self.recharge_timer:.1f}s", True, (120, 120, 120))
            rect = timer_text.get_rect(center=(center_x, 25))
            screen.blit(timer_text, rect)
