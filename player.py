from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_ROTATION_SPEED, PLAYER_SPEED, BULLET_RADIUS, BULLET_SPEED, BULLET_COOLDOWN
import pygame
from bullet import Bullet
class Player(CircleShape):
    def __init__(self, x, y):
        self.rotation = 0
        self.reload_timer = 0
        super().__init__(x, y, PLAYER_RADIUS)

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, surf):
        pygame.draw.polygon(surf, "white", self.triangle(), 2)
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_d]):
            self.rotation += PLAYER_ROTATION_SPEED * dt

        if (keys[pygame.K_a]):
            self.rotation -= PLAYER_ROTATION_SPEED * dt

        self.reload_timer -= dt

    def move(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            w = 1
        else:
            w = 0
        if keys[pygame.K_s]:
            s = -1
        else:
            s = 0

        if keys[pygame.K_SPACE]:
            self.shoot()   
        forward = pygame.Vector2(0, w + s).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    def shoot(self):
        if self.reload_timer > 0:
            return
        b = Bullet(self.position.x, self.position.y, BULLET_RADIUS)
        b.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * BULLET_SPEED
        self.reload_timer = BULLET_COOLDOWN