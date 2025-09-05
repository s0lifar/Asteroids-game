import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = 0
    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        pts = [(int(p.x), int(p.y)) for p in self.triangle()]
        pygame.draw.polygon(screen, "white",self.triangle(),1)
    def rotate(self, dt):
        # python
        if abs(PLAYER_TURN_SPEED * dt) > 0.05:
            self.rotation += (PLAYER_TURN_SPEED * dt)
    def update(self, events, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        self.cooldown = max(0.0, self.cooldown - dt)
        for e in events:
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE and self.cooldown <= 0.0:
                self.shoot()
                self.cooldown = PLAYER_SHOOT_COOLDOWN
        if keys[pygame.K_SPACE] and self.cooldown <= 0:
            self.shoot()
            self.cooldown = PLAYER_SHOOT_COOLDOWN
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    def shoot(self):
        new_shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        v = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        new_shot.velocity = v
def wrap_position(position, SCREEN_WIDTH, SCREEN_HEIGHT):
    x, y = position
    x %= SCREEN_WIDTH
    y %= SCREEN_HEIGHT
    return pygame.Vector2(x,y)
