import math
import logging
import pygame
from typing import Optional, Tuple
from src.localization import Localization

# ============================================================================
# КОНСТАНТЫ ДЛЯ СИСТЕМЫ ПРОКАЧКИ СКИНОВ
# ============================================================================
MAX_SKIN_LEVEL = 15
EXP_PER_LEVEL = [0, 100, 250, 500, 1000, 1500, 2200, 3000, 4000, 5000,
                 6100, 7300, 8600, 10000, 11500, 13000]

class Player:
    def __init__(self, x: float, y: float, size: int = 55, localization: Optional[Localization] = None) -> None:
        self.x = x
        self.y = y
        self.size = size
        self.vy = 0.0
        self.on_ground = False
        self.jumps_left = 2
        self.alive = True
        self.invincible = False
        self.invincible_timer = 0
        self.has_double_jump = True
        if self.has_double_jump:
            self.jumps_left = 3
        self.has_shield = False
        self.speed_boost_timer = 0

        # Локализация
        self.localization = localization or Localization()

        # Атрибуты для прокачки скинов
        self.skin_level = 1
        self.skin_exp = 0
        self.total_exp = 0
        self.completed_levels = 0
        
        # Система здоровья и энергии
        self.max_health = 100
        self.health = self.max_health
        self.max_energy = 100
        self.energy = self.max_energy

    def update(self, gravity: float, max_fall_speed: float, air_resistance: float = 0.98) -> None:
        """Обновление состояния игрока"""
        try:
            # Применяем гравитацию с сопротивлением воздуха
            self.vy += gravity
            self.vy *= air_resistance

            # Ограничиваем максимальную скорость падения
            if self.vy > max_fall_speed:
                self.vy = max_fall_speed
            elif self.vy < -max_fall_speed * 1.5:
                self.vy = -max_fall_speed * 1.5

            self.y += self.vy

            # Обновление таймеров
            if self.speed_boost_timer > 0:
                self.speed_boost_timer -= 1
            if self.invincible_timer > 0:
                self.invincible_timer -= 1
            else:
                self.invincible = False
            
            # Восстановление энергии со временем
            if self.energy < self.max_energy:
                self.energy = min(self.max_energy, self.energy + 0.1)
        except Exception as e:
            logging.error(f"Error updating player: {e}")

    def jump(self, jump_force: float) -> Tuple[bool, int]:
        """Выполнение прыжка"""
        try:
            if self.jumps_left > 0:
                self.vy = jump_force
                self.jumps_left -= 1
                self.on_ground = False

                # Визуальный эффект при прыжке
                effect_size = min(10, 5 + self.skin_level // 3)
                return True, effect_size
            return False, 0
        except Exception as e:
            logging.error(f"Error jumping: {e}")
            return False, 0

    def get_rect(self) -> pygame.Rect:
        """Получение прямоугольника игрока для коллизий"""
        try:
            import pygame
            return pygame.Rect(self.x, self.y, self.size, self.size)
        except Exception as e:
            logging.error(f"Error getting player rect: {e}")
            return None

    def activate_shield(self) -> bool:
        """Активация щита"""
        try:
            if self.has_shield:
                self.invincible = True
                self.invincible_timer = 300
                self.has_shield = False
                return True
            return False
        except Exception as e:
            logging.error(f"Error activating shield: {e}")
            return False

    def activate_speed_boost(self) -> bool:
        """Активация ускорения"""
        try:
            self.speed_boost_timer = 180
            return True
        except Exception as e:
            logging.error(f"Error activating speed boost: {e}")
            return False

    def add_exp(self, amount: int) -> None:
        """Добавление опыта скину"""
        try:
            self.skin_exp += amount
            self.total_exp += amount

            # Проверяем, не пора ли повысить уровень
            while (self.skin_level < MAX_SKIN_LEVEL and
                   self.skin_exp >= EXP_PER_LEVEL[self.skin_level]):
                self.level_up()
        except Exception as e:
            logging.error(f"Error adding exp: {e}")

    def level_up(self) -> None:
        """Повышение уровня скина"""
        try:
            self.skin_level += 1
            logging.info(f"Skin leveled up to {self.skin_level}!")

            # Бонусы при повышении уровня
            if self.skin_level % 5 == 0:
                self.size += 2
                logging.info(f"Player size increased to {self.size}")
        except Exception as e:
            logging.error(f"Error leveling up: {e}")

    def get_exp_percentage(self) -> float:
        """Получение процента заполнения текущего уровня"""
        try:
            if self.skin_level >= MAX_SKIN_LEVEL:
                return 100.0

            current_level_exp = EXP_PER_LEVEL[self.skin_level - 1]
            next_level_exp = EXP_PER_LEVEL[self.skin_level]
            exp_in_current = self.skin_exp - current_level_exp
            exp_needed = next_level_exp - current_level_exp

            if exp_needed == 0:
                return 0.0

            percentage = (exp_in_current / exp_needed) * 100
            return min(100.0, max(0.0, percentage))
        except Exception as e:
            logging.error(f"Error getting exp percentage: {e}")
            return 0.0
    
    def take_damage(self, damage: float) -> bool:
        """Получение урона. Возвращает True если игрок умер"""
        try:
            if self.invincible:
                return False
            
            self.health -= damage
            if self.health <= 0:
                self.health = 0
                self.alive = False
                return True
            
            # Временная неуязвимость после получения урона
            self.invincible = True
            self.invincible_timer = 60  # 1 секунда при 60 FPS
            return False
        except Exception as e:
            logging.error(f"Error taking damage: {e}")
            return False
    
    def heal(self, amount: float) -> None:
        """Восстановление здоровья"""
        try:
            self.health = min(self.max_health, self.health + amount)
        except Exception as e:
            logging.error(f"Error healing: {e}")
    
    def use_energy(self, amount: float) -> bool:
        """Использование энергии. Возвращает True если энергии достаточно"""
        try:
            if self.energy >= amount:
                self.energy -= amount
                return True
            return False
        except Exception as e:
            logging.error(f"Error using energy: {e}")
            return False
    
    def restore_energy(self, amount: float) -> None:
        """Восстановление энергии"""
        try:
            self.energy = min(self.max_energy, self.energy + amount)
        except Exception as e:
            logging.error(f"Error restoring energy: {e}")

    def add_completed_level(self) -> None:
        try:
            self.completed_levels += 1
        except Exception as e:
            logging.error(f"Error adding completed level: {e}")