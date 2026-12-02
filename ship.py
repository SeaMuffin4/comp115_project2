import pygame
from pygame.sprite import Sprite
class Ship(Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image and get its rect/ Adjusted scale here, shit was massive 
        self.image = pygame.image.load('spaceship.png').convert_alpha()
        width = 125
        ratio = width / self.image.get_width()
        height = int(self.image.get_height() * ratio)
        self.image = pygame.transform.smoothscale(self.image, (width, height))
        self.rect = self.image.get_rect()

        # Start each new ship at the bottom center of the screen.
        self.rect.midbottom = self.screen_rect.midbottom
    #movment here, start with hunmoving ship
        
            #movment here, start with unmoving ship makes ti work 
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

    def blitme(self):
        self.screen.blit(self.image, self.rect)

    def update(self):
        if self.moving_right:
            self.rect.x += 8
        if self.moving_left:
            self.rect.x -= 8
        if self.moving_up:
            self.rect.y -= 5
        if self.moving_down:
            self.rect.y += 5

        # wrap around left/right: reappear once fully off the edge
        if self.rect.left > self.screen_rect.right:
            self.rect.right = self.screen_rect.left
        elif self.rect.right < self.screen_rect.left:
            self.rect.left = self.screen_rect.right

        # hard stops top/bottom
        if self.rect.top < self.screen_rect.top:
            self.rect.top = self.screen_rect.top
        if self.rect.bottom > self.screen_rect.bottom:
            self.rect.bottom = self.screen_rect.bottom

    def center_ship(self):
        """Center the ship on the screen."""
        self.rect.midbottom = self.screen_rect.midbottom