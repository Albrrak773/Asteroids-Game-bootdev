import pygame
from constants import *
from circleshape import CircleShape
from player import Player
def main():

    pygame.init()
    surf = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_HEIGHT/2, SCREEN_HEIGHT/2) 
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    running = True
    while running:

        # evnet handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # control
        player.update(dt)
        player.move(dt)
        
        # draw
        surf.fill(0)
        player.draw(surf)

                

        dt = clock.tick(60) / 1000
        pygame.display.flip() 


if __name__ == "__main__":
    main()
