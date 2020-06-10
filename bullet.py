import pygame

from pygame.sprite import Sprite

class Bullet(Sprite):
    """Manage bullets fired from ship"""
    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.screen = screen

        # create bullet rect
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width, ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # store as decimal
        self.y = float(self.rect.y)

        self.colour = ai_settings.bullet_colour
        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self):
        # Move bullet up screen
        self.y -= self.speed_factor
        self.rect.y = self.y

    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.colour, self.rect)
