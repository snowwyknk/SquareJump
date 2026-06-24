"""
LevelManager - система управления генерацией уровней, паттернами и волнами.
Поддерживает:
  - Переиспользуемые паттерны препятствий
  - Волновую систему для прогрессии сложности
  - Секции для структурирования больших уровней
  - Гибридный подход (статические JSON + процедурная генерация)
"""

import json
import random
import os
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, field, asdict
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class ObstacleType(Enum):
    """Типы препятствий"""
    SPIKE = "spike"
    PLATFORM = "platform"
    MOVING_SPIKE = "moving_spike"
    SPIKE_CLUSTER = "spike_cluster"
    BOUNCING_PLATFORM = "bouncing_platform"
    DISAPPEARING_PLATFORM = "disappearing_platform"
    ROTATING_SPIKE = "rotating_spike"
    ICE_PLATFORM = "ice_platform"
    LAVA = "lava"
    FIREBALL = "fireball"
    PORTAL = "portal"


@dataclass
class ObstacleData:
    """Данные одного препятствия"""
    x: int
    y: int
    w: int
    h: int
    type: str
    color: List[int] = field(default_factory=lambda: [220, 20, 60])
    metadata: Dict = field(default_factory=dict)  # Дополнительные данные (скорость и т.д.)


@dataclass
class Pattern:
    """
    Переиспользуемый паттерн - группа препятствий на определённом расстоянии.
    Используется для быстрого создания частей уровней.
    """
    name: str
    description: str
    obstacles: List[Dict]  # Объекты со смещениями относительно начала паттерна
    length: int  # Длина паттерна (горизонтальное расстояние)
    difficulty: int = 1  # Сложность: 1-5
    tags: List[str] = field(default_factory=list)  # теги для фильтрации

    def get_obstacles(self, start_x: int, start_y_base: int = 400) -> List[ObstacleData]:
        """Получить препятствия паттерна с учётом смещения"""
        result = []
        for obs in self.obstacles:
            obstacle = ObstacleData(
                x=start_x + obs.get("offset", 0),
                y=start_y_base + obs.get("y_offset", 0),
                w=obs.get("width", 60),
                h=obs.get("height", 100),
                type=obs.get("type", "spike"),
                color=obs.get("color", [220, 20, 60]),
                metadata=obs.get("metadata", {})
            )
            result.append(obstacle)
        return result

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Wave:
    """
    Волна - группа паттернов, повышающие сложность постепенно.
    Используется для управления прогрессией уровня.
    """
    level: int  # Уровень волны (1-5)
    description: str
    pattern_tags: List[str]  # Теги паттернов для использования
    spawn_interval: int = 150  # Интервал спавна препятствий (пиксели)
    difficulty_multiplier: float = 1.0  # Множитель сложности
    color_variance: bool = True  # Варьировать ли цвета
    size_variance: bool = False  # Варьировать ли размеры

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class Section:
    """
    Секция - часть уровня с определённой темой и сложностью.
    Большие уровни разбиваются на секции для структурирования.
    """
    name: str
    description: str
    start_x: int
    end_x: int
    difficulty: int  # 1-5
    waves: List[Wave]
    pattern_tags: List[str]  # Какие паттерны использовать
    allow_random: bool = False  # Разрешить ли случайный спавн
    theme: str = "default"  # Тема для стилизации

    def length(self) -> int:
        """Длина секции"""
        return self.end_x - self.start_x

    def to_dict(self) -> Dict:
        data = asdict(self)
        data['waves'] = [w.to_dict() for w in self.waves]
        return data


class LevelManager:
    """
    Главный менеджер уровней. Управляет:
    - Загрузкой паттернов и архитектур
    - Генерацией уровней из архитектур
    - Валидацией и оптимизацией уровней
    - Сохранением и загрузкой
    """

    def __init__(self, levels_dir: Optional[str] = None):
        if levels_dir is None:
            project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            levels_dir = os.path.join(project_root, "assets", "levels")
        self.levels_dir = levels_dir
        self.patterns: Dict[str, Pattern] = {}
        self.architectures: Dict[str, List[Section]] = {}
        self.loaded_levels: Dict[str, Dict] = {}

        self._load_patterns()
        self._load_architectures()

    def _load_patterns(self) -> None:
        """Загрузить паттерны из patterns.json"""
        patterns_file = os.path.join(self.levels_dir, "patterns.json")
        if not os.path.exists(patterns_file):
            logger.warning(f"Patterns file not found: {patterns_file}")
            return

        try:
            with open(patterns_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            for pattern_name, pattern_data in data.get("patterns", {}).items():
                self.patterns[pattern_name] = Pattern(
                    name=pattern_name,
                    description=pattern_data.get("description", ""),
                    obstacles=pattern_data.get("obstacles", []),
                    length=pattern_data.get("length", 300),
                    difficulty=pattern_data.get("difficulty", 1),
                    tags=pattern_data.get("tags", [])
                )

            logger.info(f"Loaded {len(self.patterns)} patterns")
        except Exception as e:
            logger.error(f"Error loading patterns: {e}")

    def _load_architectures(self) -> None:
        """Загрузить архитектуры из architectures.json"""
        arch_file = os.path.join(self.levels_dir, "architectures.json")
        if not os.path.exists(arch_file):
            logger.warning(f"Architectures file not found: {arch_file}")
            return

        try:
            with open(arch_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            for arch_name, arch_data in data.get("architectures", {}).items():
                sections = []
                for section_data in arch_data.get("sections", []):
                    waves = [
                        Wave(
                            level=w.get("level", 1),
                            description=w.get("description", ""),
                            pattern_tags=w.get("pattern_tags", []),
                            spawn_interval=w.get("spawn_interval", 150),
                            difficulty_multiplier=w.get("difficulty_multiplier", 1.0),
                            color_variance=w.get("color_variance", True),
                            size_variance=w.get("size_variance", False)
                        )
                        for w in section_data.get("waves", [])
                    ]

                    section = Section(
                        name=section_data.get("name", ""),
                        description=section_data.get("description", ""),
                        start_x=section_data.get("start_x", 0),
                        end_x=section_data.get("end_x", 1000),
                        difficulty=section_data.get("difficulty", 1),
                        waves=waves,
                        pattern_tags=section_data.get("pattern_tags", []),
                        allow_random=section_data.get("allow_random", False),
                        theme=section_data.get("theme", "default")
                    )
                    sections.append(section)

                self.architectures[arch_name] = sections

            logger.info(f"Loaded {len(self.architectures)} architectures")
        except Exception as e:
            logger.error(f"Error loading architectures: {e}")

    def generate_level_from_architecture(
        self,
        architecture_name: str,
        player_start_x: int = 150,
        player_start_y: int = 400,
        custom_name: str = None
    ) -> Dict:
        """
        Сгенерировать уровень на основе архитектуры.
        """
        if architecture_name not in self.architectures:
            logger.error(f"Architecture not found: {architecture_name}")
            return None

        sections = self.architectures[architecture_name]
        obstacles = []
        amethysts = []
        level_end_x = 500  # Минимум

        # Для каждой секции генерируем препятствия
        for section in sections:
            obstacles.extend(
                self._generate_section_obstacles(section)
            )
            level_end_x = max(level_end_x, section.end_x)

        level_data = {
            "name": custom_name or architecture_name,
            "description": f"Generated from {architecture_name}",
            "player_start_x": player_start_x,
            "player_start_y": player_start_y,
            "speed": 5,
            "level_end_x": level_end_x,
            "obstacles": [asdict(obs) for obs in obstacles],
            "amethysts": amethysts,
            "architecture": architecture_name,
            "sections": [s.to_dict() for s in sections]
        }

        return level_data

    def _generate_section_obstacles(self, section: Section) -> List[ObstacleData]:
        """Генерировать препятствия для секции"""
        obstacles = []
        current_x = section.start_x

        # Для каждой волны в секции
        for wave in section.waves:
            wave_obstacles = self._generate_wave_obstacles(
                wave, section, current_x
            )
            obstacles.extend(wave_obstacles)

        return obstacles

    def _generate_wave_obstacles(
        self,
        wave: Wave,
        section: Section,
        start_x: int
    ) -> List[ObstacleData]:
        """Генерировать препятствия для волны"""
        obstacles = []
        current_x = start_x

        # Выбрать подходящие паттерны
        available_patterns = [
            p for name, p in self.patterns.items()
            if any(tag in p.tags for tag in wave.pattern_tags)
        ]

        if not available_patterns:
            logger.warning(f"No patterns found for tags: {wave.pattern_tags}")
            return obstacles

        # Генерировать препятствия вдоль волны
        section_end = section.end_x
        while current_x < section_end:
            # Выбрать случайный паттерн
            pattern = random.choice(available_patterns)

            # Получить препятствия от паттерна
            pattern_obstacles = pattern.get_obstacles(current_x, section.start_x)

            for obs in pattern_obstacles:
                if obs.x < section_end:  # Не выходить за границы секции
                    obstacles.append(obs)

            current_x += wave.spawn_interval

        return obstacles

    def load_level_from_file(self, filename: str) -> Optional[Dict]:
        """Загрузить уровень из JSON файла"""
        filepath = os.path.join(self.levels_dir, filename)

        if not os.path.exists(filepath):
            logger.error(f"Level file not found: {filepath}")
            return None

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                level_data = json.load(f)

            self.loaded_levels[filename] = level_data
            return level_data
        except Exception as e:
            logger.error(f"Error loading level file {filename}: {e}")
            return None

    def save_level_to_file(self, level_data: Dict, filename: str) -> bool:
        """Сохранить уровень в JSON файл"""
        filepath = os.path.join(self.levels_dir, filename)

        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(level_data, f, indent=2, ensure_ascii=False)

            logger.info(f"Level saved: {filepath}")
            return True
        except Exception as e:
            logger.error(f"Error saving level {filename}: {e}")
            return False

    def validate_level(self, level_data: Dict) -> Tuple[bool, List[str]]:
        """
        Валидировать уровень на плейабельность.
        Возвращает (is_valid, list_of_warnings)
        """
        warnings = []

        # Проверить обязательные поля
        required_fields = ["name", "player_start_x", "player_start_y", "speed", "level_end_x"]
        for required_field in required_fields:
            if required_field not in level_data:
                warnings.append(f"Missing required field: {required_field}")

        # Проверить препятствия
        obstacles = level_data.get("obstacles", [])
        if not obstacles:
            warnings.append("Level has no obstacles")

        # Проверить расстояние препятствий
        if obstacles:
            max_x = max(obs.get("x", 0) for obs in obstacles)
            level_end = level_data.get("level_end_x", 1000)
            if max_x > level_end + 500:
                warnings.append("Obstacles extend beyond level_end_x")

        # Проверить перекрытия
        for i, obs1 in enumerate(obstacles):
            for obs2 in obstacles[i+1:]:
                if self._rectangles_overlap(obs1, obs2):
                    warnings.append(f"Obstacles overlap at x={obs1.get('x')}")
                    break

        return len(warnings) == 0, warnings

    def _rectangles_overlap(self, rect1: Dict, rect2: Dict) -> bool:
        """Проверить, перекрываются ли два прямоугольника"""
        r1_right = rect1.get("x", 0) + rect1.get("w", 60)
        r2_right = rect2.get("x", 0) + rect2.get("w", 60)

        r1_bottom = rect1.get("y", 0) + rect1.get("h", 100)
        r2_bottom = rect2.get("y", 0) + rect2.get("h", 100)

        return (rect1.get("x", 0) < r2_right and r1_right > rect2.get("x", 0) and
                rect1.get("y", 0) < r2_bottom and r1_bottom > rect2.get("y", 0))

    def optimize_level(self, level_data: Dict) -> Dict:
        """
        Оптимизировать уровень:
        - Удалить дубликаты препятствий
        - Убедиться, что есть пространство между препятствиями
        - Балансировать сложность
        """
        optimized = level_data.copy()
        obstacles = optimized.get("obstacles", [])

        if not obstacles:
            return optimized

        # Сортировать по X
        sorted_obstacles = sorted(obstacles, key=lambda o: o.get("x", 0))

        # Проверить минимальное расстояние между препятствиями
        MIN_DISTANCE = 100
        filtered = []
        last_x = -MIN_DISTANCE

        for obs in sorted_obstacles:
            obs_x = obs.get("x", 0)
            if obs_x - last_x >= MIN_DISTANCE:
                filtered.append(obs)
                last_x = obs_x

        optimized["obstacles"] = filtered
        logger.info(f"Optimized: removed {len(obstacles) - len(filtered)} obstacles")

        return optimized

    def get_level_difficulty(self, level_data: Dict) -> float:
        """
        Оценить сложность уровня (0.0 - 5.0)
        На основе количества и типов препятствий
        """
        obstacles = level_data.get("obstacles", [])
        if not obstacles:
            return 0.0

        difficulty_weights = {
            "spike": 1.0,
            "platform": 0.5,
            "spike_cluster": 1.5,
            "moving_spike": 1.2,
            "ice_platform": 0.8,
            "bouncing_platform": 1.1,
            "disappearing_platform": 1.3,
            "rotating_spike": 1.4,
        }

        total_difficulty = 0.0
        for obs in obstacles:
            obs_type = obs.get("type", "spike")
            total_difficulty += difficulty_weights.get(obs_type, 1.0)

        # Нормализовать к 0-5
        difficulty = min(5.0, (total_difficulty / len(obstacles)))
        return difficulty

    def list_patterns(self) -> List[str]:
        """Получить список всех паттернов"""
        return list(self.patterns.keys())

    def list_architectures(self) -> List[str]:
        """Получить список всех архитектур"""
        return list(self.architectures.keys())

    def get_pattern_info(self, pattern_name: str) -> Optional[Dict]:
        """Получить информацию о паттерне"""
        if pattern_name in self.patterns:
            return self.patterns[pattern_name].to_dict()
        return None

    def get_architecture_info(self, arch_name: str) -> Optional[List[Dict]]:
        """Получить информацию об архитектуре"""
        if arch_name in self.architectures:
            return [s.to_dict() for s in self.architectures[arch_name]]
        return None
