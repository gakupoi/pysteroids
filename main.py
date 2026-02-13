import pygame
from constants import * 
from logger import log_state


def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        clock=pygame.time.Clock()
        dt = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
        pygame.Surface.fill(screen, "black")
        pygame.display.flip()
        dt = clock.tick(60)
        #print(dt) # this print frames per second in console

if __name__ == "__main__":
    main()
