import random
import logging
from typing import List, Dict, Tuple
import pygame

class ParticleSystem:
    """УЛУЧШЕННАЯ система частиц"""
    def __init__(self, max_particles: int = 200) -> None:
        self.particles: List[Dict] = []
        self.max_particles = max_particles

    def add_particles(self, x: float, y: float, color: Tuple[int, int, int], count: int = 5, speed: float = 2.0, lifetime: int = 30, size_variation: int = 3) -> None:
        """Добавление частиц"""
        try:
            if len(self.particles) > self.max_particles - count:
                self.particles = self.particles[count:]

            for _ in range(count):
                particle = {
                    'x': x,
                    'y': y,
                    'vx': random.uniform(-speed, speed),
                    'vy': random.uniform(-speed, speed),
                    'color': color,
                    'lifetime': lifetime,
                    'max_lifetime': lifetime,
                    'size': random.randint(2, 2 + size_variation),
                    'gravity': random.uniform(0.05, 0.15)
                }
                self.particles.append(particle)
        except Exception as e:
            logging.error(f"Error adding particles: {e}")

    def update(self) -> None:
        """Обновление частиц (оптимизировано)"""
        try:
            # Используем list comprehension для более эффективного удаления
            self.particles = [
                particle for particle in self.particles
                if self._update_particle(particle)
            ]
        except Exception as e:
            logging.error(f"Error updating particles: {e}")

    def _update_particle(self, particle: Dict) -> bool:
        """Обновление одной частицы, возвращает True если частица жива"""
        try:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += particle['gravity']
            particle['lifetime'] -= 1
            return particle['lifetime'] > 0
        except Exception as e:
            logging.error(f"Error updating particle: {e}")
            return False

    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка частиц"""
        try:
            for particle in self.particles:
                alpha = int(255 * (particle['lifetime'] / particle['max_lifetime']))
                color = list(particle['color'])

                if len(color) == 3:
                    color.append(alpha)
                else:
                    color[3] = alpha

                size = particle['size']
                surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)

                pygame.draw.circle(surf, color, (size, size), size)

                if alpha > 150:
                    glow_color = list(color[:3]) + [alpha // 3]
                    pygame.draw.circle(surf, glow_color, (size, size), size * 1.5)

                screen.blit(surf, (particle['x'] - size, particle['y'] - size))
        except Exception as e:
            logging.error(f"Error drawing particles: {e}")
    
    def create_enhanced_particle(self, x: float, y: float, color: Tuple[int, int, int], 
                                speed: float = 2.0, lifetime: int = 30, glow: bool = False) -> Dict:
        """Создание улучшенной частицы с возможностью свечения"""
        return {
            'x': x,
            'y': y,
            'vx': random.uniform(-speed, speed),
            'vy': random.uniform(-speed, speed),
            'color': color,
            'lifetime': lifetime,
            'max_lifetime': lifetime,
            'size': random.randint(2, 5),
            'gravity': random.uniform(0.05, 0.15),
            'glow': glow,
            'glow_intensity': random.uniform(0.5, 1.5) if glow else 0
        }
    
    def integrate_enhanced_particles(self, enhanced_particles_list: List[Dict]) -> None:
        """Интеграция улучшенных частиц из pygame-particles"""
        try:
            for ep in enhanced_particles_list:
                if len(self.particles) < self.max_particles:
                    self.particles.append(ep)
        except Exception as e:
            logging.error(f"Error integrating enhanced particles: {e}")