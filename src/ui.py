import pygame
import logging
from typing import Callable, Optional, Tuple, List
from src.localization import Localization

class Button:
    """Класс кнопки с улучшенным UX"""
    def __init__(self, x: int, y: int, width: int, height: int, text: str,
                 font: pygame.font.Font, normal_color: Tuple[int, int, int],
                 hover_color: Tuple[int, int, int], click_color: Tuple[int, int, int],
                 text_color: Tuple[int, int, int] = (255, 255, 255),
                 border_radius: int = 10, shadow_offset: int = 3) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.normal_color = normal_color
        self.hover_color = hover_color
        self.click_color = click_color
        self.text_color = text_color
        self.border_radius = border_radius
        self.shadow_offset = shadow_offset
        self.is_hovered = False
        self.is_clicked = False
        self.callback: Optional[Callable] = None

    def update(self, mouse_pos: Tuple[int, int], mouse_pressed: bool) -> bool:
        """Обновление состояния кнопки"""
        try:
            self.is_hovered = self.rect.collidepoint(mouse_pos)
            if self.is_hovered and mouse_pressed:
                self.is_clicked = True
                if self.callback:
                    self.callback()
                return True
            else:
                self.is_clicked = False
            return False
        except Exception as e:
            logging.error(f"Error updating button: {e}")
            return False

    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка кнопки"""
        try:
            # Тень
            shadow_rect = self.rect.move(self.shadow_offset, self.shadow_offset)
            pygame.draw.rect(screen, (0, 0, 0, 100), shadow_rect, border_radius=self.border_radius)

            # Основной цвет
            color = self.click_color if self.is_clicked else (self.hover_color if self.is_hovered else self.normal_color)
            pygame.draw.rect(screen, color, self.rect, border_radius=self.border_radius)

            # Граница
            pygame.draw.rect(screen, (255, 255, 255), self.rect, 2, border_radius=self.border_radius)

            # Текст
            text_surf = self.font.render(self.text, True, self.text_color)
            text_rect = text_surf.get_rect(center=self.rect.center)
            screen.blit(text_surf, text_rect)
        except Exception as e:
            logging.error(f"Error drawing button: {e}")

    def set_callback(self, callback: Callable) -> None:
        """Установка callback функции"""
        self.callback = callback

class ProgressBar:
    """Класс полосы прогресса"""
    def __init__(self, x: int, y: int, width: int, height: int,
                 bg_color: Tuple[int, int, int], fg_color: Tuple[int, int, int],
                 border_color: Tuple[int, int, int] = (255, 255, 255),
                 border_width: int = 2) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.border_color = border_color
        self.border_width = border_width
        self.progress = 0.0  # 0.0 to 1.0

    def set_progress(self, progress: float) -> None:
        """Установка прогресса (0.0 - 1.0)"""
        try:
            self.progress = max(0.0, min(1.0, progress))
        except Exception as e:
            logging.error(f"Error setting progress: {e}")

    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка полосы прогресса"""
        try:
            # Фон
            pygame.draw.rect(screen, self.bg_color, self.rect)

            # Граница
            pygame.draw.rect(screen, self.border_color, self.rect, self.border_width)

            # Прогресс
            progress_width = int(self.rect.width * self.progress)
            progress_rect = pygame.Rect(self.rect.x, self.rect.y, progress_width, self.rect.height)
            pygame.draw.rect(screen, self.fg_color, progress_rect)
        except Exception as e:
            logging.error(f"Error drawing progress bar: {e}")

class Tooltip:
    """Класс подсказки"""
    def __init__(self, font: pygame.font.Font, bg_color: Tuple[int, int, int] = (0, 0, 0),
                 text_color: Tuple[int, int, int] = (255, 255, 255),
                 border_color: Tuple[int, int, int] = (255, 255, 255),
                 padding: int = 10) -> None:
        self.font = font
        self.bg_color = bg_color
        self.text_color = text_color
        self.border_color = border_color
        self.padding = padding
        self.text = ""
        self.visible = False
        self.x = 0
        self.y = 0

    def show(self, text: str, x: int, y: int) -> None:
        """Показать подсказку"""
        try:
            self.text = text
            self.x = x
            self.y = y
            self.visible = True
        except Exception as e:
            logging.error(f"Error showing tooltip: {e}")

    def hide(self) -> None:
        """Скрыть подсказку"""
        self.visible = False

    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка подсказки"""
        try:
            if not self.visible or not self.text:
                return

            # Рендер текста
            lines = self.text.split('\n')
            text_surfaces = [self.font.render(line, True, self.text_color) for line in lines]

            # Размеры
            max_width = max(surf.get_width() for surf in text_surfaces)
            total_height = sum(surf.get_height() for surf in text_surfaces)

            # Фон
            bg_rect = pygame.Rect(self.x, self.y,
                                max_width + 2 * self.padding,
                                total_height + 2 * self.padding)
            pygame.draw.rect(screen, self.bg_color, bg_rect)
            pygame.draw.rect(screen, self.border_color, bg_rect, 2)

            # Текст
            y_offset = self.y + self.padding
            for surf in text_surfaces:
                screen.blit(surf, (self.x + self.padding, y_offset))
                y_offset += surf.get_height()
        except Exception as e:
            logging.error(f"Error drawing tooltip: {e}")

class UIManager:
    """Менеджер UI элементов"""
    def __init__(self) -> None:
        self.buttons: List[Button] = []
        self.progress_bars: List[ProgressBar] = []
        self.tooltip = Tooltip(pygame.font.Font(None, 24))

    def add_button(self, button: Button) -> None:
        """Добавление кнопки"""
        try:
            self.buttons.append(button)
        except Exception as e:
            logging.error(f"Error adding button: {e}")

    def add_progress_bar(self, progress_bar: ProgressBar) -> None:
        """Добавление полосы прогресса"""
        try:
            self.progress_bars.append(progress_bar)
        except Exception as e:
            logging.error(f"Error adding progress bar: {e}")

    def update(self, mouse_pos: Tuple[int, int], mouse_pressed: bool) -> None:
        """Обновление всех UI элементов"""
        try:
            for button in self.buttons:
                button.update(mouse_pos, mouse_pressed)
        except Exception as e:
            logging.error(f"Error updating UI manager: {e}")

    def draw(self, screen: pygame.Surface) -> None:
        """Отрисовка всех UI элементов"""
        try:
            for button in self.buttons:
                button.draw(screen)
            for progress_bar in self.progress_bars:
                progress_bar.draw(screen)
            self.tooltip.draw(screen)
        except Exception as e:
            logging.error(f"Error drawing UI manager: {e}")

    def show_tooltip(self, text: str, x: int, y: int) -> None:
        """Показать подсказку"""
        self.tooltip.show(text, x, y)

    def hide_tooltip(self) -> None:
        """Скрыть подсказку"""
        self.tooltip.hide()