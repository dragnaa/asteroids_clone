import pygame
from player import player
from constants import SCREEN_HEIGHT,SCREEN_WIDTH

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fpsClock = pygame.time.Clock()
    dt = 0
    player1 = player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while True:
        # Allows player to quit using close button breaking infinite loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # Draws black screen, refreshes with flip
        screen.fill("black")

        player1.draw(screen)
        player1.update(dt)

        # This does a thing that actually refreshes the screen
        pygame.display.flip()
        
        # Sets delta time with result of tick / 1000, and also ticks 
        dt = fpsClock.tick(60) / 1000

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
