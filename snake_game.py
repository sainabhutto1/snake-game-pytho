import pygame
import random
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Advanced Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 180, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()

# Snake
BLOCK = 10
speed = 10

# Fonts
font = pygame.font.SysFont("arial", 25)
big_font = pygame.font.SysFont("arial", 40)

# Sounds
#eat_sound = pygame.mixer.Sound("eat.mp3")
#gameover_sound = pygame.mixer.Sound("gameover.wav")
#pygame.mixer.music.load("bg.mp3")
#pygame.mixer.music.play(-1)  # loop forever

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, DARK_GREEN, (*block, BLOCK, BLOCK))
        pygame.draw.rect(screen, GREEN, (*block, BLOCK, BLOCK), 1)  # outline


def draw_food(x, y):
    pygame.draw.circle(screen, RED, (x + BLOCK // 2, y + BLOCK // 2), BLOCK // 2)


def show_info(score, level):
    text = font.render(f"Score: {score}  Level: {level}", True, WHITE)
    screen.blit(text, [10, 10])


def pause_game():
    paused = True
    pause_text = big_font.render("Paused", True, WHITE)

    while paused:
        screen.blit(pause_text, [WIDTH//3, HEIGHT//3])
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    paused = False


def game_loop():
    global speed

    x, y = WIDTH // 2, HEIGHT // 2
    dx, dy = 0, 0

    snake = []
    length = 1

    food_x = random.randrange(0, WIDTH, BLOCK)
    food_y = random.randrange(0, HEIGHT, BLOCK)

    game_over = False

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx, dy = -BLOCK, 0
                elif event.key == pygame.K_RIGHT:
                    dx, dy = BLOCK, 0
                elif event.key == pygame.K_UP:
                    dx, dy = 0, -BLOCK
                elif event.key == pygame.K_DOWN:
                    dx, dy = 0, BLOCK
                elif event.key == pygame.K_p:
                    pause_game()

        x += dx
        y += dy

        # Collision with wall
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            #gameover_sound.play()
            break

        screen.fill(BLACK)

        draw_food(food_x, food_y)

        snake.append([x, y])
        if len(snake) > length:
            del snake[0]

        # Self collision
        for block in snake[:-1]:
            if block == [x, y]:
                #gameover_sound.play()
                game_over = True

        draw_snake(snake)

        score = length - 1
        level = score // 5 + 1

        # Increase speed with level
        speed = 10 + level * 2

        show_info(score, level)

        pygame.display.update()

        # Food collision
        if x == food_x and y == food_y:
            #eat_sound.play()
            food_x = random.randrange(0, WIDTH, BLOCK)
            food_y = random.randrange(0, HEIGHT, BLOCK)
            length += 1

        clock.tick(speed)

    # Game Over Screen
    screen.fill(BLACK)
    over_text = big_font.render("Game Over", True, RED)
    screen.blit(over_text, [WIDTH//3, HEIGHT//3])
    pygame.display.update()

    pygame.time.wait(2000)
    pygame.quit()
    sys.exit()


game_loop()