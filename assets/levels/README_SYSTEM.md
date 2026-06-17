# Square Jump Level System - Документация

## Обзор

Система уровней Square Jump поддерживает несколько подходов к созданию и управлению уровнями:

1. **Статические уровни (JSON)** - Вручную созданные уровни с фиксированными препятствиями
2. **Процедурная генерация из архитектур** - Автоматически сгенерированные уровни на основе архитектур
3. **Волновая система** - Управление прогрессией сложности через волны препятствий
4. **Паттерны** - Переиспользуемые группы препятствий для масштабирования

---

## 📁 Структура файлов

```
assets/levels/
├── patterns.json              # Переиспользуемые паттерны препятствий
├── architectures.json         # Архитектуры уровней (секции + волны)
├── tutorial.json              # Статические уровни
├── easy.json
├── platforms.json
├── spikes.json
├── ...
├── generated_beginner.json    # Пример уровня из архитектуры beginner_level
├── generated_intermediate.json # Пример уровня из архитектуры intermediate_level
└── generated_advanced.json    # Пример уровня из архитектуры advanced_level
```

---

## 🎯 Паттерны (patterns.json)

Паттерн - это переиспользуемая группа препятствий на определённом расстоянии.

### Структура паттерна

```json
{
  "patterns": {
    "pattern_name": {
      "description": "Описание паттерна",
      "difficulty": 1,           // 1-5
      "length": 300,             // Горизонтальное расстояние
      "tags": ["spike", "basic"], // Теги для фильтрации
      "obstacles": [
        {
          "type": "spike",
          "offset": 0,             // Смещение от начала паттерна
          "y_offset": 0,           // Вертикальное смещение
          "width": 60,
          "height": 100,
          "color": [220, 20, 60]
        }
      ]
    }
  }
}
```

### Типы препятствий
- `spike` - Острый шип
- `platform` - Обычная платформа
- `moving_spike` - Движущийся шип
- `spike_cluster` - Кластер шипов
- `bouncing_platform` - Прыгающая платформа
- `disappearing_platform` - Исчезающая платформа
- `rotating_spike` - Вращающийся шип
- `ice_platform` - Ледяная платформа
- `lava` - Лава
- `fireball` - Огненный шар
- `portal` - Портал

### Встроенные паттерны

- `simple_spike` - Одиночный шип (сложность 1)
- `spike_corridor` - Коридор шипов (сложность 2)
- `platform_single` - Одиночная платформа (сложность 1)
- `platform_stairs` - Платформы как ступеньки (сложность 2)
- `platform_gap` - Платформы через разрыв (сложность 3)
- `bouncing_platform` - Прыгающая платформа (сложность 2)
- `ice_platform` - Ледяная платформа (сложность 2)
- `spike_cluster` - Кластер шипов (сложность 3)
- `moving_spike` - Движущийся шип (сложность 2)
- `rotating_spike` - Вращающийся шип (сложность 3)
- `disappearing_platform` - Исчезающая платформа (сложность 3)
- `mixed_easy` - Смесь платформ и шипов (сложность 2)
- `mixed_medium` - Смешанные препятствия (сложность 3)
- `challenge_gauntlet` - Проверка мастерства (сложность 4)

---

## 🏗️ Архитектуры (architectures.json)

Архитектура - это структурированный маршрут, разделённый на секции с волнами.

### Структура архитектуры

```json
{
  "architectures": {
    "architecture_name": {
      "description": "Описание архитектуры",
      "difficulty": 2,
      "sections": [
        {
          "name": "section_name",
          "description": "Описание секции",
          "start_x": 0,
          "end_x": 800,
          "difficulty": 1,
          "theme": "default",
          "allow_random": false,
          "pattern_tags": ["platform"],  // Какие паттерны использовать
          "waves": [
            {
              "level": 1,
              "description": "Волна простых платформ",
              "pattern_tags": ["platform"],
              "spawn_interval": 200,
              "difficulty_multiplier": 1.0,
              "color_variance": true,
              "size_variance": false
            }
          ]
        }
      ]
    }
  }
}
```

### Встроенные архитектуры

1. **beginner_level** - Для новичков (сложность 1)
   - Intro: Простые платформы
   - Easy: Простые шипы
   - Finish: Смешанные препятствия

2. **intermediate_level** - Для среднего игрока (сложность 2)
   - Warmup: Разминка
   - Spike Section: Шипы и движущиеся шипы
   - Mixed Section: Все типы препятствий

3. **advanced_level** - Для опытных игроков (сложность 4)
   - Spike Gauntlet: Коридоры и кластеры шипов
   - Moving Section: Движущиеся и вращающиеся шипы
   - Master Gauntlet: Всё вместе

4. **platform_master** - Для мастеров платформ (сложность 3)
   - Platform Basics: Основы
   - Platform Jumps: Прыжки
   - Special Platforms: Отскоки и лёд

5. **spike_master** - Для любителей острых ощущений (сложность 4)
   - Simple Spikes: Начало
   - Spike Corridors: Коридоры
   - Advanced Spikes: Движущиеся и вращающиеся

---

## 📝 Статические уровни (JSON)

### Структура статического уровня

```json
{
  "name": "Название уровня",
  "description": "Описание",
  "player_start_x": 150,
  "player_start_y": 400,
  "speed": 5,
  "level_end_x": 2000,
  "obstacles": [
    {
      "x": 500,
      "y": 450,
      "w": 60,
      "h": 100,
      "type": "spike",
      "color": [220, 20, 60]
    }
  ],
  "amethysts": [
    {
      "x": 600,
      "y": 300,
      "size": 30
    }
  ]
}
```

---

## 🚀 Использование в коде

### Генерация уровня из архитектуры

```python
# В Game.__init__:
self.level_manager = LevelManager(levels_dir="assets/levels")

# Генерировать уровень:
success = game.generate_level_from_architecture("beginner_level")

# Или напрямую:
level_data = game.level_manager.generate_level_from_architecture(
    "intermediate_level",
    player_start_x=150,
    player_start_y=400
)
game.start_game_with_level(level_data)
```

### Загрузка статического уровня

```python
game.load_custom_level("levels/tutorial.json")
```

### Получение информации

```python
# Список архитектур:
architectures = game.get_available_architectures()

# Список паттернов:
patterns = game.get_available_patterns()

# Информация о паттерне:
pattern_info = game.get_pattern_info("spike_corridor")

# Информация об архитектуре:
arch_info = game.get_architecture_info("beginner_level")
```

### Валидация и оптимизация

```python
# Проверить и оптимизировать уровень:
optimized_level = game.validate_and_optimize_level(level_data)
game.start_game_with_level(optimized_level)
```

---

## 🎓 Примеры

### Создание нового паттерна

Добавьте в `patterns.json`:

```json
{
  "my_pattern": {
    "description": "Мой пользовательский паттерн",
    "difficulty": 2,
    "length": 250,
    "tags": ["custom", "spike"],
    "obstacles": [
      {
        "type": "spike",
        "offset": 0,
        "y_offset": 0,
        "width": 60,
        "height": 100,
        "color": [220, 20, 60]
      },
      {
        "type": "platform",
        "offset": 120,
        "y_offset": -30,
        "width": 150,
        "height": 25,
        "color": [70, 130, 180]
      }
    ]
  }
}
```

### Создание новой архитектуры

Добавьте в `architectures.json`:

```json
{
  "my_level": {
    "description": "Мой уровень",
    "difficulty": 3,
    "sections": [
      {
        "name": "beginning",
        "description": "Начало",
        "start_x": 0,
        "end_x": 1000,
        "difficulty": 2,
        "theme": "default",
        "allow_random": false,
        "pattern_tags": ["custom", "spike"],
        "waves": [
          {
            "level": 2,
            "description": "Волна",
            "pattern_tags": ["custom"],
            "spawn_interval": 250,
            "difficulty_multiplier": 1.0,
            "color_variance": true,
            "size_variance": false
          }
        ]
      }
    ]
  }
}
```

---

## 💡 Советы по дизайну уровней

### Прогрессия сложности

Используйте волны внутри секций для постепенного повышения сложности:

```json
"waves": [
  {
    "level": 1,
    "pattern_tags": ["easy"],
    "difficulty_multiplier": 0.9
  },
  {
    "level": 2,
    "pattern_tags": ["medium"],
    "difficulty_multiplier": 1.2
  },
  {
    "level": 3,
    "pattern_tags": ["hard"],
    "difficulty_multiplier": 1.5
  }
]
```

### Разнообразие

Используйте разные теги для паттернов и ротируйте их в волнах.

### Баланс

Используйте `spawn_interval` для контроля расстояния между препятствиями:
- 150-180: Плотная (сложно)
- 200-250: Средне
- 300+: Свободная (легко)

### Тестирование

Используйте `validate_and_optimize_level()` перед запуском:

```python
optimized = game.validate_and_optimize_level(level_data)
is_valid, warnings = game.level_manager.validate_level(optimized)
if warnings:
    for warning in warnings:
        print(f"Warning: {warning}")
```

---

## 🔧 API LevelManager

### Основные методы

- `generate_level_from_architecture(architecture_name)` - Генерировать уровень
- `load_level_from_file(filename)` - Загрузить уровень из файла
- `save_level_to_file(level_data, filename)` - Сохранить уровень
- `validate_level(level_data)` - Проверить уровень
- `optimize_level(level_data)` - Оптимизировать уровень
- `get_level_difficulty(level_data)` - Оценить сложность
- `list_patterns()` - Получить список паттернов
- `list_architectures()` - Получить список архитектур
- `get_pattern_info(pattern_name)` - Информация о паттерне
- `get_architecture_info(architecture_name)` - Информация об архитектуре

---

## 📊 Метрики

- **Сложность**: 1-5 (1=легко, 5=очень сложно)
- **spawn_interval**: 150-300 (пиксели между препятствиями)
- **difficulty_multiplier**: 0.5-2.0 (множитель сложности волны)

---

## 🐛 Отладка

Включите логирование:

```python
import logging
logging.basicConfig(level=logging.INFO)
```

Это выведет информацию о загрузке паттернов, архитектур и генерации уровней.

---

**Версия: 1.0**  
**Последнее обновление: 2026-06-18**
