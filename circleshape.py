import pygame
from constants import LINE_WIDTH


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        ass_pos = self.position
        play_pos = other.position
        # print(ass_pos)
        # print(play_pos)
        # print(ass_pos.distance_to(play_pos))
        if ass_pos.distance_to(play_pos) <= self.radius + other.radius:
            # print("hit")
            return True

        else:
            # print("no hit")
            return False
