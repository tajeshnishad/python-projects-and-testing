import sys

import pygame

class AlineInvasion:
    def __init__(self):
        pygame.init()    #initialises the background settings such as display,sound,fonts
        self.clock = pygame.time.Clock()   #creating a time 

        self.screen = pygame.display.set_mode((600,800))    #Display Dimension
        pygame.display.set_caption("Aline Invasion")
        self.big_color = (230,230,230)  # set the background colour

    def run_game(self):                 # game controlled by here
        while True:
            for event in pygame.event.get():  #fetches/returns a list of all events (keyboard, mouse, window)
                
                # inputs given inside these loop are actually where taks are performed
                if event.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.big_color)  #redraw the screen during each pass through the loop

            pygame.display.flip()   # refreshes the screen to a new animation and erases the old screen / draws the most recently updated screen
            self.clock.tick(99)     # how many times these loop be running per seconds

if __name__ =="__main__":
    ai = AlineInvasion()
    ai.run_game()