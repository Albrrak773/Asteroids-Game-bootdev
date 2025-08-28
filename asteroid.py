from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS, ASTEROID_KINDS
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    

    def draw(self, surf):
        pygame.draw.circle(surf, "white", self.position, self.radius, 2)        
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self, asteroids_field):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            self.radius -= ASTEROID_MIN_RADIUS
            angle = random.uniform(20, 50)
            speed = 1.2
            asteroids_field.spawn(self.radius, self.position,  self.velocity.rotate(angle) * speed)
            asteroids_field.spawn(self.radius, self.position, self.velocity.rotate(-angle) * speed)

