import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: int, y: int, radius: int):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rotation = random.uniform(20, 50)
        velocity_1 = self.velocity.rotate(rotation)
        velocity_2 = self.velocity.rotate(rotation * -1)
        radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, radius)
        asteroid_1.velocity = velocity_1 * 1.2
        asteroid_2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid_2.velocity = velocity_2 * 1.2

    def update(self, dt: int):
        self.position += self.velocity * dt
