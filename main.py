import pygame
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import SCREEN_HEIGHT,SCREEN_WIDTH

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    fpsClock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 30)
    text_surface = font.render("GAME OVER!", True, (255, 255, 255))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    dt = 0
    Player.containers = (updatable,drawable)
    player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    asteroidfield1 = AsteroidField()

    Shot.containers = (updatable,drawable,shots)

    while True:
        # Allows player to quit using close button breaking infinite loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # Draws black screen, refreshes with flip
        screen.fill("black")

        for drawn in drawable:
            drawn.draw(screen)
        
        updatable.update(dt)

        # Detect collisions
        for asteroid in asteroids:
            if player1.checkcollide(asteroid):
                screen.blit(text_surface, (600, 360))
                pygame.display.flip()
                pygame.time.wait(2000)
                return
            for shot in shots:
                if asteroid.checkcollide(shot):
                    shot.kill()
                    asteroid.split()

        # This does a thing that actually refreshes the screen
        pygame.display.flip()
        
        # Sets delta time with result of tick / 1000, and also ticks 
        dt = fpsClock.tick(60) / 1000

if __name__ == "__main__":
    main()
