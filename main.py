import pygame
from constants import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from bullet import Bullet
from sys import exit
def main():

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    bullets = pygame.sprite.Group()


    Asteroid.containers = (updatable, drawable, asteroids)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Bullet.containers = (updatable, drawable, bullets)


    pygame.init()
    surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_HEIGHT/2, SCREEN_HEIGHT/2) 
    asteroid_feild = AsteroidField()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    running = True
    while running:

        # evnet handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # update
        updatable.update(dt)
        player.move(dt)

        for asteroid in asteroids:
            if asteroid.isColliding(player):
                print("Game Over")
                exit(0)

        for asteroid in asteroids:
            for bullet in bullets:
                if asteroid.isColliding(bullet):
                    asteroid.split(asteroid_feild)
                    bullet.kill()
        
        # draw
        surf.fill(0)
        for obj in drawable:
            obj.draw(surf)

        dt = clock.tick(60) / 1000
        pygame.display.flip() 


if __name__ == "__main__":
    main()