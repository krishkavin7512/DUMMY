from collections import deque
from constants import UP, DOWN, LEFT, RIGHT, GRID_WIDTH, GRID_HEIGHT


class Snake:
    def __init__(self):
        self.body = deque([(GRID_WIDTH // 2, GRID_HEIGHT // 2)])
        self.direction = RIGHT
        self.grow_pending = 0
        self.alive = True

    def set_direction(self, new_dir):
        opposites = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def move(self):
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])

        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            self.alive = False
            return

        if new_head in self.body:
            self.alive = False
            return

        self.body.appendleft(new_head)

        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending += 1

    def get_head(self):
        return self.body[0]
