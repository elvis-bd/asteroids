import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from shot import Shot
from logger import log_state
from logger import log_event
from asteroidfield import AsteroidField
from asteroid import Asteroid
import sys


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # initailze game clock
    clock = pygame.time.Clock()
    dt = 0  # delta time

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    # print(updatable)
    # print(drawable)
    # print(asteroids)

    # test shot for logging purposes
    # player.shoot()

    # log_state()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        keys = pygame.key.get_pressed()
        # print("A in main?", keys[pygame.K_a])
        # player.update(dt)

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Gamer over!")
                sys.exit()

            for shot in shots:
                if shot.collides_with(asteroid):
                    shot.kill()
                    asteroid.split()
                    log_event("asteroid_shot")

        screen.fill("black")

        for object in drawable:
            object.draw(screen)
        # player.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000

        # print("Asteroid count:", len(asteroids))


if __name__ == "__main__":
    main()
