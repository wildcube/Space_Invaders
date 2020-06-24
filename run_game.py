from Settings import Settings
from ship import Ship
from game_funtions import *
from pygame.sprite import Group
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard



def run_game():
    # Initialise window
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption("Space Invaders")
    play_button = Button(ai_settings, screen, "Play")
    stats = GameStats(ai_settings)
    sb = Scoreboard(ai_settings, screen, stats)

    # Make ship and bullets
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()

    # create alien fleet
    create_fleet(ai_settings, screen, ship, aliens)

    # Start main game loop
    while True:
        check_events(ai_settings, screen, stats, sb, play_button, ship, bullets)
        if stats.game_active:
            ship.update()
            update_bullets(ai_settings, stats, sb, screen, ship, bullets, aliens)
            update_aliens(ai_settings, stats, sb, screen, ship, aliens, bullets)
            check_screen_bottom(ai_settings, stats, sb, screen, ship, aliens, bullets)
        update_screen(ai_settings, stats, sb, screen, ship, aliens, bullets, play_button)


run_game()
#308