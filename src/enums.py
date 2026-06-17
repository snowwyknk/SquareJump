from enum import Enum

# ============================================================================
# ПЕРЕЧИСЛЕНИЯ (ENUMS)
# ============================================================================

class GameState(Enum):
    """Состояния игры"""
    INTRO = 0
    MENU = 1
    PLAYING = 2
    GAME_OVER = 3
    SHOP = 4
    LOGIN = 5
    PROMO = 6
    EDITOR = 7
    PAUSED = 8
    INVENTORY = 9
    CHEST = 10
    LEVEL_SELECT = 11
    LEVEL_COMPLETE = 12
    SKIN_PROGRESSION = 13
    OTHER = 14
    ACHIEVEMENTS = 15
    HERO_QUESTS = 16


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
    PORTAL = "portal"


class BonusType(Enum):
    """Типы бонусов"""
    MAGNET = "magnet"
    SLOW_TIME = "slow_time"
    SHIELD = "shield"
    SPEED_BOOST = "speed_boost"


class EffectType(Enum):
    """Типы эффектов в магазине"""
    SHIELD = "shield"
    SPEED_BOOST = "speed_boost"
    EXTRA_LIFE = "extra_life"
    DOUBLE_JUMP = "double_jump"
    EXP_BOOSTER = "exp_booster"


class QuestType(Enum):
    """Типы заданий"""
    COLLECT_AMETHYSTS = "collect_amethysts"
    COMPLETE_LEVEL = "complete_level"
    SCORE_POINTS = "score_points"
    JUMP_COUNT = "jump_count"
    AVOID_OBSTACLES = "avoid_obstacles"
    FAST_COMPLETE = "fast_complete"