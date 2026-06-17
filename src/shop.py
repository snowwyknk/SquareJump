import logging
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from src.localization import Localization

class ShopItem:
    def __init__(self, name_key: str, description_key: str, cost: int, effect_type: str, localization: 'Localization') -> None:
        self.name_key = name_key
        self.description_key = description_key
        self.cost = cost
        self.effect_type = effect_type
        self.localization = localization

    def get_name(self) -> str:
        """Получение локализованного названия"""
        try:
            return self.localization.get(self.name_key)
        except Exception as e:
            logging.error(f"Error getting shop item name: {e}")
            return self.name_key

    def get_description(self) -> str:
        """Получение локализованного описания"""
        try:
            return self.localization.get(self.description_key)
        except Exception as e:
            logging.error(f"Error getting shop item description: {e}")
            return self.description_key