import pygame
import logging
from typing import List, Tuple, Optional

class Animation:
    """Класс для управления анимациями спрайтов"""
    def __init__(self, frames: List[pygame.Surface], frame_duration: int = 10, loop: bool = True) -> None:
        self.frames = frames
        self.frame_duration = frame_duration
        self.loop = loop
        self.current_frame = 0
        self.frame_timer = 0
        self.finished = False

    def update(self) -> None:
        """Обновление анимации"""
        try:
            if self.finished and not self.loop:
                return

            self.frame_timer += 1
            if self.frame_timer >= self.frame_duration:
                self.frame_timer = 0
                self.current_frame += 1

                if self.current_frame >= len(self.frames):
                    if self.loop:
                        self.current_frame = 0
                    else:
                        self.current_frame = len(self.frames) - 1
                        self.finished = True
        except Exception as e:
            logging.error(f"Error updating animation: {e}")

    def get_current_frame(self) -> pygame.Surface:
        """Получение текущего кадра"""
        try:
            return self.frames[self.current_frame]
        except Exception as e:
            logging.error(f"Error getting current frame: {e}")
            return self.frames[0] if self.frames else None

    def reset(self) -> None:
        """Сброс анимации"""
        try:
            self.current_frame = 0
            self.frame_timer = 0
            self.finished = False
        except Exception as e:
            logging.error(f"Error resetting animation: {e}")

    def is_finished(self) -> bool:
        """Проверка, завершена ли анимация"""
        return self.finished

class Animator:
    """Менеджер анимаций для игровых объектов"""
    def __init__(self) -> None:
        self.animations: dict = {}
        self.current_animation: Optional[str] = None

    def add_animation(self, name: str, animation: Animation) -> None:
        """Добавление анимации"""
        try:
            self.animations[name] = animation
        except Exception as e:
            logging.error(f"Error adding animation {name}: {e}")

    def set_animation(self, name: str) -> None:
        """Установка текущей анимации"""
        try:
            if name in self.animations and self.current_animation != name:
                self.current_animation = name
                self.animations[name].reset()
        except Exception as e:
            logging.error(f"Error setting animation {name}: {e}")

    def update(self) -> None:
        """Обновление текущей анимации"""
        try:
            if self.current_animation and self.current_animation in self.animations:
                self.animations[self.current_animation].update()
        except Exception as e:
            logging.error(f"Error updating animator: {e}")

    def get_current_frame(self) -> Optional[pygame.Surface]:
        """Получение текущего кадра текущей анимации"""
        try:
            if self.current_animation and self.current_animation in self.animations:
                return self.animations[self.current_animation].get_current_frame()
            return None
        except Exception as e:
            logging.error(f"Error getting current frame from animator: {e}")
            return None

    def is_finished(self, name: str) -> bool:
        """Проверка, завершена ли анимация"""
        try:
            if name in self.animations:
                return self.animations[name].is_finished()
            return False
        except Exception as e:
            logging.error(f"Error checking if animation {name} is finished: {e}")
            return False