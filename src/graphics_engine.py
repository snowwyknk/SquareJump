"""
Улучшенная графическая система в стиле Geometry Dash
Включает: градиенты, частицы, эффекты свечения, анимированные фоны
"""

import pygame
import math
import random
from typing import Tuple, List, Optional
from enum import Enum

class GradientType(Enum):
    """Типы градиентов"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    DIAGONAL = "diagonal"
    RADIAL = "radial"


class BackgroundGenerator:
    """Генератор анимированных фонов"""
    
    def __init__(self, screen_width: int, screen_height: int):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.time = 0
        self.cached_bg = None
        self.pattern_offset = 0
    
    def create_gradient_background(self, 
                                   color1: Tuple[int, int, int],
                                   color2: Tuple[int, int, int],
                                   gradient_type: GradientType = GradientType.VERTICAL) -> pygame.Surface:
        """Создать градиентный фон"""
        surface = pygame.Surface((self.screen_width, self.screen_height))
        
        if gradient_type == GradientType.VERTICAL:
            for y in range(self.screen_height):
                ratio = y / self.screen_height
                r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                pygame.draw.line(surface, (r, g, b), (0, y), (self.screen_width, y))
        
        elif gradient_type == GradientType.HORIZONTAL:
            for x in range(self.screen_width):
                ratio = x / self.screen_width
                r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                pygame.draw.line(surface, (r, g, b), (x, 0), (x, self.screen_height))
        
        elif gradient_type == GradientType.DIAGONAL:
            for y in range(self.screen_height):
                for x in range(self.screen_width):
                    ratio = (x + y) / (self.screen_width + self.screen_height)
                    r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
                    g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
                    b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
                    surface.set_at((x, y), (r, g, b))
        
        return surface
    
    def create_dynamic_background(self, time_ms: int,
                                 bg_color1: Tuple[int, int, int],
                                 bg_color2: Tuple[int, int, int],
                                 accent_color: Tuple[int, int, int]) -> pygame.Surface:
        """Создать динамический фон с анимацией"""
        surface = pygame.Surface((self.screen_width, self.screen_height))
        
        # Основной градиент
        gradient = self.create_gradient_background(bg_color1, bg_color2, GradientType.VERTICAL)
        surface.blit(gradient, (0, 0))
        
        # Анимированные линии
        line_offset = (time_ms // 20) % self.screen_height
        for i in range(0, self.screen_height, 80):
            y = (i + line_offset) % self.screen_height
            alpha = 20 + int(10 * math.sin(time_ms * 0.005 + i * 0.1))
            line_surf = pygame.Surface((self.screen_width, 2))
            line_surf.set_alpha(alpha)
            line_surf.fill(accent_color)
            surface.blit(line_surf, (0, y))
        
        # Боковые полосы для глубины
        for x in [0, self.screen_width - 40]:
            color = tuple(int(c * 0.7) for c in accent_color)
            for y in range(0, self.screen_height, 100):
                height = 50 + int(20 * math.sin(time_ms * 0.002 + y * 0.05))
                pygame.draw.rect(surface, color, (x, y, 40, height), border_radius=20)
        
        return surface
    
    def create_grid_background(self, grid_size: int = 40,
                               bg_color: Tuple[int, int, int] = (20, 20, 40),
                               grid_color: Tuple[int, int, int] = (60, 60, 100)) -> pygame.Surface:
        """Создать сетчатый фон (как в Geometry Dash)"""
        surface = pygame.Surface((self.screen_width, self.screen_height))
        surface.fill(bg_color)
        
        # Вертикальные линии
        for x in range(0, self.screen_width + grid_size, grid_size):
            pygame.draw.line(surface, grid_color, (x, 0), (x, self.screen_height), 1)
        
        # Горизонтальные линии
        for y in range(0, self.screen_height + grid_size, grid_size):
            pygame.draw.line(surface, grid_color, (0, y), (self.screen_width, y), 1)
        
        # Выделенные ячейки
        for _ in range(self.screen_width // (grid_size * 3)):
            x = random.randint(0, self.screen_width // grid_size) * grid_size
            y = random.randint(0, self.screen_height // grid_size) * grid_size
            accent = tuple(int(c * 1.5) for c in grid_color)
            pygame.draw.rect(surface, accent, (x, y, grid_size, grid_size), 2)
        
        return surface


class GlowEffect:
    """Эффект свечения вокруг объектов"""
    
    @staticmethod
    def draw_glow_rect(surface: pygame.Surface, 
                      x: int, y: int, 
                      width: int, height: int,
                      glow_color: Tuple[int, int, int],
                      glow_size: int = 20) -> None:
        """Рисовать прямоугольник со свечением"""
        # Создать слой для свечения
        glow_surface = pygame.Surface((width + glow_size * 2, height + glow_size * 2))
        glow_surface.set_colorkey((0, 0, 0))
        glow_surface.fill((0, 0, 0))
        
        # Рисовать концентрические круги для эффекта
        center_x = width // 2 + glow_size
        center_y = height // 2 + glow_size
        
        for layer in range(glow_size, 0, -2):
            alpha = int(255 * (1 - layer / glow_size) * 0.3)
            color = tuple(int(c * (1 - layer / glow_size)) for c in glow_color)
            pygame.draw.circle(glow_surface, color, (center_x, center_y), 
                             max(width, height) // 2 + layer)
        
        glow_surface.set_alpha(150)
        surface.blit(glow_surface, (x - glow_size, y - glow_size))
    
    @staticmethod
    def draw_glow_circle(surface: pygame.Surface,
                        x: int, y: int,
                        radius: int,
                        glow_color: Tuple[int, int, int],
                        glow_size: int = 15) -> None:
        """Рисовать круг со свечением"""
        for layer in range(glow_size, 0, -1):
            alpha = int(200 * (1 - layer / glow_size))
            color = tuple(int(c * (1 - layer / glow_size * 0.5)) for c in glow_color)
            layer_radius = radius + layer
            glow_surf = pygame.Surface((layer_radius * 2, layer_radius * 2))
            glow_surf.set_alpha(alpha)
            glow_surf.set_colorkey((0, 0, 0))
            glow_surf.fill((0, 0, 0))
            pygame.draw.circle(glow_surf, color, (layer_radius, layer_radius), layer_radius)
            surface.blit(glow_surf, (x - layer_radius, y - layer_radius))


class ParticleExplosion:
    """Система частиц для взрывов"""
    
    def __init__(self, x: float, y: float, color: Tuple[int, int, int],
                 particle_count: int = 15, velocity: float = 5.0):
        self.x = x
        self.y = y
        self.color = color
        self.particles: List[dict] = []
        self.lifetime = 0
        self.max_lifetime = 60  # 60 кадров
        
        # Создать частицы
        for _ in range(particle_count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(velocity * 0.5, velocity)
            self.particles.append({
                'x': x,
                'y': y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'size': random.randint(2, 6),
                'life': random.uniform(0.7, 1.0)
            })
    
    def update(self) -> bool:
        """Обновить частицы. Возвращает False если все частицы исчезли"""
        self.lifetime += 1
        
        for particle in self.particles:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += 0.1  # Гравитация
            particle['life'] -= 1 / self.max_lifetime
        
        return self.lifetime < self.max_lifetime
    
    def draw(self, surface: pygame.Surface, camera_x: int = 0) -> None:
        """Рисовать частицы"""
        for particle in self.particles:
            if particle['life'] > 0:
                alpha = int(255 * particle['life'])
                size = max(1, int(particle['size'] * particle['life']))
                
                # Цвет с затуханием
                color = tuple(int(c * particle['life']) for c in self.color)
                
                screen_x = int(particle['x'] - camera_x)
                screen_y = int(particle['y'])
                
                if -50 < screen_x < surface.get_width() + 50:
                    pygame.draw.circle(surface, color, (screen_x, screen_y), size)


class SpeedLines:
    """Линии скорости для эффекта движения"""
    
    def __init__(self, x: float, y: float, color: Tuple[int, int, int],
                 count: int = 5, length: int = 30):
        self.lines: List[dict] = []
        self.x = x
        self.y = y
        self.color = color
        self.lifetime = 0
        self.max_lifetime = 10
        
        for _ in range(count):
            angle = random.uniform(-0.3, 0.3)
            self.lines.append({
                'offset': random.uniform(0, length),
                'angle': angle,
                'life': 1.0
            })
    
    def update(self) -> bool:
        """Обновить линии"""
        self.lifetime += 1
        for line in self.lines:
            line['life'] -= 1 / self.max_lifetime
        return self.lifetime < self.max_lifetime
    
    def draw(self, surface: pygame.Surface, camera_x: int = 0,
             velocity: float = 5.0) -> None:
        """Рисовать линии скорости"""
        for line in self.lines:
            if line['life'] > 0:
                alpha = int(100 * line['life'])
                
                start_x = self.x - camera_x - 20
                start_y = self.y + int(10 * math.sin(line['angle']))
                end_x = start_x - 30
                end_y = start_y
                
                color = tuple(int(c * line['life']) for c in self.color)
                
                if -50 < start_x < surface.get_width() + 50:
                    pygame.draw.line(surface, color, (start_x, start_y), 
                                    (end_x, end_y), max(1, int(2 * line['life'])))


class AdvancedShapeRenderer:
    """Продвинутая отрисовка фигур с эффектами"""
    
    @staticmethod
    def draw_rounded_rect_with_border(surface: pygame.Surface,
                                     x: int, y: int,
                                     width: int, height: int,
                                     color: Tuple[int, int, int],
                                     border_color: Tuple[int, int, int],
                                     border_width: int = 3,
                                     border_radius: int = 10) -> None:
        """Рисовать скругленный прямоугольник с границей"""
        # Основной прямоугольник
        pygame.draw.rect(surface, color, (x, y, width, height), 
                        border_radius=border_radius)
        
        # Граница
        pygame.draw.rect(surface, border_color, (x, y, width, height),
                        width=border_width, border_radius=border_radius)
        
        # Подсветка сверху
        highlight_color = tuple(min(255, c + 50) for c in color)
        pygame.draw.line(surface, highlight_color, 
                        (x + border_radius, y + border_width),
                        (x + width - border_radius, y + border_width),
                        border_width)
    
    @staticmethod
    def draw_polygon_with_glow(surface: pygame.Surface,
                              points: List[Tuple[int, int]],
                              color: Tuple[int, int, int],
                              glow_color: Tuple[int, int, int],
                              line_width: int = 2) -> None:
        """Рисовать многоугольник со свечением"""
        # Рисовать свечение
        for offset in range(10, 0, -2):
            fade = int(50 * (1 - offset / 10))
            glow = tuple(int(c * (1 - offset / 10)) for c in glow_color)
            
            # Увеличиваем многоугольник для свечения
            scaled_points = [(x, y - offset // 2) for x, y in points]
            pygame.draw.polygon(surface, glow, scaled_points)
        
        # Основной многоугольник
        pygame.draw.polygon(surface, color, points)
        pygame.draw.polygon(surface, glow_color, points, line_width)


class AnimatedSprite:
    """Анимированный спрайт"""
    
    def __init__(self, x: float, y: float, width: int, height: int,
                 base_color: Tuple[int, int, int], animation_speed: float = 0.05):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.base_color = base_color
        self.animation_speed = animation_speed
        self.animation_time = 0
    
    def update(self) -> None:
        """Обновить анимацию"""
        self.animation_time += self.animation_speed
        if self.animation_time >= 2 * math.pi:
            self.animation_time = 0
    
    def draw(self, surface: pygame.Surface, camera_x: int = 0) -> None:
        """Рисовать спрайт с пульсирующей анимацией"""
        screen_x = self.x - camera_x
        
        if -self.width < screen_x < surface.get_width():
            # Пульсирующий эффект
            pulse = 1 + 0.15 * math.sin(self.animation_time)
            w = int(self.width * pulse)
            h = int(self.height * pulse)
            x = int(screen_x - (w - self.width) / 2)
            y = int(self.y - (h - self.height) / 2)
            
            # Радуга эффект
            hue_shift = int(255 * (self.animation_time / (2 * math.pi)))
            color = self._hsv_to_rgb(hue_shift, 0.8, 0.9)
            
            pygame.draw.rect(surface, color, (x, y, w, h), border_radius=10)
            pygame.draw.rect(surface, (255, 255, 255), (x, y, w, h), 
                           width=2, border_radius=10)
    
    @staticmethod
    def _hsv_to_rgb(h: int, s: float, v: float) -> Tuple[int, int, int]:
        """Конвертировать HSV в RGB"""
        h = (h % 360) / 60
        c = v * s
        x = c * (1 - abs(h % 2 - 1))
        m = v - c
        
        if h < 1:
            r, g, b = c, x, 0
        elif h < 2:
            r, g, b = x, c, 0
        elif h < 3:
            r, g, b = 0, c, x
        elif h < 4:
            r, g, b = 0, x, c
        elif h < 5:
            r, g, b = x, 0, c
        else:
            r, g, b = c, 0, x
        
        return (int((r + m) * 255), int((g + m) * 255), int((b + m) * 255))
