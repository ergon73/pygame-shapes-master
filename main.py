"""
Главный файл игры "Мастер Фигур"
Содержит основной игровой цикл и обработку событий

Использование:
    python main.py          # Запуск с 1-го уровня
    python main.py --3      # Запуск с 3-го уровня
    python main.py --5      # Запуск с 5-го уровня
"""

import pygame
import sys
import argparse
from settings import *
from shape import Shape
from level_manager import LevelManager

def parse_arguments():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(description='Мастер Фигур - игра с фигурами')
    parser.add_argument('--level', type=int, default=1, 
                       help='Номер уровня для запуска (1-5)')
    
    # Поддержка старого формата --n
    args, unknown = parser.parse_known_args()
    
    # Проверяем аргументы в формате --n
    for arg in unknown:
        if arg.startswith('--') and arg[2:].isdigit():
            level = int(arg[2:])
            if 1 <= level <= 5:
                args.level = level
                break
    
    return args.level

class MasterOfShapes:
    """Главный класс игры"""
    
    def __init__(self, start_level=1):
        """Инициализация игры"""
        pygame.init()
        
        # Создание окна
        self.screen = pygame.display.set_mode(WINDOW_SIZE)
        pygame.display.set_caption("Мастер Фигур")
        
        # Часы для контроля FPS
        self.clock = pygame.time.Clock()
        
        # Шрифты
        self.font_title = pygame.font.Font(None, FONT_SIZE_TITLE)
        self.font_info = pygame.font.Font(None, FONT_SIZE_INFO)
        self.font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        
        # Менеджер уровней
        self.level_manager = LevelManager()
        
        # Текущая перетаскиваемая фигура
        self.dragging_shape = None
        
        # Время последнего клика для определения вращения
        self.last_click_time = 0
        self.last_clicked_shape = None
        self.click_threshold = 300  # мс для различения клика и перетаскивания
        
        # Состояние игры
        self.running = True
        self.game_complete = False
        
        # Загружаем нужный уровень
        self.level_manager.load_level(start_level)
    
    def handle_events(self):
        """Обработка событий"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Левая кнопка мыши
                    self.handle_mouse_down(event.pos)
            
            elif event.type == pygame.MOUSEMOTION:
                if self.dragging_shape:
                    self.handle_mouse_motion(event.pos)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.handle_mouse_up(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                # Читы для тестирования (можно убрать в финальной версии)
                if event.key == pygame.K_SPACE and self.level_manager.level_complete:
                    self.next_level()
                elif event.key == pygame.K_r:
                    # Перезагрузить текущий уровень
                    self.game_complete = False  # Сбрасываем экран победы
                    self.level_manager.load_level(self.level_manager.current_level)
    
    def handle_mouse_down(self, pos):
        """Обработка нажатия мыши"""
        # Проверяем клик по перетаскиваемым фигурам
        for shape in self.level_manager.draggable_shapes:
            if shape.contains_point(pos) and not shape.is_matched:
                current_time = pygame.time.get_ticks()
                
                # Проверяем, это быстрый двойной клик для вращения
                if (self.level_manager.current_level >= 4 and 
                    self.last_clicked_shape == shape and
                    current_time - self.last_click_time < self.click_threshold):
                    # Вращаем фигуру
                    shape.rotate()
                    self.last_clicked_shape = None
                else:
                    # Начинаем перетаскивание
                    self.dragging_shape = shape
                    shape.start_drag(pos)
                
                self.last_click_time = current_time
                self.last_clicked_shape = shape
                break
    
    def handle_mouse_motion(self, pos):
        """Обработка движения мыши"""
        if self.dragging_shape:
            # Сохраняем предыдущую позицию
            old_rect = self.dragging_shape.rect.copy()
            
            # Обновляем позицию фигуры
            self.dragging_shape.update_drag(pos)
            
            # Проверка столкновения с лабиринтом (уровень 5)
            if self.level_manager.current_level == 5:
                if self.level_manager.labyrinth.check_collision(self.dragging_shape.rect):
                    # Возвращаем фигуру на предыдущую позицию при столкновении
                    self.dragging_shape.rect = old_rect
    
    def handle_mouse_up(self, pos):
        """Обработка отпускания мыши"""
        if self.dragging_shape:
            # Проверяем попадание на целевую фигуру
            matched = False
            for target in self.level_manager.target_shapes:
                if self.dragging_shape.collides_with(target.rect):
                    # Проверяем соответствие
                    if self.level_manager.check_match(self.dragging_shape, target):
                        # Успешное размещение
                        self.dragging_shape.snap_to_target(target)
                        matched = True
                        self.level_manager.on_shape_matched()
                        
                        # Проверяем завершение уровня
                        if self.level_manager.check_level_complete():
                            pygame.time.wait(500)  # Небольшая пауза
                            if self.level_manager.current_level < 5:
                                self.next_level()
                            else:
                                self.game_complete = True
                        break
            
            # Если не попали или не подходит - возвращаем на место
            if not matched:
                self.dragging_shape.return_to_start()
            
            self.dragging_shape.end_drag()
            self.dragging_shape = None
    
    def next_level(self):
        """Переход на следующий уровень"""
        next_level = self.level_manager.current_level + 1
        if next_level <= 5:
            self.level_manager.load_level(next_level)
    
    def draw(self):
        """Отрисовка игры"""
        # Фон
        self.screen.fill(BACKGROUND_COLOR)
        
        # Рисуем зоны
        pygame.draw.rect(self.screen, TOP_ZONE_COLOR, TOP_ZONE_RECT, border_radius=10)
        pygame.draw.rect(self.screen, BOTTOM_ZONE_COLOR, BOTTOM_ZONE_RECT, border_radius=10)
        
        # Рисуем границы зон
        pygame.draw.rect(self.screen, DARK_GRAY, TOP_ZONE_RECT, 3, border_radius=10)
        pygame.draw.rect(self.screen, DARK_GRAY, BOTTOM_ZONE_RECT, 3, border_radius=10)
        
        # Лабиринт (уровень 5)
        if self.level_manager.current_level == 5:
            self.level_manager.labyrinth.draw(self.screen)
        
        # Целевые фигуры (рисуем первыми, чтобы были под перетаскиваемыми)
        for target in self.level_manager.target_shapes:
            target.draw(self.screen)
        
        # Перетаскиваемые фигуры
        for shape in self.level_manager.draggable_shapes:
            shape.draw(self.screen)
        
        # Подсказки ориентации теперь встроены в сами фигуры (уровни 4-5)
        # Старые красные точки на игровом поле больше не нужны
        
        # UI элементы
        self.draw_ui()
        
        # Обновление экрана
        pygame.display.flip()
    
    def draw_ui(self):
        """Отрисовка интерфейса"""
        # Название уровня
        title_text = self.font_title.render(
            self.level_manager.get_level_title(), 
            True, BLACK
        )
        title_rect = title_text.get_rect(centerx=WIDTH // 2, y=10)
        self.screen.blit(title_text, title_rect)
        
        # Подсказка
        hint_text = self.font_small.render(
            self.level_manager.get_level_hint(),
            True, DARK_GRAY
        )
        hint_rect = hint_text.get_rect(centerx=WIDTH // 2, y=HEIGHT - 30)
        self.screen.blit(hint_text, hint_rect)
        
        # Прогресс
        progress_text = self.font_info.render(
            self.level_manager.get_progress_text(),
            True, BLACK
        )
        progress_rect = progress_text.get_rect(x=20, y=HEIGHT - 40)
        self.screen.blit(progress_text, progress_rect)
        
        # Сообщение о победе
        if self.game_complete:
            self.draw_victory_screen()
        elif self.level_manager.level_complete:
            complete_text = self.font_info.render(
                "Уровень пройден! Нажми ПРОБЕЛ для продолжения",
                True, GREEN
            )
            complete_rect = complete_text.get_rect(centerx=WIDTH // 2, centery=HEIGHT // 2)
            
            # Фон для текста
            padding = 20
            bg_rect = complete_rect.inflate(padding * 2, padding)
            pygame.draw.rect(self.screen, WHITE, bg_rect, border_radius=10)
            pygame.draw.rect(self.screen, GREEN, bg_rect, 3, border_radius=10)
            
            self.screen.blit(complete_text, complete_rect)
    
    def draw_victory_screen(self):
        """Отрисовка экрана победы"""
        # Затемнение
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Текст победы
        victory_text = self.font_title.render("ПОЗДРАВЛЯЕМ!", True, YELLOW)
        victory_rect = victory_text.get_rect(centerx=WIDTH // 2, centery=HEIGHT // 2 - 50)
        self.screen.blit(victory_text, victory_rect)
        
        subtitle_text = self.font_info.render("Ты настоящий Мастер Фигур!", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(centerx=WIDTH // 2, centery=HEIGHT // 2 + 20)
        self.screen.blit(subtitle_text, subtitle_rect)
        
        restart_text = self.font_small.render("Нажми R для перезапуска", True, WHITE)
        restart_rect = restart_text.get_rect(centerx=WIDTH // 2, centery=HEIGHT // 2 + 80)
        self.screen.blit(restart_text, restart_rect)
    
    def run(self):
        """Главный игровой цикл"""
        while self.running:
            # Обработка событий
            self.handle_events()
            
            # Отрисовка
            self.draw()
            
            # Контроль FPS
            self.clock.tick(FPS)
        
        # Завершение
        pygame.quit()
        sys.exit()


def main():
    """Точка входа в программу"""
    # Парсим аргументы командной строки
    start_level = parse_arguments()
    
    # Проверяем корректность уровня
    if not (1 <= start_level <= 5):
        print(f"Ошибка: Уровень должен быть от 1 до 5, получен {start_level}")
        sys.exit(1)
    
    print(f"Запуск игры с уровня {start_level}")
    
    # Создаем и запускаем игру
    game = MasterOfShapes(start_level)
    game.run()


if __name__ == "__main__":
    main()
