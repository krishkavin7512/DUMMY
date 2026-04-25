import random
from constants import GRID_WIDTH, GRID_HEIGHT


class Food:
    def __init__(self):
        self.position = (0, 0)
        self.spawn(set())

    def spawn(self, occupied):
        available = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in occupied
        ]
        if available:
            self.position = random.choice(available)
