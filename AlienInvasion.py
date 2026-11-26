import pygame
from Setting import Settings
from Ship import ships
import game_functions as gf
from pygame.sprite import Group
from game_stats import GameStats
def run_game():
    pygame.init()
    ai_settings=Settings()
    screen=pygame.display.set_mode((ai_settings.screen_width,ai_settings.screen_height))
    pygame.display.set_caption("Alien Invasion")
    stats = GameStats(ai_settings)
    ship=ships(ai_settings,screen)
    bullets=Group()
    aliens=Group()
    gf.create_fleet(ai_settings, screen,ship, aliens)
   # clock = pygame.time.Clock()
    while True:
        gf.check_events(ai_settings,screen,ship,bullets)
        if stats.game_active:
         ship.update()
         gf.update_bullets(ai_settings,screen,ship,aliens,bullets)
         gf.update_aliens(ai_settings,stats,screen,ship,aliens,bullets)
        gf.update_screen(ai_settings, screen, ship, aliens, bullets)
        #clock.tick(60)




run_game()