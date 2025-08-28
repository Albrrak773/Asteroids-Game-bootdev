from circleshape import CircleShape
import pygame

class Bullet(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surf):
        pygame.draw.circle(surf, "white", self.position, self.radius, 2)        
    
    def update(self, dt):
        self.position += self.velocity * dt
