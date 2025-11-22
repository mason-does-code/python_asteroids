import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.radius = SHOT_RADIUS

    def draw(self, screen):
        self.screen = screen
        color = "white"
        radius = SHOT_RADIUS
        pygame.draw.circle(screen, color,self.position, radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt