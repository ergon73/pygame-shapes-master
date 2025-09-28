"""
Класс Labyrinth для создания и управления лабиринтом на 5-м уровне
"""

import pygame
import random
from settings import *

class Labyrinth:
    """Класс для лабиринта 5-го уровня"""
    
    def __init__(self):
        """Инициализация лабиринта"""
        self.walls = []
        self.corridor_width = LABYRINTH_MAX_CORRIDOR
        self.active = False
    
    def generate(self, corridor_width=None):
        """
        Генерирует простую "трубу" с входом сверху и выходом снизу
        
        Args:
            corridor_width: ширина коридора между стенами
        """
        self.walls.clear()
        
        if corridor_width is None:
            # Случайная ширина коридора
            self.corridor_width = random.randint(LABYRINTH_MIN_CORRIDOR, LABYRINTH_MAX_CORRIDOR)
        else:
            self.corridor_width = corridor_width
        
        zone = LABYRINTH_ZONE_RECT
        
        # Создаем вертикальную "трубу" с узкими проходами
        wall_height = 20  # Высота стенок трубы
        pipe_height = 120  # Высота внутренней части трубы
        passage_width = 180  # Ширина проходов (увеличена для больших фигур 160x160)
        
        # Вычисляем позицию трубы по центру
        pipe_y = zone.y + (zone.height - pipe_height - 2 * wall_height) // 2
        
        # Вычисляем позицию центрального прохода
        center_x = zone.centerx
        passage_start_x = center_x - passage_width // 2
        passage_end_x = center_x + passage_width // 2
        
        # Верхняя стенка трубы (с центральным проходом)
        # Левая часть верхней стенки
        self.walls.append(pygame.Rect(zone.x, pipe_y, passage_start_x - zone.x, wall_height))
        # Правая часть верхней стенки  
        self.walls.append(pygame.Rect(passage_end_x, pipe_y, zone.x + zone.width - passage_end_x, wall_height))
        
        # Нижняя стенка трубы (с центральным проходом)
        # Левая часть нижней стенки
        self.walls.append(pygame.Rect(zone.x, pipe_y + wall_height + pipe_height, 
                                    passage_start_x - zone.x, wall_height))
        # Правая часть нижней стенки
        self.walls.append(pygame.Rect(passage_end_x, pipe_y + wall_height + pipe_height, 
                                    zone.x + zone.width - passage_end_x, wall_height))
        
        # Боковые стенки лабиринта (левая и правая)
        # Левая стенка (от верхней до нижней стенки)
        self.walls.append(pygame.Rect(zone.x, pipe_y, wall_height, pipe_height + 2 * wall_height))
        # Правая стенка (от верхней до нижней стенки)
        self.walls.append(pygame.Rect(zone.x + zone.width - wall_height, pipe_y, 
                                    wall_height, pipe_height + 2 * wall_height))
        
        # Внутренняя часть трубы остается свободной для прохода фигур
        self.active = True
    
    def draw(self, surface):
        """Отрисовывает стены лабиринта"""
        if not self.active:
            return
        
        # Рисуем фон зоны лабиринта
        pygame.draw.rect(surface, LABYRINTH_ZONE_COLOR, LABYRINTH_ZONE_RECT)
        
        # Рисуем стены
        for wall in self.walls:
            pygame.draw.rect(surface, LABYRINTH_WALL_COLOR, wall)
        
        # Рисуем подсказки входа и выхода (отключено - игрок должен догадаться)
        # self._draw_entrance_exit_hints(surface)
    
    def _draw_entrance_exit_hints(self, surface):
        """Рисует подсказки входа и выхода трубы"""
        zone = LABYRINTH_ZONE_RECT
        
        # Цвет для стрелок
        arrow_color = (100, 100, 100)  # Серый цвет
        
        # Вычисляем позиции проходов
        wall_height = 20
        pipe_height = 120
        pipe_y = zone.y + (zone.height - pipe_height - 2 * wall_height) // 2
        passage_width = 180  # Ширина проходов (увеличена для больших фигур 160x160)
        center_x = zone.centerx
        passage_start_x = center_x - passage_width // 2
        passage_end_x = center_x + passage_width // 2
        
        # Стрелка входа (сверху по центру)
        entrance_x = center_x
        entrance_y = pipe_y - 10
        self._draw_arrow(surface, arrow_color, entrance_x, entrance_y, "down")
        
        # Стрелка выхода (снизу по центру)
        exit_x = center_x
        exit_y = pipe_y + wall_height + pipe_height + 10
        self._draw_arrow(surface, arrow_color, exit_x, exit_y, "up")
    
    def _draw_arrow(self, surface, color, x, y, direction):
        """Рисует стрелку в указанном направлении"""
        arrow_size = 8
        
        if direction == "down":
            # Стрелка вниз
            points = [
                (x, y - arrow_size),
                (x - arrow_size, y),
                (x + arrow_size, y)
            ]
        elif direction == "up":
            # Стрелка вверх
            points = [
                (x, y + arrow_size),
                (x - arrow_size, y),
                (x + arrow_size, y)
            ]
        else:
            return
        
        pygame.draw.polygon(surface, color, points)
    
    def check_collision(self, shape_rect):
        """
        Проверяет столкновение фигуры со стенами
        
        Args:
            shape_rect: прямоугольник фигуры
            
        Returns:
            True если есть столкновение, False иначе
        """
        if not self.active:
            return False
        
        # Проверяем столкновение со всеми стенами
        collision = shape_rect.collidelist(self.walls) != -1
        
        # Отладочная информация
        if collision:
            print(f"Столкновение! Фигура: {shape_rect}, Стены: {len(self.walls)}")
            for i, wall in enumerate(self.walls):
                if shape_rect.colliderect(wall):
                    print(f"  Столкновение со стеной {i}: {wall}")
        
        return collision
    
    def deactivate(self):
        """Деактивирует лабиринт"""
        self.active = False
        self.walls.clear()
    
    def change_corridor_width(self):
        """Изменяет ширину коридора после успешного прохождения"""
        # Уменьшаем ширину ворот на 5 пикселей, но не меньше минимума
        new_width = max(self.corridor_width - 5, LABYRINTH_MIN_CORRIDOR)
        self.generate(new_width)
