import sys
import pygame
from constants import *
from player import Player, wrap_position
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
def main():
    pygame.init()
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = shots
    Asteroid.containers = (asteroids, updatables, drawables)
    AsteroidField.containers = updatables
    asteroid_field = AsteroidField()
    Player.containers = (updatables, drawables)
    spaceship = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    clock = pygame.time.Clock()
    dt = 0
    #frame = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.DOUBLEBUF)
    #print("INIT: groups", len(updatables), len(drawables), len(asteroids))
    #print("INIT: updatables contains:", [type(s).__name__ for s in updatables])
    while True:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(120)/1000
        updatables.update(events, dt)
        shots.update(events,dt)
        screen.fill((0,0,0))
        for s in shots:
            s.draw(screen)
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collision_detection(shot):
                    shot.kill()
                    asteroid.split()
        for asteroid in asteroids:
            if asteroid.collision_detection(spaceship):
                print("Game over!")
                sys.exit()
        spaceship.position = wrap_position(spaceship.position, SCREEN_WIDTH, SCREEN_HEIGHT)
        for drawing in drawables:
            drawing.draw(screen)
        pygame.display.flip()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen eight: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
