import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        log_event("asteroid_split")
        self.kill()
        angle = random.uniform(20, 50)

        new_vec1 = self.velocity.rotate(angle)
        new_vec2 = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        first_asteroid = Asteroid(self.position.x - 20, self.position.y - 20, new_radius)
        second_asteroid = Asteroid(self.position.x + 20 , self.position.y + 20, new_radius)

        first_asteroid.velocity = new_vec1 * 1.2

        second_asteroid.velocity = new_vec2 * 1.2

