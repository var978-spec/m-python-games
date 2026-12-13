import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("snake")

SIZE = 20
snake = [(100, 100), (80, 100), (60, 100)]
direction = "RIGHT"
score = 0

font = pygame.font.SysFont(None, 36)

def create_food():
    while True:
        x = random.randint(0, (WIDTH - SIZE) // SIZE) * SIZE
        y = random.randint(0, (HEIGHT - SIZE) // SIZE) * SIZE
        if (x, y) not in snake:
            return (x, y)

food = create_food()

clock = pygame.time.Clock()
FPS = 10
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    head_x, head_y = snake[0]
    if direction == "RIGHT":
        new_head = (head_x + SIZE, head_y)
    elif direction == "LEFT":
        new_head = (head_x - SIZE, head_y)
    elif direction == "UP":
        new_head = (head_x, head_y - SIZE)
    elif direction == "DOWN":
        new_head = (head_x, head_y + SIZE)

    # Проход сквозь стены
    if new_head[0] < 0:
        new_head = (WIDTH - SIZE, new_head[1])
    elif new_head[0] >= WIDTH:
        new_head = (0, new_head[1])
    elif new_head[1] < 0:
        new_head = (new_head[0], HEIGHT - SIZE)
    elif new_head[1] >= HEIGHT:
        new_head = (new_head[0], 0)

    # Столкновение с собой
    if new_head in snake:
        running = False

    snake.insert(0, new_head)

    if new_head == food:
        score += 1
        food = create_food()
    else:
        snake.pop()

    screen.fill((0, 0, 0))
    for segment in snake:
        x, y = segment
        pygame.draw.rect(screen, (255, 0, 0), (x, y, SIZE, SIZE))
    pygame.draw.rect(screen, (0, 255, 0), (food[0], food[1], SIZE, SIZE))

    score_text = font.render(f"Счёт: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()