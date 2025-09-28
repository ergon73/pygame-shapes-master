"""
Файл настроек и констант для игры "Мастер Фигур"
Содержит все основные параметры игры
"""

import pygame

# Инициализация Pygame для использования Rect
pygame.init()

# ========== РАЗМЕРЫ ОКНА ==========
WIDTH = 1000
HEIGHT = 800
WINDOW_SIZE = (WIDTH, HEIGHT)
FPS = 60

# ========== ЦВЕТА (RGB) ==========
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (220, 50, 50)
GREEN = (50, 200, 50)
BLUE = (50, 100, 220)
YELLOW = (240, 200, 50)
ORANGE = (255, 150, 50)
PURPLE = (150, 50, 200)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)

# Фоновые цвета для зон
BACKGROUND_COLOR = (240, 240, 245)
TOP_ZONE_COLOR = (230, 230, 235)
BOTTOM_ZONE_COLOR = (220, 220, 225)
LABYRINTH_ZONE_COLOR = (210, 210, 215)

# ========== ПАРАМЕТРЫ ФИГУР ==========
# Угол поворота при клике (градусы)
ROTATION_STEP = 45

# Размеры фигур
SIZES = {
    'small': (35, 35),   # Маленький - уменьшен
    'medium': (55, 55),  # Средний - оставлен
    'large': (80, 80)    # Большой - увеличен
}

# Соотношение для овала (длина к ширине)
OVAL_SIZE_RATIO = 1.6

# Толщина контура фигур
SHAPE_OUTLINE_WIDTH = 3

# ========== ИГРОВЫЕ ЗОНЫ ==========
# Верхняя зона для перетаскиваемых фигур
TOP_ZONE_RECT = pygame.Rect(50, 50, WIDTH - 100, HEIGHT // 3)

# Нижняя зона для целевых фигур
BOTTOM_ZONE_RECT = pygame.Rect(50, HEIGHT - HEIGHT // 3 - 50, WIDTH - 100, HEIGHT // 3)

# Центральная зона для лабиринта (уровень 5)
LABYRINTH_ZONE_RECT = pygame.Rect(50, HEIGHT // 2 - 100, WIDTH - 100, 200)

# ========== ПАРАМЕТРЫ УРОВНЕЙ ==========
# Количество фигур на каждом уровне
SHAPES_PER_LEVEL = {
    1: 4,  # Только формы
    2: 5,  # Формы + цвета
    3: 6,  # Формы + цвета + размеры (маленький, средний, большой)
    4: 6,  # + вращение
    5: 7   # + лабиринт
}

# Типы фигур для каждого уровня
SHAPE_TYPES = {
    1: ['square', 'circle', 'triangle', 'rectangle'],
    2: ['square', 'circle', 'triangle', 'rectangle'],
    3: ['square', 'circle', 'triangle', 'rectangle'],
    4: ['diamond', 'oval', 'triangle', 'rectangle'],  # diamond вместо square для вращения
    5: ['diamond', 'oval', 'triangle', 'rectangle']   # diamond вместо square для вращения
}

# Цвета для уровней
LEVEL_COLORS = {
    1: [BLUE],  # Один цвет
    2: [RED, GREEN, BLUE, YELLOW, ORANGE],
    3: [RED, GREEN, BLUE, YELLOW, ORANGE, PURPLE],
    4: [RED, GREEN, BLUE, YELLOW, ORANGE, PURPLE],
    5: [RED, GREEN, BLUE, YELLOW, ORANGE, PURPLE, BLACK]
}

# ========== ПАРАМЕТРЫ ЛАБИРИНТА ==========
LABYRINTH_WALL_COLOR = DARK_GRAY
LABYRINTH_WALL_WIDTH = 10
LABYRINTH_MIN_CORRIDOR = 50
LABYRINTH_MAX_CORRIDOR = 120

# ========== ТЕКСТ И UI ==========
FONT_SIZE_TITLE = 48
FONT_SIZE_INFO = 32
FONT_SIZE_SMALL = 24

# Сообщения для уровней
LEVEL_TITLES = {
    1: "Уровень 1: Знакомство с Формами",
    2: "Уровень 2: Палитра Цветов", 
    3: "Уровень 3: Три Размера",
    4: "Уровень 4: Искусство Вращения",
    5: "Уровень 5: Лабиринт Мастера"
}

LEVEL_HINTS = {
    1: "Перетащи фигуры на их места",
    2: "Совмести фигуры по форме и цвету",
    3: "Обрати внимание на размеры: маленький, средний, большой!",
    4: "Клик - повернуть, тащи - переместить",
    5: "Проведи фигуры через лабиринт!"
}
