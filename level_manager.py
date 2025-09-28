"""
Класс LevelManager для управления уровнями и игровой логикой
"""

import pygame
import random
from settings import *
from shape import Shape
from labyrinth import Labyrinth

class LevelManager:
    """Управляет логикой уровней и прогрессом игры"""
    
    def __init__(self):
        """Инициализация менеджера уровней"""
        self.current_level = 1
        self.draggable_shapes = []
        self.target_shapes = []
        self.labyrinth = Labyrinth()
        self.level_complete = False
        self.shapes_matched = 0
        self.total_shapes = 0
    
    def load_level(self, level_number):
        """
        Загружает указанный уровень
        
        Args:
            level_number: номер уровня (1-5)
        """
        self.current_level = level_number
        self.draggable_shapes.clear()
        self.target_shapes.clear()
        self.level_complete = False
        self.shapes_matched = 0
        
        # Деактивируем лабиринт для уровней 1-4
        if level_number < 5:
            self.labyrinth.deactivate()
        
        # Получаем параметры для уровня
        num_shapes = SHAPES_PER_LEVEL[level_number]
        available_types = SHAPE_TYPES[level_number]
        available_colors = LEVEL_COLORS[level_number]
        self.total_shapes = num_shapes
        
        # Генерируем фигуры в зависимости от уровня
        if level_number == 1:
            self._generate_level_1(num_shapes, available_types)
        elif level_number == 2:
            self._generate_level_2(num_shapes, available_types, available_colors)
        elif level_number == 3:
            self._generate_level_3(num_shapes, available_types, available_colors)
        elif level_number == 4:
            self._generate_level_4(num_shapes, available_types, available_colors)
        elif level_number == 5:
            self._generate_level_5(num_shapes, available_types, available_colors)
    
    def _generate_level_1(self, num_shapes, types):
        """Уровень 1: только формы, один цвет и размер"""
        used_types = random.sample(types, min(num_shapes, len(types)))
        
        # Создаем список доступных позиций для целей
        target_positions = list(range(num_shapes))
        random.shuffle(target_positions)
        
        for i, shape_type in enumerate(used_types):
            # Позиция в верхней зоне
            x = TOP_ZONE_RECT.x + 100 + (i * 150)
            y = TOP_ZONE_RECT.centery
            
            # Создаем перетаскиваемую фигуру
            draggable = Shape(x, y, shape_type, BLUE, 'large')
            self.draggable_shapes.append(draggable)
            
            # Уникальная позиция в нижней зоне
            target_x = BOTTOM_ZONE_RECT.x + 100 + (target_positions[i] * 150)
            target_y = BOTTOM_ZONE_RECT.centery
            
            # Создаем целевую фигуру
            target = Shape(target_x, target_y, shape_type, GRAY, 'large')
            self.target_shapes.append(target)
    
    def _generate_level_2(self, num_shapes, types, colors):
        """Уровень 2: формы и цвета"""
        # Создаем список доступных позиций для целей
        target_positions = list(range(num_shapes))
        random.shuffle(target_positions)
        
        # Список использованных комбинаций для избежания дублирования
        used_combinations = set()
        
        for i in range(num_shapes):
            # Генерируем уникальную комбинацию
            while True:
                shape_type = random.choice(types)
                color = random.choice(colors)
                
                combination = (shape_type, color)
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    break
            
            # Позиция в верхней зоне
            x = TOP_ZONE_RECT.x + 80 + (i * 140)
            y = TOP_ZONE_RECT.centery
            
            # Создаем перетаскиваемую фигуру
            draggable = Shape(x, y, shape_type, color, 'large')
            self.draggable_shapes.append(draggable)
            
            # Уникальная позиция в нижней зоне
            target_x = BOTTOM_ZONE_RECT.x + 80 + (target_positions[i] * 140)
            target_y = BOTTOM_ZONE_RECT.centery
            
            # Целевая фигура
            target = Shape(target_x, target_y, shape_type, GRAY, 'large')
            target.update_color(color)  # Обновляем цвет и перерисовываем
            self.target_shapes.append(target)
    
    def _generate_level_3(self, num_shapes, types, colors):
        """Уровень 3: формы, цвета и размеры (маленький, средний, большой)"""
        sizes = ['small', 'medium', 'large']
        
        # Создаем список доступных позиций для целей
        target_positions = list(range(num_shapes))
        random.shuffle(target_positions)
        
        # Список использованных комбинаций для избежания дублирования
        used_combinations = set()
        
        for i in range(num_shapes):
            # Генерируем уникальную комбинацию
            while True:
                shape_type = random.choice(types)
                color = random.choice(colors)
                size = random.choice(sizes)
                
                combination = (shape_type, color, size)
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    break
            
            # Позиция в верхней зоне
            x = TOP_ZONE_RECT.x + 70 + (i * 130)
            y = TOP_ZONE_RECT.centery
            
            # Создаем перетаскиваемую фигуру
            draggable = Shape(x, y, shape_type, color, size)
            self.draggable_shapes.append(draggable)
            
            # Уникальная позиция в нижней зоне
            target_x = BOTTOM_ZONE_RECT.x + 70 + (target_positions[i] * 130)
            target_y = BOTTOM_ZONE_RECT.centery
            
            # Целевая фигура
            target = Shape(target_x, target_y, shape_type, GRAY, size)
            target.update_color(color)  # Обновляем цвет и перерисовываем
            self.target_shapes.append(target)
    
    def _generate_level_4(self, num_shapes, types, colors):
        """Уровень 4: + вращение (ромбы вместо квадратов, поворот на 45°)"""
        sizes = ['small', 'medium', 'large']
        orientations = [0, 45, 90, 135, 180, 225, 270, 315]  # 8 позиций для 45° поворотов
        
        # Создаем список доступных позиций для целей
        target_positions = list(range(num_shapes))
        random.shuffle(target_positions)
        
        # Список использованных комбинаций для избежания дублирования
        used_combinations = set()
        
        for i in range(num_shapes):
            # Генерируем уникальную комбинацию
            while True:
                shape_type = random.choice(types)
                color = random.choice(colors)
                size = random.choice(sizes)
                target_orientation = random.choice(orientations)
                
                combination = (shape_type, color, size)
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    break
            
            # Позиция в верхней зоне
            x = TOP_ZONE_RECT.x + 70 + (i * 130)
            y = TOP_ZONE_RECT.centery
            
            # Перетаскиваемая фигура со случайной начальной ориентацией
            # Исключаем целевую ориентацию, чтобы всегда требовалось вращение
            available_orientations = [o for o in orientations if o != target_orientation]
            # Гарантируем, что есть доступные ориентации для вращения
            if not available_orientations:
                available_orientations = [o for o in orientations if o != target_orientation]
            draggable_orientation = random.choice(available_orientations)
            draggable = Shape(x, y, shape_type, color, size, draggable_orientation)
            draggable.target_orientation = target_orientation  # Сохраняем целевую ориентацию
            draggable._update_image()  # Обновляем изображение с меткой ориентации
            self.draggable_shapes.append(draggable)
            
            # Уникальная позиция для целевой фигуры
            target_x = BOTTOM_ZONE_RECT.x + 70 + (target_positions[i] * 130)
            target_y = BOTTOM_ZONE_RECT.centery
            
            target = Shape(target_x, target_y, shape_type, LIGHT_GRAY, size, target_orientation)
            target.target_orientation = target_orientation  # Добавляем атрибут для отображения меток
            target.update_color(color)  # Обновляем цвет и перерисовываем
            self.target_shapes.append(target)
    
    def _generate_level_5(self, num_shapes, types, colors):
        """Уровень 5: всё + лабиринт (ромбы вместо квадратов, поворот на 45°)"""
        # Генерируем лабиринт
        self.labyrinth.generate()
        
        sizes = ['small', 'medium', 'large']
        orientations = [0, 45, 90, 135, 180, 225, 270, 315]  # 8 позиций для 45° поворотов
        
        # Создаем список доступных позиций для целей
        target_positions = list(range(num_shapes))
        random.shuffle(target_positions)
        
        # Список использованных комбинаций для избежания дублирования
        used_combinations = set()
        
        for i in range(num_shapes):
            # Генерируем уникальную комбинацию
            while True:
                shape_type = random.choice(types)
                color = random.choice(colors)
                size = random.choice(sizes)
                target_orientation = random.choice(orientations)
                
                combination = (shape_type, color, size)
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    break
            
            # Позиция в верхней зоне
            x = TOP_ZONE_RECT.x + 60 + (i * 120)
            y = TOP_ZONE_RECT.centery
            
            # Перетаскиваемая фигура
            # Исключаем целевую ориентацию, чтобы всегда требовалось вращение
            available_orientations = [o for o in orientations if o != target_orientation]
            # Гарантируем, что есть доступные ориентации для вращения
            if not available_orientations:
                available_orientations = [o for o in orientations if o != target_orientation]
            draggable_orientation = random.choice(available_orientations)
            draggable = Shape(x, y, shape_type, color, size, draggable_orientation)
            draggable.target_orientation = target_orientation  # Сохраняем целевую ориентацию
            draggable._update_image()  # Обновляем изображение с меткой ориентации
            self.draggable_shapes.append(draggable)
            
            # Уникальная позиция для целевой фигуры
            target_x = BOTTOM_ZONE_RECT.x + 60 + (target_positions[i] * 120)
            target_y = BOTTOM_ZONE_RECT.centery
            
            target = Shape(target_x, target_y, shape_type, LIGHT_GRAY, size, target_orientation)
            target.target_orientation = target_orientation  # Добавляем атрибут для отображения меток
            target.update_color(color)  # Обновляем цвет и перерисовываем
            self.target_shapes.append(target)
    
    def check_match(self, shape, target):
        """
        Проверяет соответствие фигуры цели
        
        Args:
            shape: перетаскиваемая фигура
            target: целевая фигура
            
        Returns:
            True если фигуры совпадают по правилам уровня
        """
        # Уровень 1: только тип
        if self.current_level == 1:
            return shape.shape_type == target.shape_type
        
        # Уровень 2: тип и цвет
        elif self.current_level == 2:
            return (shape.shape_type == target.shape_type and
                   shape.color == target.color)
        
        # Уровень 3: тип, цвет и размер
        elif self.current_level == 3:
            return (shape.shape_type == target.shape_type and
                   shape.color == target.color and
                   shape.size_name == target.size_name)
        
        # Уровень 4-5: всё + ориентация
        elif self.current_level >= 4:
            # Сравниваем ориентацию перетаскиваемой фигуры с ориентацией целевой фигуры
            orientation_match = shape.orientation == target.orientation
                
            return (shape.shape_type == target.shape_type and
                   shape.color == target.color and
                   shape.size_name == target.size_name and
                   orientation_match)
        
        return False
    
    def check_level_complete(self):
        """
        Проверяет, завершен ли уровень
        
        Returns:
            True если все фигуры размещены правильно
        """
        self.shapes_matched = sum(1 for shape in self.draggable_shapes if shape.is_matched)
        self.level_complete = self.shapes_matched == self.total_shapes
        return self.level_complete
    
    def on_shape_matched(self):
        """Вызывается при успешном размещении фигуры"""
        if self.current_level == 5 and self.labyrinth.active:
            # Изменяем ширину коридора после каждой размещенной фигуры
            self.labyrinth.change_corridor_width()
    
    def get_progress_text(self):
        """Возвращает текст прогресса"""
        return f"Размещено: {self.shapes_matched}/{self.total_shapes}"
    
    def get_level_title(self):
        """Возвращает название текущего уровня"""
        return LEVEL_TITLES.get(self.current_level, "")
    
    def get_level_hint(self):
        """Возвращает подсказку для текущего уровня"""
        return LEVEL_HINTS.get(self.current_level, "")
