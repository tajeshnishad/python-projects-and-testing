import sys

import pygame

class AlineInvasion:
    def __init__(self):
        pygame.init()    #initialises the background settings such as display,sound,fonts
        self.clock = pygame.time.Clock()

        self.screen = pygame.display.set_mode((1200,800))    #Display Dimension
        pygame.display.set_caption("Aline Invasion")

    def run_game(self):                 # game controlled by here
        while True:
            for event in pygame.event.get():  #fetches/returns a list of all events (keyboard, mouse, window)
                
                # inputs given inside these loop are actually where taks are performed
                if event.type == pygame.QUIT:
                    sys.exit()

            pygame.display.flip()   # refreshes the screen to a new animation and erases the old screen / draws the most recently updated screen
            self.clock.tick(99)

if __name__ =="__main__":
    ai = AlineInvasion()
    ai.run_game()