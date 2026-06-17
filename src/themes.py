"""
Система тем оформления для игры
Позволяет переключаться между разными стилями визуализации
"""

import json
import os
import logging
import pygame
from typing import Dict, Tuple, Optional
from enum import Enum


class ThemeType(Enum):
    """Типы доступных тем"""
    DARK = "dark"
    NEON = "neon"
    SUNSET = "sunset"
    FOREST = "forest"
    OCEAN = "ocean"
    RETRO = "retro"
    CYBERPUNK = "cyberpunk"


class Color:
    """Класс для работы с цветами темы"""
    
    def __init__(self, r: int, g: int, b: int, a: int = 255) -> None:
        self.r = max(0, min(255, r))
        self.g = max(0, min(255, g))
        self.b = max(0, min(255, b))
        self.a = max(0, min(255, a))
    
    def to_tuple(self) -> Tuple[int, int, int]:
        """Конвертация в кортеж RGB"""
        return (self.r, self.g, self.b)
    
    def to_tuple_with_alpha(self) -> Tuple[int, int, int, int]:
        """Конвертация в кортеж RGBA"""
        return (self.r, self.g, self.b, self.a)
    
    def darken(self, factor: float = 0.7) -> 'Color':
        """Затемнение цвета"""
        return Color(
            int(self.r * factor),
            int(self.g * factor),
            int(self.b * factor),
            self.a
        )
    
    def lighten(self, factor: float = 1.3) -> 'Color':
        """Осветление цвета"""
        return Color(
            int(self.r * factor),
            int(self.g * factor),
            int(self.b * factor),
            self.a
        )


class Theme:
    """Класс темы оформления"""
    
    def __init__(self, name: str, theme_type: ThemeType) -> None:
        self.name = name
        self.theme_type = theme_type
        
        # Основные цвета
        self.primary: Color = Color(100, 150, 255)
        self.secondary: Color = Color(255, 100, 150)
        self.accent: Color = Color(100, 255, 150)
        self.background: Color = Color(20, 20, 40)
        self.surface: Color = Color(30, 30, 50)
        self.text: Color = Color(255, 255, 255)
        self.text_secondary: Color = Color(180, 180, 200)
        
        # Цвета для элементов
        self.button_normal: Color = Color(100, 150, 255)
        self.button_hover: Color = Color(150, 200, 255)
        self.button_active: Color = Color(200, 220, 255)
        self.border: Color = Color(100, 150, 255)
        self.success: Color = Color(100, 255, 100)
        self.warning: Color = Color(255, 200, 100)
        self.danger: Color = Color(255, 100, 100)
        
        # Эффекты
        self.glow_enabled: bool = True
        self.glow_intensity: float = 1.0
        self.particle_intensity: float = 1.0
        self.animation_speed: float = 1.0
    
    def to_dict(self) -> Dict:
        """Конвертация темы в словарь"""
        return {
            "name": self.name,
            "type": self.theme_type.value,
            "colors": {
                "primary": self.primary.to_tuple(),
                "secondary": self.secondary.to_tuple(),
                "accent": self.accent.to_tuple(),
                "background": self.background.to_tuple(),
                "surface": self.surface.to_tuple(),
                "text": self.text.to_tuple(),
                "text_secondary": self.text_secondary.to_tuple(),
                "button_normal": self.button_normal.to_tuple(),
                "button_hover": self.button_hover.to_tuple(),
                "button_active": self.button_active.to_tuple(),
                "border": self.border.to_tuple(),
                "success": self.success.to_tuple(),
                "warning": self.warning.to_tuple(),
                "danger": self.danger.to_tuple()
            },
            "effects": {
                "glow_enabled": self.glow_enabled,
                "glow_intensity": self.glow_intensity,
                "particle_intensity": self.particle_intensity,
                "animation_speed": self.animation_speed
            }
        }


class ThemeManager:
    """Менеджер для управления темами"""
    
    def __init__(self, data_dir: str = "data") -> None:
        self.data_dir = data_dir
        self.themes_file = os.path.join(data_dir, "themes.json")
        self.current_theme: Optional[Theme] = None
        self.available_themes: Dict[str, Theme] = {}
        
        self._create_default_themes()
        self.load_themes()
        self.set_theme(ThemeType.DARK)
    
    def _create_default_themes(self) -> None:
        """Создание встроенных тем"""
        
        # DARK (Темная тема)
        dark = Theme("Dark", ThemeType.DARK)
        dark.background = Color(10, 10, 20)
        dark.surface = Color(20, 20, 40)
        dark.primary = Color(100, 150, 255)
        dark.secondary = Color(255, 100, 150)
        dark.text = Color(255, 255, 255)
        self.available_themes["dark"] = dark
        
        # NEON (Неоновая тема)
        neon = Theme("Neon", ThemeType.NEON)
        neon.background = Color(0, 0, 20)
        neon.surface = Color(10, 10, 30)
        neon.primary = Color(0, 255, 255)
        neon.secondary = Color(255, 0, 255)
        neon.accent = Color(0, 255, 0)
        neon.glow_intensity = 2.0
        neon.button_hover = Color(0, 255, 255)
        self.available_themes["neon"] = neon
        
        # SUNSET (Закат)
        sunset = Theme("Sunset", ThemeType.SUNSET)
        sunset.background = Color(40, 20, 10)
        sunset.surface = Color(60, 30, 20)
        sunset.primary = Color(255, 150, 50)
        sunset.secondary = Color(255, 200, 100)
        sunset.accent = Color(255, 100, 50)
        self.available_themes["sunset"] = sunset
        
        # FOREST (Лес)
        forest = Theme("Forest", ThemeType.FOREST)
        forest.background = Color(10, 30, 20)
        forest.surface = Color(20, 50, 30)
        forest.primary = Color(100, 255, 150)
        forest.secondary = Color(150, 200, 100)
        forest.accent = Color(200, 255, 100)
        self.available_themes["forest"] = forest
        
        # OCEAN (Океан)
        ocean = Theme("Ocean", ThemeType.OCEAN)
        ocean.background = Color(10, 20, 40)
        ocean.surface = Color(20, 40, 60)
        ocean.primary = Color(100, 200, 255)
        ocean.secondary = Color(100, 255, 200)
        ocean.accent = Color(200, 255, 100)
        ocean.glow_intensity = 1.5
        self.available_themes["ocean"] = ocean
        
        # RETRO (Ретро)
        retro = Theme("Retro", ThemeType.RETRO)
        retro.background = Color(30, 30, 30)
        retro.surface = Color(50, 50, 50)
        retro.primary = Color(255, 200, 0)
        retro.secondary = Color(255, 100, 0)
        retro.text = Color(0, 0, 0)
        retro.glow_intensity = 0.5
        retro.animation_speed = 0.8
        self.available_themes["retro"] = retro
        
        # CYBERPUNK (Киберпанк)
        cyberpunk = Theme("Cyberpunk", ThemeType.CYBERPUNK)
        cyberpunk.background = Color(15, 10, 30)
        cyberpunk.surface = Color(30, 15, 60)
        cyberpunk.primary = Color(255, 0, 255)
        cyberpunk.secondary = Color(0, 255, 255)
        cyberpunk.accent = Color(255, 0, 0)
        cyberpunk.glow_intensity = 2.5
        cyberpunk.animation_speed = 1.2
        self.available_themes["cyberpunk"] = cyberpunk
    
    def set_theme(self, theme_type: ThemeType) -> bool:
        """Установка темы по типу"""
        try:
            theme_key = theme_type.value
            if theme_key in self.available_themes:
                self.current_theme = self.available_themes[theme_key]
                logging.info(f"Theme changed to: {self.current_theme.name}")
                return True
            return False
        except Exception as e:
            logging.error(f"Error setting theme: {e}")
            return False
    
    def get_theme(self) -> Optional[Theme]:
        """Получение текущей темы"""
        return self.current_theme
    
    def get_available_themes(self) -> Dict[str, Theme]:
        """Получение всех доступных тем"""
        return self.available_themes.copy()
    
    def save_theme_preference(self, theme_type: ThemeType) -> None:
        """Сохранение предпочтения темы"""
        try:
            prefs_file = os.path.join(self.data_dir, "theme_preference.json")
            os.makedirs(self.data_dir, exist_ok=True)
            
            with open(prefs_file, 'w', encoding='utf-8') as f:
                json.dump({"current_theme": theme_type.value}, f)
        except Exception as e:
            logging.error(f"Error saving theme preference: {e}")
    
    def load_theme_preference(self) -> Optional[ThemeType]:
        """Загрузка предпочтения темы"""
        try:
            prefs_file = os.path.join(self.data_dir, "theme_preference.json")
            if os.path.exists(prefs_file):
                with open(prefs_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    theme_value = data.get("current_theme", "dark")
                    return ThemeType(theme_value)
        except Exception as e:
            logging.error(f"Error loading theme preference: {e}")
        return None
    
    def load_themes(self) -> None:
        """Загрузка тем из файла"""
        try:
            if os.path.exists(self.themes_file):
                with open(self.themes_file, 'r', encoding='utf-8') as f:
                    themes_data = json.load(f)
                    # Здесь можно добавить загрузку кастомных тем
        except Exception as e:
            logging.error(f"Error loading themes: {e}")
    
    def save_themes(self) -> None:
        """Сохранение тем в файл"""
        try:
            os.makedirs(self.data_dir, exist_ok=True)
            themes_data = {
                name: theme.to_dict() 
                for name, theme in self.available_themes.items()
            }
            
            with open(self.themes_file, 'w', encoding='utf-8') as f:
                json.dump(themes_data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logging.error(f"Error saving themes: {e}")


class ThemeSelector:
    """UI компонент для выбора темы"""
    
    def __init__(self, x: int, y: int, width: int, height: int,
                 theme_manager: ThemeManager) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.theme_manager = theme_manager
        self.selected_theme = theme_manager.current_theme.theme_type if theme_manager.current_theme else ThemeType.DARK
        self.hovered_theme: Optional[ThemeType] = None
    
    def update(self, mouse_pos: Tuple[int, int]) -> Optional[ThemeType]:
        """Обновление выбора темы"""
        if self.rect.collidepoint(mouse_pos):
            # Логика выбора темы
            pass
        return None
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        """Отрисовка селектора тем"""
        try:
            import pygame
            
            # Фон
            pygame.draw.rect(screen, (20, 20, 40), self.rect)
            pygame.draw.rect(screen, (100, 150, 255), self.rect, 2)
            
            # Список тем
            themes = self.theme_manager.get_available_themes()
            theme_size = int(self.rect.width / min(len(themes), 3))
            
            y_offset = self.rect.y + 10
            x_offset = self.rect.x + 10
            col = 0
            
            for theme_key, theme in list(themes.items())[:6]:
                # Квадрат темы
                theme_rect = pygame.Rect(x_offset, y_offset, theme_size - 15, 30)
                pygame.draw.rect(screen, theme.background.to_tuple(), theme_rect)
                pygame.draw.rect(screen, theme.border.to_tuple(), theme_rect, 
                               2 if theme.theme_type == self.selected_theme else 1)
                
                # Название
                name_text = font.render(theme.name[:4], True, (255, 255, 255))
                screen.blit(name_text, (x_offset + 5, y_offset + 5))
                
                x_offset += theme_size
                col += 1
                if col >= 3:
                    col = 0
                    x_offset = self.rect.x + 10
                    y_offset += 50
        
        except Exception as e:
            logging.error(f"Error drawing theme selector: {e}")


# Импорт необходимого модуля
try:
    import pygame
except ImportError:
    pass
