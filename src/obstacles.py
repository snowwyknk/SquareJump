import math
import random
import logging
from typing import Optional, Tuple, Union
import pygame
from src.enums import ObstacleType, BonusType

class Obstacle:
    def __init__(self, x: float, y: float, obstacle_type: Union[ObstacleType, str], width: int = 60, height: int = 60, color: Optional[Tuple[int, int, int]] = None) -> None:
        self.x = x
        self.y = y
        if isinstance(obstacle_type, ObstacleType):
            self.type = obstacle_type
        else:
            try:
                self.type = ObstacleType(obstacle_type)
            except ValueError:
                self.type = obstacle_type
        self.w = width
        self.h = height
        self.color = color or (255, 0, 0)

        # Дополнительные свойства
        self.move_speed = 0.0
        self.move_direction = 1
        self.original_y = y

        # Свойства для улучшенной генерации
        self.bounce_power = 1.0
        self.disappear_timer = 0
        self.visible = True
        self.pulse_phase = random.random() * math.pi * 2

    def update(self, game_speed: float) -> None:
        """Обновление позиции препятствия"""
        try:
            self.x -= game_speed

            # Анимация пульсации
            self.pulse_phase += 0.05

            # Движение для движущихся шипов
            obstacle_type_str = self.type.value if isinstance(self.type, ObstacleType) else self.type
            if obstacle_type_str == ObstacleType.MOVING_SPIKE.value:
                self.y += self.move_speed * self.move_direction
                if self.y > self.original_y + 50 or self.y < self.original_y - 50:
                    self.move_direction *= -1

            # Вращение для вращающихся шипов
            if obstacle_type_str == ObstacleType.ROTATING_SPIKE.value:
                if not hasattr(self, 'rotation_angle'):
                    self.rotation_angle = 0.0
                if not hasattr(self, 'rotation_speed'):
                    self.rotation_speed = 3.0
                self.rotation_angle += self.rotation_speed

            # Обновление таймера для исчезающих платформ
            if obstacle_type_str == ObstacleType.DISAPPEARING_PLATFORM.value and self.visible:
                self.disappear_timer -= 1
                if self.disappear_timer <= 0:
                    self.visible = False
        except Exception as e:
            logging.error(f"Error updating obstacle: {e}")

    def get_rect(self) -> pygame.Rect:
        """Получение прямоугольника препятствия"""
        try:
            return pygame.Rect(self.x, self.y, self.w, self.h)
        except Exception as e:
            logging.error(f"Error getting obstacle rect: {e}")
            return None

    def is_off_screen(self) -> bool:
        """Проверка, вышло ли препятствие за экран"""
        try:
            return self.x < -100
        except Exception as e:
            logging.error(f"Error checking if obstacle is off screen: {e}")
            return False

    def get_pulse_offset(self) -> float:
        """Возвращает смещение для анимации пульсации"""
        try:
            return math.sin(self.pulse_phase) * 2
        except Exception as e:
            logging.error(f"Error getting pulse offset: {e}")
            return 0.0

class Amethyst:
    def __init__(self, x: float, y: float, size: int = 30) -> None:
        self.x = x
        self.y = y
        self.size = size
        self.collected = False
        self.float_offset = random.random() * math.pi * 2
        self.rotation = 0.0

    def update(self, game_speed: float) -> None:
        """Обновление позиции аметиста с анимацией"""
        try:
            self.x -= game_speed

            # Анимация плавания
            self.float_offset += 0.05
            self.rotation += 2
        except Exception as e:
            logging.error(f"Error updating amethyst: {e}")

    def get_rect(self) -> pygame.Rect:
        """Получение прямоугольника аметиста"""
        try:
            return pygame.Rect(self.x - 2, self.y - 2, self.size + 4, self.size + 4)
        except Exception as e:
            logging.error(f"Error getting amethyst rect: {e}")
            return None

    def is_off_screen(self) -> bool:
        """Проверка, вышел ли аметист за экран"""
        try:
            return self.x < -50
        except Exception as e:
            logging.error(f"Error checking if amethyst is off screen: {e}")
            return False

    def get_float_y(self) -> float:
        """Возвращает Y позицию с учетом плавающей анимации"""
        try:
            return self.y + math.sin(self.float_offset) * 3
        except Exception as e:
            logging.error(f"Error getting float y: {e}")
            return self.y

    def get_current_size(self) -> float:
        """Возвращает размер с учетом пульсации"""
        try:
            pulse = math.sin(self.float_offset * 2) * 2
            return self.size + pulse
        except Exception as e:
            logging.error(f"Error getting current size: {e}")
            return self.size

class Bonus:
    """Класс для бонусов (магнит, замедление времени, щит)"""
    def __init__(self, x: float, y: float, bonus_type: Optional[Union[BonusType, str]] = None) -> None:
        self.x = x
        self.y = y
        # Поддержка как Enum, так и строк для обратной совместимости
        if bonus_type is None:
            bonus_type = BonusType.MAGNET
        if isinstance(bonus_type, BonusType):
            self.type = bonus_type
        else:
            try:
                self.type = BonusType(bonus_type)
            except ValueError:
                self.type = bonus_type
        self.size = 25
        self.collected = False
        self.float_offset = random.random() * math.pi * 2
        self.rotation = 0.0
        self.pulse_phase = 0.0

        # Цвета для разных типов бонусов
        self.colors = {
            BonusType.MAGNET.value: (0, 255, 255),  # Cyan
            BonusType.SLOW_TIME.value: (255, 165, 0),  # Orange
            BonusType.SHIELD.value: (0, 255, 0),  # Green
            BonusType.SPEED_BOOST.value: (255, 0, 255)  # Magenta
        }

    def update(self, game_speed: float) -> None:
        """Обновление позиции бонуса"""
        try:
            self.x -= game_speed
            self.float_offset += 0.05
            self.rotation += 3
            self.pulse_phase += 0.1
        except Exception as e:
            logging.error(f"Error updating bonus: {e}")

    def get_rect(self) -> pygame.Rect:
        """Получение прямоугольника бонуса"""
        try:
            return pygame.Rect(self.x - 2, self.y - 2, self.size + 4, self.size + 4)
        except Exception as e:
            logging.error(f"Error getting bonus rect: {e}")
            return None

    def is_off_screen(self) -> bool:
        """Проверка, вышел ли бонус за экран"""
        try:
            return self.x < -50
        except Exception as e:
            logging.error(f"Error checking if bonus is off screen: {e}")
            return False

    def get_float_y(self) -> float:
        """Возвращает Y позицию с учетом плавающей анимации"""
        try:
            return self.y + math.sin(self.float_offset) * 5
        except Exception as e:
            logging.error(f"Error getting float y: {e}")
            return self.y

    def get_color(self) -> Tuple[int, int, int]:
        """Возвращает цвет бонуса с пульсацией"""
        try:
            bonus_type_str = self.type.value if isinstance(self.type, BonusType) else self.type
            base_color = self.colors.get(bonus_type_str, (255, 255, 255))
            pulse = int(math.sin(self.pulse_phase) * 30)
            return tuple(min(255, max(0, c + pulse)) for c in base_color)
        except Exception as e:
            logging.error(f"Error getting bonus color: {e}")
            return (255, 255, 255)