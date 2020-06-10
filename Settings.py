class Settings:
    '''Class to store all of space invaders settings'''

    def __init__(self):
        '''init the game settings'''
        # Screen Settings
        self.screen_width = 900
        self.screen_height = 500
        self.bg_colour = (230, 230, 230)

        # Ship Settings
        self.ship_speed_factor = 1
        self.ship_limit = 1

        # Alien Settings
        self.alien_speed_factor = 0.5
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        # Bullet Settings
        self.bullet_speed_factor = 0.5
        self.bullet_height = 15
        self.bullet_width = 3
        self.bullet_colour = 60, 60, 60
        self.bullet_limit = 3

        self.game_speedup_scale = 1.1
        self.score_scale = 1.5

        self.initilize_dynamic_settings()

    def initilize_dynamic_settings(self):
        self.ship_speed_factor = 1
        self.bullet_speed_factor = 0.5
        self.alien_speed_factor = 0.5
        self.fleet_direction = 1
        self.alien_points = 50


    def increase_speed(self):
        self.ship_speed_factor *= self.game_speedup_scale
        self.alien_speed_factor *= self.game_speedup_scale
        self.bullet_speed_factor *= self.game_speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)

