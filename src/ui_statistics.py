"""
Расширенный UI для отображения статистики и аналитики
"""

import pygame
import logging
from typing import Dict, List, Tuple, Optional, Any
from src.analytics import Analytics, AnalyticsVisualizer
import math


class StatisticsPanel:
    """Панель статистики игрока"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 analytics: Analytics, font_large: pygame.font.Font,
                 font_small: pygame.font.Font) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.analytics = analytics
        self.font_large = font_large
        self.font_small = font_small
        self.visualizer = AnalyticsVisualizer(analytics)
        self.bg_color = (15, 15, 35)
        self.border_color = (100, 150, 255)
        self.text_color = (255, 255, 255)
        self.accent_color = (100, 150, 255)
    
    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка панели статистики"""
        try:
            # Фон
            pygame.draw.rect(screen, self.bg_color, self.rect)
            pygame.draw.rect(screen, self.border_color, self.rect, 3)
            
            # Получение данных
            dashboard = self.visualizer.get_dashboard_data()
            
            # Заголовок
            title = self.font_large.render("СТАТИСТИКА", True, self.accent_color)
            screen.blit(title, (self.rect.x + 20, self.rect.y + 15))
            
            # Статистика
            stats_text = [
                f"Время игры: {dashboard['total_playtime_hours']:.1f}ч",
                f"Прыжков: {dashboard['total_jumps']}",
                f"Смертей: {dashboard['total_deaths']}",
                f"Лучший счет: {dashboard['best_score']}",
                f"Лучшее комбо: {dashboard['best_combo']}",
                f"Уровней пройдено: {dashboard['levels_completed']}"
            ]
            
            y_offset = self.rect.y + 60
            for stat in stats_text:
                text_surf = self.font_small.render(stat, True, self.text_color)
                screen.blit(text_surf, (self.rect.x + 25, y_offset))
                y_offset += 30
        
        except Exception as e:
            logging.error(f"Error drawing statistics panel: {e}")


class AchievementBadge:
    """Значок достижения с анимацией"""
    
    def __init__(self, x: int, y: int, size: int, title: str,
                 description: str, color: Tuple[int, int, int],
                 unlocked: bool = False) -> None:
        self.rect = pygame.Rect(x, y, size, size)
        self.title = title
        self.description = description
        self.color = color
        self.unlocked = unlocked
        self.animation_time = 0
        self.pulse_speed = 0.05
    
    def update(self) -> None:
        """Обновление анимации"""
        if self.unlocked:
            self.animation_time += self.pulse_speed
            if self.animation_time > 1.0:
                self.animation_time = 0.0
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """Отрисовка значка"""
        try:
            if self.unlocked:
                # Пульсирующий эффект
                pulse = 0.8 + 0.2 * math.sin(self.animation_time * math.pi * 2)
                size = int(self.rect.width * pulse)
                offset = (self.rect.width - size) // 2
                draw_rect = pygame.Rect(
                    self.rect.x + offset, self.rect.y + offset, size, size
                )
            else:
                draw_rect = self.rect
            
            # Цвет (серый для заблокированного)
            color = self.color if self.unlocked else (100, 100, 100)
            pygame.draw.rect(screen, color, draw_rect, border_radius=10)
            pygame.draw.rect(screen, (255, 255, 255), draw_rect, 2, border_radius=10)
            
            # Текст
            text = self.font.render("★" if self.unlocked else "?", True, 
                                   (255, 255, 255) if self.unlocked else (150, 150, 150))
            text_rect = text.get_rect(center=draw_rect.center)
            screen.blit(text, text_rect)
        
        except Exception as e:
            logging.error(f"Error drawing achievement badge: {e}")


class PerformanceGraph:
    """График производительности игрока"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 analytics: Analytics, title: str = "Прогрессия") -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.analytics = analytics
        self.title = title
        self.data_points = []
        self.max_value = 100
        self.min_value = 0
        self.line_color = (100, 200, 255)
        self.bg_color = (20, 20, 40)
        self.grid_color = (50, 50, 80)
    
    def set_data(self, data: List[float]) -> None:
        """Установка данных для графика"""
        self.data_points = data
        if data:
            self.max_value = max(data) * 1.1 if max(data) > 0 else 100
            self.min_value = 0
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """Отрисовка графика"""
        try:
            # Фон
            pygame.draw.rect(screen, self.bg_color, self.rect)
            pygame.draw.rect(screen, (100, 150, 255), self.rect, 2)
            
            # Заголовок
            title = font.render(self.title, True, (255, 255, 255))
            screen.blit(title, (self.rect.x + 10, self.rect.y + 5))
            
            # Сетка
            for i in range(5):
                y = self.rect.y + self.rect.height - int(self.rect.height * i / 4)
                pygame.draw.line(screen, self.grid_color, 
                               (self.rect.x, y), 
                               (self.rect.x + self.rect.width, y), 1)
            
            # Линия графика
            if len(self.data_points) > 1:
                points = []
                range_val = self.max_value - self.min_value if self.max_value != self.min_value else 1
                
                for i, value in enumerate(self.data_points):
                    x = self.rect.x + int(i * self.rect.width / (len(self.data_points) - 1))
                    y_norm = (value - self.min_value) / range_val
                    y = self.rect.y + self.rect.height - int(y_norm * self.rect.height * 0.9)
                    points.append((x, y))
                
                # Рисуем линию
                if len(points) > 1:
                    pygame.draw.lines(screen, self.line_color, points, 2)
                
                # Точки данных
                for point in points:
                    pygame.draw.circle(screen, self.line_color, point, 4)
        
        except Exception as e:
            logging.error(f"Error drawing performance graph: {e}")


class LevelProgressionChart:
    """Диаграмма прогрессии по уровням"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 analytics: Analytics) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.analytics = analytics
        self.bg_color = (15, 15, 35)
        self.completed_color = (100, 255, 100)
        self.failed_color = (255, 100, 100)
        self.in_progress_color = (255, 200, 100)
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """Отрисовка диаграммы"""
        try:
            # Фон
            pygame.draw.rect(screen, self.bg_color, self.rect)
            pygame.draw.rect(screen, (100, 150, 255), self.rect, 2)
            
            # Заголовок
            title = font.render("ПРОГРЕССИЯ ПО УРОВНЯМ", True, (255, 255, 255))
            screen.blit(title, (self.rect.x + 10, self.rect.y + 5))
            
            # Получение уровней
            level_attempts = {}
            for session in self.analytics.all_analytics.get("sessions", []):
                for level, data in session.get("level_attempts", {}).items():
                    if level not in level_attempts:
                        level_attempts[level] = {"completed": 0, "total": 0}
                    level_attempts[level]["total"] += 1
                    if data.get("completed", False):
                        level_attempts[level]["completed"] += 1
            
            # Рисуем столбцы
            bar_width = int((self.rect.width - 20) / max(len(level_attempts), 1))
            y_base = self.rect.y + self.rect.height - 30
            
            for i, (level, stats) in enumerate(list(level_attempts.items())[:6]):
                x = self.rect.x + 10 + i * bar_width
                completion_rate = stats["completed"] / stats["total"] if stats["total"] > 0 else 0
                bar_height = int(completion_rate * (self.rect.height - 50))
                
                # Столбец
                bar_rect = pygame.Rect(x, y_base - bar_height, bar_width - 5, bar_height)
                color = self.completed_color if completion_rate == 1.0 else \
                       (self.in_progress_color if completion_rate > 0 else self.failed_color)
                pygame.draw.rect(screen, color, bar_rect)
                pygame.draw.rect(screen, (255, 255, 255), bar_rect, 1)
                
                # Подпись
                level_text = font.render(level[:3], True, (255, 255, 255))
                screen.blit(level_text, (x + 5, y_base + 5))
        
        except Exception as e:
            logging.error(f"Error drawing level progression chart: {e}")


class StatisticsScreen:
    """Полноэкранное окно статистики"""
    
    def __init__(self, width: int, height: int, analytics: Analytics) -> None:
        self.width = width
        self.height = height
        self.analytics = analytics
        self.visualizer = AnalyticsVisualizer(analytics)
        
        # Компоненты
        self.font_large = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 24)
        
        self.stats_panel = StatisticsPanel(20, 20, 300, 200, analytics, 
                                          self.font_large, self.font_small)
        self.performance_graph = PerformanceGraph(330, 20, width - 370, 200, 
                                                 analytics, "Прогрессия очков")
        self.level_chart = LevelProgressionChart(20, 240, width - 40, 150, analytics)
    
    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка экрана"""
        try:
            # Фон
            screen.fill((10, 10, 20))
            
            # Заголовок
            title = self.font_large.render("СТАТИСТИКА ИГРОКА", True, (100, 200, 255))
            screen.blit(title, (20, 0))
            
            # Панели
            self.stats_panel.draw(screen)
            
            # График (обновляем данные)
            progression = self.visualizer.get_skill_progression()
            scores = [p.get("score", 0) for p in progression]
            self.performance_graph.set_data(scores)
            self.performance_graph.draw(screen, self.font_small)
            
            # Диаграмма уровней
            self.level_chart.draw(screen, self.font_small)
            
        except Exception as e:
            logging.error(f"Error drawing statistics screen: {e}")
