"""
Система кэширования текстур для оптимизации отрисовки
Используется для сохранения поверхностей препятствий и других объектов
"""

import pygame
import logging
from typing import Optional, Tuple, Dict
from src.enums import ObstacleType


class TextureCache:
    """Кэш для текстур и поверхностей"""
    
    def __init__(self, max_size: int = 500):
        self.cache: Dict[str, pygame.Surface] = {}
        self.max_size = max_size
        self.hit_count = 0
        self.miss_count = 0
    
    def get_obstacle_surface(self, 
                           obstacle_type: str, 
                           width: int, 
                           height: int, 
                           color: Tuple[int, int, int]) -> pygame.Surface:
        """Получить или создать поверхность препятствия"""
        cache_key = f"{obstacle_type}_{width}_{height}_{color[0]}_{color[1]}_{color[2]}"
        
        if cache_key in self.cache:
            self.hit_count += 1
            return self.cache[cache_key]
        
        self.miss_count += 1
        
        # Создаем новую поверхность
        surface = self._create_obstacle_surface(obstacle_type, width, height, color)
        
        # Добавляем в кэш, если есть место
        if len(self.cache) < self.max_size:
            self.cache[cache_key] = surface
        
        return surface
    
    def _create_obstacle_surface(self, 
                                obstacle_type: str, 
                                width: int, 
                                height: int, 
                                color: Tuple[int, int, int]) -> pygame.Surface:
        """Создать поверхность препятствия"""
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        if obstacle_type == ObstacleType.SPIKE.value:
            # Рисуем треугольник-шип
            points = [(0, height), (width // 2, 0), (width, height)]
            pygame.draw.polygon(surface, color, points)
            # Тень
            shadow_color = tuple(max(0, c - 50) for c in color)
            pygame.draw.polygon(surface, shadow_color, 
                              [(0, height), (width // 2, height - 10), (width, height)], 2)
        
        elif obstacle_type == ObstacleType.PLATFORM.value:
            # Рисуем платформу
            pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=5)
            # Подсветка верхней части
            highlight = tuple(min(255, c + 50) for c in color)
            pygame.draw.line(surface, highlight, (0, 2), (width, 2), 2)
        
        elif obstacle_type == ObstacleType.ICE_PLATFORM.value:
            # Ледяная платформа с эффектом льда
            pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=5)
            # Добавляем линии льда
            for i in range(0, width, 40):
                pygame.draw.line(surface, (200, 230, 255), (i, 0), (i + 20, height), 1)
        
        elif obstacle_type == ObstacleType.BOUNCING_PLATFORM.value:
            # Пружинистая платформа
            pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=8)
            # Волна на платформе
            for i in range(0, width, 15):
                pygame.draw.circle(surface, tuple(min(255, c + 30) for c in color), 
                                 (i, height // 2), 3)
        
        elif obstacle_type == ObstacleType.MOVING_SPIKE.value:
            # Движущийся шип
            points = [(0, height), (width // 2, 0), (width, height)]
            pygame.draw.polygon(surface, color, points)
            # Индикатор движения
            pygame.draw.circle(surface, (255, 255, 0), (width // 2, height // 2), 4)
        
        elif obstacle_type == ObstacleType.ROTATING_SPIKE.value:
            # Вращающийся шип
            pygame.draw.polygon(surface, color, 
                              [(0, height), (width // 2, 0), (width, height)])
            # Центр вращения
            pygame.draw.circle(surface, (255, 200, 0), (width // 2, height // 2), 5)
        
        elif obstacle_type == ObstacleType.DISAPPEARING_PLATFORM.value:
            # Исчезающая платформа (с мигающим эффектом)
            pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=5)
            # Пунктирная граница
            for x in range(0, width, 10):
                pygame.draw.line(surface, (255, 165, 0), (x, 0), (x + 5, 0), 1)
                pygame.draw.line(surface, (255, 165, 0), (x, height - 1), (x + 5, height - 1), 1)
        
        else:
            # Default - обычный прямоугольник
            pygame.draw.rect(surface, color, (0, 0, width, height), border_radius=3)
        
        return surface
    
    def get_particle_surface(self, size: int, color: Tuple[int, int, int]) -> pygame.Surface:
        """Получить или создать поверхность для частицы"""
        cache_key = f"particle_{size}_{color[0]}_{color[1]}_{color[2]}"
        
        if cache_key in self.cache:
            self.hit_count += 1
            return self.cache[cache_key]
        
        self.miss_count += 1
        
        # Создаем круглую частицу
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(surface, color, (size // 2, size // 2), size // 2)
        
        if len(self.cache) < self.max_size:
            self.cache[cache_key] = surface
        
        return surface
    
    def clear(self):
        """Очистить кэш"""
        self.cache.clear()
        logging.info(f"Texture cache cleared. Hit rate: {self.get_hit_rate():.1f}%")
    
    def get_hit_rate(self) -> float:
        """Получить процент попаданий в кэш"""
        total = self.hit_count + self.miss_count
        if total == 0:
            return 0.0
        return (self.hit_count / total) * 100
    
    def get_stats(self) -> Dict:
        """Получить статистику кэша"""
        return {
            "size": len(self.cache),
            "max_size": self.max_size,
            "hits": self.hit_count,
            "misses": self.miss_count,
            "hit_rate": self.get_hit_rate()
        }
    
    def reduce_memory(self):
        """Уменьшить использование памяти, если кэш переполнен"""
        if len(self.cache) > self.max_size * 0.9:
            # Удаляем 20% самых старых элементов
            remove_count = len(self.cache) // 5
            keys_to_remove = list(self.cache.keys())[:remove_count]
            for key in keys_to_remove:
                del self.cache[key]
            logging.info(f"Texture cache reduced. Removed {remove_count} items.")
