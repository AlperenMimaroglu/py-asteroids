import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        angle = random.uniform(20, 50)
        first_rot = self.velocity.rotate(angle)
        second_rot = self.velocity.rotate(-angle)

        radius = self.radius - ASTEROID_MIN_RADIUS
        firstAsteroid = Asteroid(self.position.x, self.position.y, radius)
        firstAsteroid.velocity = first_rot * 1.2

        secondAsteroid = Asteroid(self.position.x, self.position.y, radius)
        secondAsteroid.velocity = second_rot * 1.2
