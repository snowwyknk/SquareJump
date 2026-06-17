"""
Расширенные улучшения для существующих классов игры
Добавляет новые функции и повышает качество кода
"""

import pygame
import logging
import math
from typing import List, Dict, Tuple, Optional
from src.particles import ParticleSystem


class EnhancedPlayer:
    """Расширенные улучшения для класса Player"""
    
    # Система умений и активаций
    ABILITIES = {
        "double_jump": {
            "cost": 20,
            "cooldown": 0,
            "duration": 0,
            "enabled": True
        },
        "shield": {
            "cost": 30,
            "cooldown": 5,
            "duration": 3,
            "enabled": True
        },
        "dash": {
            "cost": 25,
            "cooldown": 2,
            "duration": 0.5,
            "enabled": False  # Заблокирована до разблокировки
        },
        "slow_time": {
            "cost": 50,
            "cooldown": 10,
            "duration": 3,
            "enabled": False
        }
    }
    
    def __init__(self, player_instance) -> None:
        """Инициализация расширений Player"""
        self.player = player_instance
        self.abilities = {k: v.copy() for k, v in self.ABILITIES.items()}
        self.ability_cooldowns: Dict[str, int] = {}
        self.active_abilities: Dict[str, int] = {}
        
        # Статистика
        self.total_distance = 0.0
        self.max_height = 0.0
        self.current_speed_multiplier = 1.0
        self.invincible_effects = []
        
        # Улучшения
        self.upgrade_level = {
            "speed": 1,
            "jump_power": 1,
            "size": 1,
            "energy_regen": 1
        }
    
    def activate_ability(self, ability_name: str, energy: float) -> bool:
        """Активация умения"""
        try:
            if ability_name not in self.abilities:
                return False
            
            ability = self.abilities[ability_name]
            
            # Проверка доступности
            if not ability["enabled"]:
                return False
            
            # Проверка энергии
            if energy < ability["cost"]:
                return False
            
            # Проверка кулдауна
            current_cooldown = self.ability_cooldowns.get(ability_name, 0)
            if current_cooldown > 0:
                return False
            
            # Активируем умение
            self.active_abilities[ability_name] = ability["duration"]
            self.ability_cooldowns[ability_name] = ability["cooldown"]
            
            logging.info(f"Ability activated: {ability_name}")
            return True
        
        except Exception as e:
            logging.error(f"Error activating ability: {e}")
            return False
    
    def update_abilities(self) -> None:
        """Обновление состояния умений"""
        try:
            # Обновление кулдаунов
            for ability_name in list(self.ability_cooldowns.keys()):
                self.ability_cooldowns[ability_name] -= 1
                if self.ability_cooldowns[ability_name] <= 0:
                    del self.ability_cooldowns[ability_name]
            
            # Обновление активных умений
            for ability_name in list(self.active_abilities.keys()):
                self.active_abilities[ability_name] -= 1
                if self.active_abilities[ability_name] <= 0:
                    del self.active_abilities[ability_name]
        
        except Exception as e:
            logging.error(f"Error updating abilities: {e}")
    
    def unlock_ability(self, ability_name: str) -> bool:
        """Разблокировка умения"""
        try:
            if ability_name in self.abilities:
                self.abilities[ability_name]["enabled"] = True
                logging.info(f"Ability unlocked: {ability_name}")
                return True
            return False
        except Exception as e:
            logging.error(f"Error unlocking ability: {e}")
            return False
    
    def upgrade_ability(self, ability_name: str) -> bool:
        """Улучшение умения (снижение стоимости/кулдауна)"""
        try:
            if ability_name in self.abilities:
                self.abilities[ability_name]["cost"] = max(10, self.abilities[ability_name]["cost"] - 5)
                self.abilities[ability_name]["cooldown"] = max(0, self.abilities[ability_name]["cooldown"] - 1)
                logging.info(f"Ability upgraded: {ability_name}")
                return True
            return False
        except Exception as e:
            logging.error(f"Error upgrading ability: {e}")
            return False
    
    def get_ability_info(self, ability_name: str) -> Optional[Dict]:
        """Получение информации об умении"""
        return self.abilities.get(ability_name)
    
    def is_ability_active(self, ability_name: str) -> bool:
        """Проверка активности умения"""
        return ability_name in self.active_abilities and self.active_abilities[ability_name] > 0


class EnhancedObstacle:
    """Расширенные улучшения для препятствий"""
    
    def __init__(self, obstacle_instance) -> None:
        """Инициализация расширений Obstacle"""
        self.obstacle = obstacle_instance
        self.particle_system = ParticleSystem(max_particles=100)
        
        # Визуальные эффекты
        self.glow_radius = 0
        self.glow_speed = 0.1
        self.damage_amount = 1
        self.bounce_force = 5.0
        self.sound_effect = None
        
        # Поведение
        self.patrol_range = 100
        self.patrol_speed = 2.0
        self.aggro_range = 200
        self.is_aggressive = False
    
    def draw_with_effects(self, screen: pygame.Surface, time_ms: int) -> None:
        """Отрисовка с улучшенными эффектами"""
        try:
            # Основной объект
            rect = self.obstacle.get_rect()
            if rect:
                pygame.draw.rect(screen, self.obstacle.color, rect, border_radius=5)
                
                # Свечение
                glow_intensity = 100 + int(50 * math.sin(time_ms * 0.01))
                glow_color = tuple(min(255, c + glow_intensity) for c in self.obstacle.color)
                pygame.draw.rect(screen, glow_color, rect, 3, border_radius=5)
            
            # Частицы
            self.particle_system.draw(screen)
        
        except Exception as e:
            logging.error(f"Error drawing obstacle with effects: {e}")
    
    def trigger_collision_effect(self, x: float, y: float) -> None:
        """Эффект при столкновении"""
        try:
            # Добавляем частицы
            self.particle_system.add_particles(x, y, self.obstacle.color, 
                                             count=10, speed=3.0, lifetime=20)
            
            # Воспроизведение звука (если доступен)
            if self.sound_effect:
                self.sound_effect.play()
        
        except Exception as e:
            logging.error(f"Error triggering collision effect: {e}")
    
    def update(self) -> None:
        """Обновление эффектов"""
        self.particle_system.update()


class EnhancedParticleSystem:
    """Расширенная система частиц с улучшенной графикой"""
    
    def __init__(self, max_particles: int = 300) -> None:
        self.particles: List[Dict] = []
        self.max_particles = max_particles
        self.emitters: List[Dict] = []
    
    def add_emitter(self, x: float, y: float, color: Tuple[int, int, int],
                   duration: int, particle_count: int, speed: float) -> None:
        """Добавление источника частиц"""
        try:
            emitter = {
                "x": x,
                "y": y,
                "color": color,
                "duration": duration,
                "particle_count": particle_count,
                "speed": speed,
                "time": 0
            }
            self.emitters.append(emitter)
        except Exception as e:
            logging.error(f"Error adding emitter: {e}")
    
    def add_particles(self, x: float, y: float, color: Tuple[int, int, int],
                     count: int = 5, speed: float = 2.0, lifetime: int = 30,
                     size_variation: int = 3, spread_angle: float = 360) -> None:
        """Добавление частиц с улучшенными параметрами"""
        try:
            if len(self.particles) > self.max_particles - count:
                self.particles = self.particles[count:]
            
            angle_step = spread_angle / max(1, count)
            
            for i in range(count):
                angle = (i * angle_step) * (math.pi / 180)
                
                particle = {
                    "x": x,
                    "y": y,
                    "vx": speed * math.cos(angle),
                    "vy": speed * math.sin(angle),
                    "color": color,
                    "lifetime": lifetime,
                    "max_lifetime": lifetime,
                    "size": max(1, 2 + (i % size_variation)),
                    "gravity": 0.1,
                    "rotation": 0,
                    "angular_velocity": 5
                }
                self.particles.append(particle)
        
        except Exception as e:
            logging.error(f"Error adding particles: {e}")
    
    def update(self) -> None:
        """Обновление всех частиц и эмиттеров"""
        try:
            # Обновление эмиттеров
            for emitter in list(self.emitters):
                emitter["time"] += 1
                if emitter["time"] % 5 == 0:
                    self.add_particles(emitter["x"], emitter["y"], 
                                     emitter["color"],
                                     emitter["particle_count"],
                                     emitter["speed"])
                
                if emitter["time"] >= emitter["duration"]:
                    self.emitters.remove(emitter)
            
            # Обновление частиц
            self.particles = [
                p for p in self.particles
                if self._update_particle(p)
            ]
        
        except Exception as e:
            logging.error(f"Error updating particle system: {e}")
    
    def _update_particle(self, particle: Dict) -> bool:
        """Обновление одной частицы"""
        try:
            particle["x"] += particle["vx"]
            particle["y"] += particle["vy"]
            particle["vy"] += particle["gravity"]
            particle["lifetime"] -= 1
            particle["rotation"] += particle["angular_velocity"]
            return particle["lifetime"] > 0
        except Exception as e:
            logging.error(f"Error updating particle: {e}")
            return False
    
    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка частиц с эффектами"""
        try:
            for particle in self.particles:
                alpha = int(255 * (particle["lifetime"] / particle["max_lifetime"]))
                size = particle["size"]
                
                # Создание поверхности для частицы
                surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
                color = particle["color"] + (alpha,) if len(particle["color"]) == 3 else particle["color"]
                
                # Рисование частицы
                pygame.draw.circle(surf, color, (size, size), size)
                
                # Блеск
                if alpha > 100:
                    shine_color = (255, 255, 255, alpha // 2)
                    pygame.draw.circle(surf, shine_color, (size // 2, size // 2), size // 3)
                
                # Применение поворота
                if particle["rotation"] != 0:
                    surf = pygame.transform.rotate(surf, particle["rotation"])
                
                # Рисование на экран
                screen.blit(surf, (particle["x"] - size, particle["y"] - size))
        
        except Exception as e:
            logging.error(f"Error drawing particles: {e}")


class PerformanceMonitor:
    """Монитор производительности для отладки"""
    
    def __init__(self) -> None:
        self.fps = 0
        self.frame_times: List[float] = []
        self.max_frames = 60
        self.particles_count = 0
        self.obstacles_count = 0
        self.collision_checks = 0
    
    def record_frame_time(self, frame_time: float) -> None:
        """Запись времени кадра"""
        self.frame_times.append(frame_time)
        if len(self.frame_times) > self.max_frames:
            self.frame_times.pop(0)
        
        if self.frame_times:
            avg_time = sum(self.frame_times) / len(self.frame_times)
            self.fps = 1000.0 / avg_time if avg_time > 0 else 0
    
    def draw_stats(self, screen: pygame.Surface, font: pygame.font.Font, x: int = 10, y: int = 10) -> None:
        """Отрисовка статистики производительности"""
        try:
            stats = [
                f"FPS: {self.fps:.1f}",
                f"Particles: {self.particles_count}",
                f"Obstacles: {self.obstacles_count}",
                f"Collisions: {self.collision_checks}"
            ]
            
            for i, stat in enumerate(stats):
                text = font.render(stat, True, (255, 100, 100))
                screen.blit(text, (x, y + i * 25))
        
        except Exception as e:
            logging.error(f"Error drawing stats: {e}")
    
    def get_average_frame_time(self) -> float:
        """Получение среднего времени кадра"""
        if self.frame_times:
            return sum(self.frame_times) / len(self.frame_times)
        return 16.67  
    
    def get_debug_info(self) -> Dict:
        """Получение отладочной информации"""
        return {
            "fps": self.fps,
            "avg_frame_time": self.get_average_frame_time(),
            "particles_count": self.particles_count,
            "obstacles_count": self.obstacles_count,
            "collision_checks": self.collision_checks
        }
