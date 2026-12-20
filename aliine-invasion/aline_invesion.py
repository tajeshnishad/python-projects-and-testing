import sys
from setting import Settings
from ship import Ship

import pygame

class AlineInvasion:
    def __init__(self):
        pygame.init()    #initialises the background settings such as display,sound,fonts
        self.clock = pygame.time.Clock()   #creating a time 
        self.setting = Settings()

        self.screen = pygame.display.set_mode((self.setting.screen_width,self.setting.screen_length))    #Display Dimension
        pygame.display.set_caption("Alien Invasion")
        self.ship = Ship(self)

    def run_game(self):                 # game controlled by here
        while True:
            for event in pygame.event.get():  #fetches/returns a list of all events (keyboard, mouse, window)
                
                # inputs given inside these loop are actually where taks are performed
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.setting.big_colour)  #redraw the screen during each pass through the loop
            self.ship.blitme()
            pygame.display.flip()   # refreshes the screen to a new animation and erases the old screen / draws the most recently updated screen
            self.clock.tick(99)     # how many times these loop be running per seconds

if __name__ =="__main__":
    ai = AlineInvasion()
    ai.run_game()