import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, UP, DOWN, LEFT, RIGHT
from snake import Snake
from food import Food
from score import Score
from renderer import Renderer


def new_game():
    snake = Snake()
    food = Food()
    food.spawn(set(snake.body))
    score = Score()
    return snake, food, score


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    renderer = Renderer(screen)

    snake, food, score = new_game()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.set_direction(UP)
                elif event.key == pygame.K_DOWN:
                    snake.set_direction(DOWN)
                elif event.key == pygame.K_LEFT:
                    snake.set_direction(LEFT)
                elif event.key == pygame.K_RIGHT:
                    snake.set_direction(RIGHT)
                elif event.key == pygame.K_r and not snake.alive:
                    snake, food, score = new_game()

        if snake.alive:
            snake.move()
            if snake.get_head() == food.position:
                snake.grow()
                score.add()
                food.spawn(set(snake.body))

        renderer.draw_grid()
        renderer.draw_food(food)
        renderer.draw_snake(snake)
        renderer.draw_score(score)

        if not snake.alive:
            renderer.draw_game_over(score)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
