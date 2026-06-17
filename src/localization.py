# ============================================================================
# КЛАСС ДЛЯ ЛОКАЛИЗАЦИИ
# ============================================================================
class Localization:
    def __init__(self, language: str = 'ru') -> None:
        self.language = language
        self.texts = self.load_texts()

    def load_texts(self) -> dict:
        """Загрузка текстов для текущего языка"""
        texts = {
            'ru': self.get_russian_texts(),
            'en': self.get_english_texts()
        }
        return texts.get(self.language, texts['ru'])

    def get_russian_texts(self) -> dict:
        """Русские тексты"""
        return {
            # Основные заголовки
            'game_title': "Square Jump - Ultimate Edition v2.0",
            'main_menu': "Главное меню",
            'level_select': "Выбор уровня",
            'shop': "Магазин",
            'inventory': "Инвентарь",
            'settings': "Настройки",
            'promo_codes': "Промокоды",
            'skin_progression': "Прогресс скина",
            'achievements': "Достижения",
            'level_editor': "Редактор уровней",
            'daily_chest': "Ежедневный сундук",
            'login': "Вход",

            # Кнопки меню
            'start_game': "Начать игру",
            'level_select_btn': "Выбор уровня",
            'level_editor_btn': "Редактор уровней",
            'shop_btn': "Магазин",
            'inventory_btn': "Инвентарь",
            'daily_chest_btn': "Ежедневный сундук",
            'other_menu': "Прочее",
            'login_logout': "Вход/Выход",
            'promo_codes_btn': "Промокоды",
            'settings_btn': "Настройки",
            'skin_progression_btn': "Прогресс скина",
            'switch_menu': "Старое меню",
            'exit': "Выход",
            'back': "Назад",

            # Сообщения игры
            'game_over': "ИГРА ОКОНЧЕНА",
            'level_complete': "УРОВЕНЬ ПРОЙДЕН!",
            'paused': "ПАУЗА",
            'login_success': "Вход выполнен успешно!",
            'logout_success': "Выход выполнен успешно!",
            'purchase_success': "Покупка успешна!",
            'purchase_failed': "Ошибка покупки!",
            'chest_opened': "Сундук открыт!",
            'chest_already_opened': "Вы уже открывали сундук сегодня!",
            'promo_success': "Промокод активирован!",
            'promo_invalid': "Неверный промокод",
            'promo_used': "Промокод уже использован",

            # Товары магазина
            'shield': "Щит",
            'shield_desc': "Защита от одного препятствия",
            'speed_boost': "Ускорение",
            'speed_boost_desc': "Временное увеличение скорости",
            'extra_life': "Дополнительная жизнь",
            'extra_life_desc': "Одна дополнительная жизнь за игру",
            'double_jump': "Двойной прыжок",
            'double_jump_desc': "Прыжок дважды в воздухе",
            'exp_booster': "Буст опыта",
            'exp_booster_desc': "+20% опыта на 3 уровня",

            # Скины
            'basic_cube': "Базовый куб",
            'gold_cube': "Золотой куб",
            'diamond_cube': "Алмазный куб",
            'fire_cube': "Огненный куб",
            'ice_cube': "Ледяной куб",
            'rainbow_cube': "Радужный куб",
            'owned': "ВЛАДЕЕТЕ",
            'locked': "ЗАБЛОКИРОВАНО",

            # Система прокачки
            'level': "Уровень",
            'exp': "Опыт",
            'total_exp': "Всего опыта",
            'progress': "Прогресс",
            'level_up': "ПОВЫШЕНИЕ УРОВНЯ!",
            'completed_levels': "Пройдено уровней",
            'skin_progress': "Прогресс скина",

            # Статистика игры
            'score': "Счёт",
            'speed': "Скорость",
            'amethysts': "Аметисты",
            'distance': "Дистанция",
            'percentage': "Процент",

            # Управление
            'controls_jump': "ПРОБЕЛ: Прыжок",
            'controls_shield': "H: Щит",
            'controls_boost': "B: Ускорение",
            'controls_pause': "P: Пауза",
            'controls_editor': "1-3: Тип | ЛКМ: Поставить | ПКМ: Удалить",
            'resume': "Продолжить",
            'return_to_menu': "В меню",

            # Промокоды
            'enter_promo': "Введите промокод:",
            'available_codes': "Доступные коды: WELCOME10, JUMP25, GAMER50, ULTIMATE100",

            # Редактор уровней
            'editor_title': "РЕДАКТОР УРОВНЕЙ PRO",
            'objects_count': "Объектов",
            'amethysts_count': "Аметистов",
            'object_type': "Тип",
            'grid': "Сетка",
            'show_grid': "Показать сетку",

            # Настройки
            'resolution': "Разрешение",
            'fullscreen': "Полный экран",
            'music_volume': "Громкость музыки",
            'sfx_volume': "Громкость эффектов",
            'language': "Язык",
            'particle_cap': "Лимит частиц",

            # Состояния
            'on': "ВКЛ",
            'off': "ВЫКЛ",
            'yes': "Да",
            'no': "Нет",
            'confirm_exit_title': "Выход",
            'confirm_exit_text': "Точно хотите закрыть игру?",
            
            # Достижения и их описания на русском
            'achievement_first_jump': "Первый прыжок",
            'achievement_first_jump_desc': "Сделайте свой первый прыжок",
            'achievement_first_level': "Первый уровень",
            'achievement_first_level_desc': "Пройдите первый уровень",
            'achievement_combo_master': "Мастер комбо",
            'achievement_combo_master_desc': "Достигните комбо х50",
            'achievement_speed_demon': "Демон скорости",
            'achievement_speed_demon_desc': "Пройдите уровень со скоростью 10+",
            'achievement_collector': "Коллекционер",
            'achievement_collector_desc': "Соберите все аметисты на одном уровне",
            'achievement_perfectionist': "Перфекционист",
            'achievement_perfectionist_desc': "Пройдите уровень на 100%",
            'achievement_veteran': "Ветеран",
            'achievement_veteran_desc': "Пройдите 10 уровней",
            'achievement_level_master': "Мастер уровней",
            'achievement_level_master_desc': "Пройдите 50 уровней",
            'achievement_amethyst_collector': "Охотник на аметисты",
            'achievement_amethyst_collector_desc': "Соберите 500 аметистов",
            'achievement_speed_racer': "Ракета",
            'achievement_speed_racer_desc': "Пройдите уровень со скоростью 20+",
            'achievement_flawless': "Безупречный",
            'achievement_flawless_desc': "Пройдите 5 уровней подряд без ошибок",
            'achievement_legendary': "Легенда",
            'achievement_legendary_desc': "Пройдите все основные уровни",
        }

    def get_english_texts(self) -> dict:
        """Английские тексты"""
        return {
            # Main titles
            'game_title': "Square Jump - Ultimate Edition v2.0",
            'main_menu': "Main Menu",
            'level_select': "Level Select",
            'shop': "Shop",
            'inventory': "Inventory",
            'settings': "Settings",
            'promo_codes': "Promo Codes",
            'skin_progression': "Skin Progression",
            'achievements': "Achievements",
            'level_editor': "Level Editor",
            'daily_chest': "Daily Chest",
            'login': "Login",

            # Menu buttons
            'start_game': "Start Game",
            'level_select_btn': "Level Select",
            'level_editor_btn': "Level Editor",
            'shop_btn': "Shop",
            'inventory_btn': "Inventory",
            'daily_chest_btn': "Daily Chest",
            'login_logout': "Login/Logout",
            'promo_codes_btn': "Promo Codes",
            'settings_btn': "Settings",
            'skin_progression_btn': "Skin Progression",
            'switch_menu': "Switch to Old Menu",
            'exit': "Exit",
            'back': "Back",

            # Game messages
            'game_over': "GAME OVER",
            'level_complete': "LEVEL COMPLETE!",
            'paused': "PAUSED",
            'login_success': "Login successful!",
            'logout_success': "Logout successful!",
            'purchase_success': "Purchase successful!",
            'purchase_failed': "Purchase failed!",
            'chest_opened': "Chest opened!",
            'chest_already_opened': "You already opened chest today!",
            'promo_success': "Promo code activated!",
            'promo_invalid': "Invalid promo code",
            'promo_used': "Promo code already used",

            # Shop items
            'shield': "Shield",
            'shield_desc': "Protection from one obstacle",
            'speed_boost': "Speed Boost",
            'speed_boost_desc': "Temporary speed increase",
            'extra_life': "Extra Life",
            'extra_life_desc': "One extra life per game",
            'double_jump': "Double Jump",
            'double_jump_desc': "Jump twice in the air",
            'exp_booster': "EXP Booster",
            'exp_booster_desc': "+20% EXP for 3 levels",

            # Skins
            'basic_cube': "Basic Cube",
            'gold_cube': "Gold Cube",
            'diamond_cube': "Diamond Cube",
            'fire_cube': "Fire Cube",
            'ice_cube': "Ice Cube",
            'rainbow_cube': "Rainbow Cube",
            'owned': "OWNED",
            'locked': "LOCKED",

            # Progression system
            'level': "Level",
            'exp': "EXP",
            'total_exp': "Total EXP",
            'progress': "Progress",
            'level_up': "LEVEL UP!",
            'completed_levels': "Completed Levels",
            'skin_progress': "Skin Progress",

            # Game stats
            'score': "Score",
            'speed': "Speed",
            'amethysts': "Amethysts",
            'distance': "Distance",
            'percentage': "Percentage",

            # Controls
            'controls_jump': "SPACE: Jump",
            'controls_shield': "H: Shield",
            'controls_boost': "B: Boost",
            'controls_pause': "P: Pause",
            'controls_editor': "1-3: Type | LMB: Place | RMB: Delete",
            'resume': "Resume",
            'return_to_menu': "Main Menu",

            # Promo codes
            'enter_promo': "Enter promo code:",
            'available_codes': "Available codes: WELCOME10, JUMP25, GAMER50, ULTIMATE100",

            # Level editor
            'editor_title': "LEVEL EDITOR PRO",
            'objects_count': "Objects",
            'amethysts_count': "Amethysts",
            'object_type': "Type",
            'grid': "Grid",
            'show_grid': "Show grid",

            # Settings
            'resolution': "Resolution",
            'fullscreen': "Fullscreen",
            'music_volume': "Music Volume",
            'sfx_volume': "SFX Volume",
            'language': "Language",
            'particle_cap': "Particle cap",

            # States
            'on': "ON",
            'off': "OFF",
            'yes': "Yes",
            'no': "No",
            'confirm_exit_title': "Exit",
            'confirm_exit_text': "Are you sure you want to quit?",
            
            # Achievements and descriptions in English
            'achievement_first_jump': "First Jump",
            'achievement_first_jump_desc': "Make your first jump",
            'achievement_first_level': "First Level",
            'achievement_first_level_desc': "Complete your first level",
            'achievement_combo_master': "Combo Master",
            'achievement_combo_master_desc': "Reach combo x50",
            'achievement_speed_demon': "Speed Demon",
            'achievement_speed_demon_desc': "Complete a level with speed 10+",
            'achievement_collector': "Collector",
            'achievement_collector_desc': "Collect all amethysts on one level",
            'achievement_perfectionist': "Perfectionist",
            'achievement_perfectionist_desc': "Complete a level at 100%",
            'achievement_veteran': "Veteran",
            'achievement_veteran_desc': "Complete 10 levels",
            'achievement_level_master': "Level Master",
            'achievement_level_master_desc': "Complete 50 levels",
            'achievement_amethyst_collector': "Treasure Hunter",
            'achievement_amethyst_collector_desc': "Collect 500 amethysts",
            'achievement_speed_racer': "Speed Racer",
            'achievement_speed_racer_desc': "Complete a level with speed 20+",
            'achievement_flawless': "Flawless",
            'achievement_flawless_desc': "Complete 5 levels in a row without mistakes",
            'achievement_legendary': "Legend",
            'achievement_legendary_desc': "Complete all main levels",
        }

    def get(self, key: str, default: str = None) -> str:
        """Получение текста по ключу"""
        return self.texts.get(key, default or key)

    def set_language(self, language: str) -> None:
        """Установка языка"""
        if language in ['ru', 'en']:
            self.language = language
            self.texts = self.load_texts()

    def get_language_name(self, code: str) -> str:
        """Получение названия языка по коду"""
        names = {
            'ru': 'Русский',
            'en': 'English'
        }
        return names.get(code, code)