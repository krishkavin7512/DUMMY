import random
import pygame
from constants import CELL_SIZE


class Particle:
    def __init__(self, x, y, color):
        self.x = x * CELL_SIZE + CELL_SIZE // 2
        self.y = y * CELL_SIZE + CELL_SIZE // 2
        self.color = color
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.life = 1.0
        self.decay = random.uniform(0.05, 0.12)
        self.radius = random.randint(2, 5)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= self.decay
        self.vy += 0.15

    def draw(self, surface):
        alpha = max(0, int(self.life * 255))
        color = (*self.color[:3], alpha)
        temp = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(temp, color, (self.radius, self.radius), self.radius)
        surface.blit(temp, (int(self.x) - self.radius, int(self.y) - self.radius))

    def is_dead(self):
        return self.life <= 0


class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color, count=12):
        for _ in range(count):
            self.particles.append(Particle(x, y, color))

    def update_and_draw(self, surface):
        self.particles = [p for p in self.particles if not p.is_dead()]
        for p in self.particles:
            p.update()
            p.draw(surface)
