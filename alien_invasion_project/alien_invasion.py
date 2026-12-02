import pygame
import sys
from settings import Settings
from ship import Ship
from bullet import Bullet

class AlienInvasion:
    def __init__(self):
        pygame.init()
       
        self.screen= pygame.display.set_mode((1200,800))
        pygame.display.set_caption("Alien Invasion")
       #can we cut lines arnd refrence setting.py there looks like reundancy
    
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        self.ship=Ship(self)
        self.bullets = pygame.sprite.Group()

    def run_game(self):
        while True:
            # for event in pygame.event.get():
            #     if event.type == pygame.QUIT:
            #         sys.exit()
            #replaced with self,_check_events()
            self._check_events()
#             self.screen.fill(self.bg_color)
            self.screen.fill(self.settings.bg_color)
            self.ship.blitme()
            self.ship.update()
            self.bullets.update()
            for bullet in self.bullets.sprites():
                bullet.draw_bullet()
            pygame.display.flip()
            self.clock.tick(60)

#have not yet done textbook code refactoring 

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            #down keypress
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = True
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = True
                elif event.key == pygame.K_UP:
                    self.ship.moving_up = True
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = True
                #bullet key
                elif event.key == pygame.K_SPACE:
                    self._fire_bullet()
            #up key lift
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_RIGHT:
                    self.ship.moving_right = False
                elif event.key == pygame.K_LEFT:
                    self.ship.moving_left = False
                elif event.key == pygame.K_UP:
                    self.ship.moving_up = False
                elif event.key == pygame.K_DOWN:
                    self.ship.moving_down = False
                #exit key               
                elif event.key == pygame.K_q or pygame.K_ESCAPE:
                    sys.exit()
            
                
    def _fire_bullet(self):
        '''create new bullet to add to bullet group'''
        new_bullet = Bullet(self)
        self.bullets.add(new_bullet)




###leave at end 
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()