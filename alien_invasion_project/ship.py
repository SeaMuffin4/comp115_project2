import pygame

class Ship:
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        # Load the ship image and get its rect/ Adjusted scale here, shit was massive 
        self.image = pygame.image.load('spaceship.png').convert_alpha()
        width = 80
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
        '''update ships pos based on movment flag
        Tweak values to adjust speed '''
        if self.moving_right:
            self.rect.x += 8
        if self.moving_left:
            self.rect.x -= 8
        if self.moving_up:
            self.rect.y -= 5
        if self.moving_down:
            self.rect.y += 5
        
#borders/ wrap around code
        if self.rect.x > 1200:
            self.rect.x = 0
        if self.rect.x < 0:
            self.rect.x = 1200
        if self.rect.y > 720:
            self.rect.y = 720
        if self.rect.y < 0:
            self.rect.y = 0


#not sure why onnly wraps when exit screen right 

        #THAT DONT WORK TEXTBOOK SLOP, I made it wrap around. gonna need to hard code stops for up and down    
        # if self.moving_right < self.screen_rect.right:
        #     self.x += self.settings.ship_speed
        # if self.moving_left and self.rect.left > 0:
        #     self.x -+ self.settings.ship_speed
        # self.rect.x = self.x


