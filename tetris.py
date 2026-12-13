import pygame
import random
pygame.init()

CELL = 30
COLS = 10
ROWS = 20
WIDTH = COLS*CELL
HEIGHT = ROWS*CELL

clock = pygame.time.Clock()
FPS = 5
fall_timer = 0
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game")
icon = pygame.image.load("icons/ico.png")
pygame.display.set_icon(icon)

SHAPES = {
    "O": [(0,0),(1,0),(0,1),(1,1)],
    "I": [(0,0),(1,0),(2,0),(3,0)],
    "T": [(0,0),(1,0),(2,0),(1,1)],
    "L": [(0,0),(0,1),(0,2),(1,2)],
    "S": [(1,0),(2,0),(0,1),(1,1)]
}
current_shape = "O"
current_cells = SHAPES[current_shape][:]
current_x = COLS//2 - 1
current_y = 0

field = [[0 for _ in range(COLS)] for _ in range(ROWS)]

def clear_lines(field):
    lines_cleared = 0
    for y in range(ROWS -1, -1, -1):
        if 0 not in field[y]:
            del field[y]
            field.insert(0, [0 for _ in range(COLS)])
            lines_cleared += 1
    return lines_cleared

def lock_shape(cells,x,y):
    for (cx,cy) in cells:
        nx = x + cx
        ny = y + cy
        if ny >= 0:
            field[ny][nx] = 1
def new_shape():
    global current_shape, current_cells, current_x, current_y
    current_shape = random.choice(list(SHAPES.keys()))
    current_cells = SHAPES[current_shape][:]
    current_x = COLS//2-1
    current_y = 0

def check_collision(cells, x, y):
    for (cx, cy) in cells:
        nx = x + cx
        ny = y + cy
        if nx < 0 or nx >= COLS or ny >= ROWS:
            return True
        if ny >= 0 and field[ny][nx] == 1:
            return True
    return False

def rotate_cells(cells):
    return[(cy,-cx) for (cx, cy) in cells]

score = 0
game_over = False
font = pygame.font.SysFont(None, 36)

COLORS = {
    "O": (255,255,0),
    "I": (0,255,255),
    "T": (128,0,128),
    "L": (255,165,0),
    "S": (0,255,0)
}

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                current_x -= 1
            elif event.key == pygame.K_RIGHT:
                current_x += 1
            elif event.key == pygame.K_DOWN:
                current_y += 1
            elif event.key == pygame.K_UP:
                rotated = rotate_cells(current_cells)
                if not check_collision(rotated, current_x, current_y):
                    current_cells = rotated

    screen.fill((0, 0, 0))

    for y in range(ROWS):
        for x in range(COLS):
            color = (40,40,40)
            if field[y][x] == 1:
                color = (255,0,0)
            pygame.draw.rect(screen, color,
                             (x*CELL, y*CELL, CELL, CELL), 1 if field[y][x] == 0 else 0)

    fall_timer+=1
    if fall_timer >= FPS:
        fall_timer = 0
        if not check_collision(current_cells,current_x,current_y + 1):
            current_y += 1
        else:
            lock_shape(current_cells,current_x,current_y)
            lines = clear_lines(field)
            score += lines * 100
            new_shape()
            if check_collision(current_cells, current_x, current_y):
                game_over = True
                running = False

    for (cx,cy) in current_cells:
        x = (current_x + cx) * CELL
        y = (current_y + cy) * CELL
        pygame.draw.rect(screen, COLORS[current_shape], (x,y,CELL,CELL))

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))
    pygame.display.flip()
    clock.tick(30)


pygame.quit()