import pygame
from pygame.sprite import Sprite

class Ship(Sprite):
    def __init__(self, ai_settings, screen):
        super(Ship, self).__init__()
    # Init the starting ship position
        self.screen = screen
        self.ai_settings = ai_settings

    # Load ship and its assets
        self.image = pygame.image.load('images\ship.bmp')
        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

    # Store Ai_settings as decimal
        self.center = float(self.rect.centerx)

    # Set moving flag
        self.moving_right = False
        self.moving_left = False

    # Start each new ship at bottom centre of screen
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

    def update(self):
        '''Update ship postion based on movement flag'''
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor


        # Update center X
        self.rect.centerx = self.center

    def blitme(self):
    # Draw ship at current location
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        """Center the ship on the screen."""

        self.center = self.screen_rect.centerx



