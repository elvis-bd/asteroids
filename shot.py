import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, PLAYER_TURN_SPEED


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.position = pygame.Vector2(x, y)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    # def update(self, dt):
    # self.position += self.velocity * dt

    def update(self, dt):
        self.position += self.velocity * dt

    def collides_with(self, other):
        shot_pos = self.position
        ass_pos = other.position
        # print(ass_pos)
        # print(play_pos)
        # print(ass_pos.distance_to(play_pos))
        if shot_pos.distance_to(ass_pos) <= self.radius + other.radius:
            # print("hit")
            return True

        else:
            # print("no hit")
            return False
