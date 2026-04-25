import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, MAX_FPS, SPEED_INCREMENT, UP, DOWN, LEFT, RIGHT
from snake import Snake
from food import Food
from score import Score
from renderer import Renderer
from particle import ParticleSystem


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
    particles = ParticleSystem()
    running = True
    started = False
    current_fps = FPS

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.set_direction(UP)
                    started = True
                elif event.key == pygame.K_DOWN:
                    snake.set_direction(DOWN)
                    started = True
                elif event.key == pygame.K_LEFT:
                    snake.set_direction(LEFT)
                    started = True
                elif event.key == pygame.K_RIGHT:
                    snake.set_direction(RIGHT)
                    started = True
                elif event.key == pygame.K_r and not snake.alive:
                    snake, food, score = new_game()
                    current_fps = FPS
                    started = False

        if snake.alive and started:
            snake.move()
            if snake.get_head() == food.position:
                fx, fy = food.position
                particles.emit(fx, fy, (220, 50, 50))
                snake.grow()
                score.add()
                food.spawn(set(snake.body))
                current_fps = min(current_fps + SPEED_INCREMENT, MAX_FPS)

        renderer.draw_grid()
        renderer.draw_food(food)
        renderer.draw_snake(snake)
        particles.update_and_draw(screen)
        renderer.draw_score(score)

        if not snake.alive:
            renderer.draw_game_over(score)
        elif not started:
            renderer.draw_start_screen()

        pygame.display.flip()
        clock.tick(current_fps)

    pygame.quit()


if __name__ == "__main__":
    main()
