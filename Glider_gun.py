import pygame
from copy import deepcopy

size = (700, 700)
FPS = 10  # Уменьшил FPS для лучшего наблюдения
width = height = 10
n = size[1] // width  # число квадратов

pygame.init()
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Game of Life - Glider Gun")
clock = pygame.time.Clock()

next_status = [[0 for i in range(n)] for i in range(n)]
current_status = [[0 for i in range(n)] for i in range(n)]

# Правильные координаты для пушки Госпера (Glider Gun)
glider_gun = [
    # Левый блок
    [1, 5], [1, 6], [2, 5], [2, 6],

    # Правая часть пушки
    [11, 5], [11, 6], [11, 7],
    [12, 4], [12, 8],
    [13, 3], [13, 9],
    [14, 3], [14, 9],
    [15, 6],
    [16, 4], [16, 8],
    [17, 5], [17, 6], [17, 7],
    [18, 6],

    # Левая часть пушки
    [21, 3], [21, 4], [21, 5],
    [22, 3], [22, 4], [22, 5],
    [23, 2], [23, 6],
    [25, 1], [25, 2], [25, 6], [25, 7],

    # Дополнительные элементы
    [35, 3], [35, 4],
    [36, 3], [36, 4]
]

# Размещаем пушку на поле (с небольшим смещением от края)
offset_x, offset_y = 10, 10
for x, y in glider_gun:
    pos_x, pos_y = x + offset_x, y + offset_y
    if 0 <= pos_x < n and 0 <= pos_y < n:
        current_status[pos_y][pos_x] = 1


def check_cell(current_status, x, y):
    count = 0
    for j in range(y - 1, y + 2):
        for i in range(x - 1, x + 2):
            if current_status[j][i] == 1:
                count += 1

    if current_status[y][x] == 1:
        count -= 1
        if count == 2 or count == 3:
            return 1
        return 0
    else:
        if count == 3:
            return 1
        return 0


running = True
paused = False
while running:
    screen.fill(pygame.Color('white'))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused
            elif event.key == pygame.K_r:  # Reset with R key
                current_status = [[0 for i in range(n)] for i in range(n)]
                for x, y in glider_gun:
                    pos_x, pos_y = x + offset_x, y + offset_y
                    if 0 <= pos_x < n and 0 <= pos_y < n:
                        current_status[pos_y][pos_x] = 1

    # Рисуем сетку
    for i in range(n):
        pygame.draw.line(screen, pygame.Color('gray'), (0, i * width), (700, i * width), 1)
        pygame.draw.line(screen, pygame.Color('gray'), (i * height, 0), (i * width, 700), 1)

    # Обновляем состояние только если не на паузе
    if not paused:
        next_status = [[0 for i in range(n)] for i in range(n)]

        for x in range(1, n - 1):
            for y in range(1, n - 1):
                if current_status[y][x] == 1:
                    pygame.draw.rect(screen, pygame.Color('blue'),
                                     (x * height + 1, y * height + 1, height - 2, height - 2))
                next_status[y][x] = check_cell(current_status, x, y)

        current_status = deepcopy(next_status)
    else:
        # Если на паузе, просто отрисовываем текущее состояние
        for x in range(n):
            for y in range(n):
                if current_status[y][x] == 1:
                    pygame.draw.rect(screen, pygame.Color('blue'),
                                     (x * height + 1, y * height + 1, height - 2, height - 2))

    # Отображаем статус паузы
    font = pygame.font.SysFont('Arial', 20)
    status_text = "PAUSED" if paused else "RUNNING"
    text_surface = font.render(status_text, True, pygame.Color('red'))
    screen.blit(text_surface, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()