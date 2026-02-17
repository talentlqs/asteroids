import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
from circleshape import CircleShape
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)


    def draw(self, screen):
        #pygame.draw.circle(screen, "white", (self.x, self.y), self.radius, LINE_WIDTH)
        # Convert to int right in the call
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand_angle = random.uniform(20, 50)
            new_vect1 = self.velocity.rotate(rand_angle)
            new_vect2 = self.velocity.rotate(-rand_angle)

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            astroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            astroid2 = Asteroid(self.position.x, self.position.y, new_radius)

            astroid1.velocity = new_vect1 * 1.2
            astroid2.velocity = new_vect2 * 1.2
