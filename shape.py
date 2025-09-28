"""
Класс Shape для представления геометрических фигур
"""

import pygame
import math
from settings import *

class Shape:
    """Класс для всех игровых фигур"""
    
    def __init__(self, x, y, shape_type, color, size_name, orientation=None):
        """
        Инициализация фигуры
        
        Args:
            x, y: начальные координаты
            shape_type: тип фигуры ('square', 'circle', 'triangle', 'rectangle', 'oval')
            color: цвет фигуры (RGB кортеж)
            size_name: размер ('small' или 'large')
            orientation: начальный угол поворота в градусах
        """
        self.shape_type = shape_type
        self.color = color
        self.size_name = size_name
        self.size = SIZES[size_name]
        self.orientation = orientation
        
        # Создаем поверхность для фигуры
        # Делаем ее больше для учета вращения
        max_dim = max(self.size[0], self.size[1]) * 2
        self.image = pygame.Surface((max_dim, max_dim), pygame.SRCALPHA)
        
        # Хитбокс фигуры
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Сохраняем начальную позицию для возврата
        self.original_pos = (x, y)
        
        # Флаги состояния
        self.is_dragging = False
        self.is_matched = False
        
        # Смещение при перетаскивании
        self.drag_offset_x = 0
        self.drag_offset_y = 0
        
        # Отрисовываем фигуру
        self._update_image()
    
    def _update_image(self):
        """Обновляет изображение фигуры с учетом поворота"""
        # Очищаем поверхность
        self.image.fill((0, 0, 0, 0))
        
        # Создаем временную поверхность для отрисовки
        temp_surface = pygame.Surface(self.size, pygame.SRCALPHA)
        temp_surface.fill((0, 0, 0, 0))
        
        # Центр временной поверхности
        center_x = self.size[0] // 2
        center_y = self.size[1] // 2
        
        # Рисуем фигуру на временной поверхности
        if self.shape_type == 'square':
            pygame.draw.rect(temp_surface, self.color, 
                           (0, 0, self.size[0], self.size[1]))
            pygame.draw.rect(temp_surface, BLACK,
                           (0, 0, self.size[0], self.size[1]), 
                           SHAPE_OUTLINE_WIDTH)
        
        elif self.shape_type == 'circle':
            radius = min(self.size[0], self.size[1]) // 2
            pygame.draw.circle(temp_surface, self.color,
                             (center_x, center_y), radius)
            pygame.draw.circle(temp_surface, BLACK,
                             (center_x, center_y), radius,
                             SHAPE_OUTLINE_WIDTH)
        
        elif self.shape_type == 'triangle':
            # Вычисляем вершины треугольника
            points = [
                (center_x, 5),  # Верхняя вершина
                (5, self.size[1] - 5),  # Левая нижняя
                (self.size[0] - 5, self.size[1] - 5)  # Правая нижняя
            ]
            pygame.draw.polygon(temp_surface, self.color, points)
            pygame.draw.polygon(temp_surface, BLACK, points, SHAPE_OUTLINE_WIDTH)
        
        elif self.shape_type == 'rectangle':
            rect_height = self.size[1] * 0.6
            rect_y = (self.size[1] - rect_height) // 2
            pygame.draw.rect(temp_surface, self.color,
                           (0, rect_y, self.size[0], rect_height))
            pygame.draw.rect(temp_surface, BLACK,
                           (0, rect_y, self.size[0], rect_height),
                           SHAPE_OUTLINE_WIDTH)
        
        elif self.shape_type == 'oval':
            # Рисуем овал (эллипс)
            oval_width = self.size[0]
            oval_height = int(self.size[1] / OVAL_SIZE_RATIO)
            oval_y = (self.size[1] - oval_height) // 2
            pygame.draw.ellipse(temp_surface, self.color,
                              (0, oval_y, oval_width, oval_height))
            pygame.draw.ellipse(temp_surface, BLACK,
                              (0, oval_y, oval_width, oval_height),
                              SHAPE_OUTLINE_WIDTH)
        
        elif self.shape_type == 'diamond':
            # Рисуем ромб (диамант)
            diamond_size = min(self.size[0], self.size[1]) // 2
            points = [
                (center_x, center_y - diamond_size),  # Верхняя вершина
                (center_x + diamond_size, center_y),  # Правая вершина
                (center_x, center_y + diamond_size),  # Нижняя вершина
                (center_x - diamond_size, center_y)   # Левая вершина
            ]
            pygame.draw.polygon(temp_surface, self.color, points)
            pygame.draw.polygon(temp_surface, BLACK, points, SHAPE_OUTLINE_WIDTH)
        
        # Применяем поворот
        if self.orientation is not None and self.orientation != 0:
            temp_surface = pygame.transform.rotate(temp_surface, -self.orientation)
        
        # Размещаем повернутую фигуру в центре основной поверхности
        temp_rect = temp_surface.get_rect()
        temp_rect.center = (self.image.get_width() // 2, self.image.get_height() // 2)
        self.image.blit(temp_surface, temp_rect)
        
        # Добавляем метку ориентации на основную поверхность (только для уровней 4-5)
        self._draw_orientation_marker(self.image, self.image.get_width() // 2, self.image.get_height() // 2)
    
    def _draw_orientation_marker(self, surface, center_x, center_y):
        """Рисует метку ориентации прямо на фигуре (только для уровней 4-5)"""
        # Метки ориентации нужны только на уровнях с вращением (4-5)
        # Проверяем, есть ли target_orientation (устанавливается только на уровнях 4-5)
        if not hasattr(self, 'target_orientation'):
            return  # Не рисуем метки на уровнях без вращения (1-3)
            
        # Определяем ориентацию для отображения
        hint_orientation = None
        if hasattr(self, 'orientation') and self.orientation is not None:
            # Для всех фигур - показываем их текущую ориентацию
            hint_orientation = self.orientation
            
        if hint_orientation is not None:
            # Рисуем метку ориентации на фигуре
            import math
            angle_rad = math.radians(hint_orientation)
            
            # Размер и позиция стрелки
            arrow_size = 12  # Увеличиваем размер для лучшей видимости
            offset = 20  # Увеличиваем расстояние от центра фигуры
            
            # Вычисляем позицию стрелки
            arrow_x = center_x + offset * math.cos(angle_rad)
            arrow_y = center_y - offset * math.sin(angle_rad)  # Отрицательный, так как Y растет вниз
            
            # Рисуем простой круг-метку (более заметный)
            pygame.draw.circle(surface, RED, (int(arrow_x), int(arrow_y)), arrow_size)
            pygame.draw.circle(surface, WHITE, (int(arrow_x), int(arrow_y)), arrow_size, 2)
    
    def draw(self, surface):
        """Отрисовывает фигуру на экране"""
        if not self.is_matched or self.is_dragging:
            surface.blit(self.image, self.rect)
    
    def draw_orientation_hint(self, surface):
        """Отрисовывает подсказку ориентации жирной точкой"""
        # Определяем ориентацию для отображения
        hint_orientation = None
        if hasattr(self, 'target_orientation') and self.target_orientation is not None:
            # Для перетаскиваемых фигур - показываем целевую ориентацию
            hint_orientation = self.target_orientation
        elif hasattr(self, 'orientation') and self.orientation is not None:
            # Для целевых фигур - показываем их ориентацию
            hint_orientation = self.orientation
            
        if hint_orientation is not None:
            # Рисуем жирную точку, показывающую требуемую ориентацию
            center_x = self.rect.centerx
            center_y = self.rect.centery
            
            # Размер точки
            dot_size = 8
            
            # Вычисляем позицию точки на основе ориентации
            import math
            angle_rad = math.radians(hint_orientation)
            offset = 20  # Расстояние от центра фигуры
            
            dot_x = center_x + offset * math.cos(angle_rad)
            dot_y = center_y - offset * math.sin(angle_rad)  # Отрицательный, так как Y растет вниз
            
            # Рисуем жирную точку
            pygame.draw.circle(surface, RED, (int(dot_x), int(dot_y)), dot_size)
            pygame.draw.circle(surface, WHITE, (int(dot_x), int(dot_y)), dot_size, 2)
    
    def rotate(self):
        """Поворачивает фигуру на ROTATION_STEP градусов"""
        if self.orientation is None:
            self.orientation = 0
        self.orientation = (self.orientation + ROTATION_STEP) % 360
        self._update_image()
    
    def return_to_start(self):
        """Возвращает фигуру на начальную позицию"""
        self.rect.center = self.original_pos
        self.is_dragging = False
    
    def snap_to_target(self, target):
        """Прикрепляет фигуру к целевой позиции"""
        self.rect.center = target.rect.center
        self.is_matched = True
        self.is_dragging = False
    
    def start_drag(self, mouse_pos):
        """Начинает перетаскивание фигуры"""
        self.is_dragging = True
        self.drag_offset_x = self.rect.centerx - mouse_pos[0]
        self.drag_offset_y = self.rect.centery - mouse_pos[1]
    
    def update_drag(self, mouse_pos):
        """Обновляет позицию при перетаскивании"""
        if self.is_dragging:
            self.rect.centerx = mouse_pos[0] + self.drag_offset_x
            self.rect.centery = mouse_pos[1] + self.drag_offset_y
    
    def end_drag(self):
        """Заканчивает перетаскивание"""
        self.is_dragging = False
    
    def collides_with(self, other_rect):
        """Проверяет столкновение с другим прямоугольником"""
        return self.rect.colliderect(other_rect)
    
    def contains_point(self, point):
        """Проверяет, содержит ли фигура точку"""
        return self.rect.collidepoint(point)
    
    def update_color(self, new_color):
        """Обновляет цвет фигуры и перерисовывает изображение"""
        self.color = new_color
        self._update_image()
