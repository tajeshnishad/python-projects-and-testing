import pygame
import sys
from settings import Setting


class PongGame:

    def __init__(self):
        pygame.init()

        self.setting = Setting()
        self.clock = pygame.time.Clock()

        self.screen = pygame.display.set_mode((self.setting.screen_widht, self.setting.scree_length))
        pygame.display.set_caption("Pong Window")

    def run_game(self):
        while True:
            for events in pygame.event.get():
                if events.type == pygame.QUIT:
                    sys.exit()

            self.screen.fill(self.setting.screen_color)

            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    pg = PongGame()
    pg.run_game()