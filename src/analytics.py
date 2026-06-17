"""
Система аналитики и метрик для игры
Отслеживает различные статистики игрока и сеансов
"""

import json
import os
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import statistics


class Analytics:
    """Система аналитики для отслеживания метрик игры"""
    
    def __init__(self, data_dir: str = "data") -> None:
        self.data_dir = data_dir
        self.analytics_file = os.path.join(data_dir, "analytics.json")
        self.session_data = {
            "session_id": self._generate_session_id(),
            "start_time": datetime.now().isoformat(),
            "level_attempts": {},
            "jump_data": [],
            "combo_data": [],
            "death_data": [],
            "item_collected": {},
            "playtime_seconds": 0,
            "pauses_count": 0
        }
        self.current_session_jumps = 0
        self.current_combo = 0
        self.current_level = None
        self.level_start_time = None
        self.load_analytics()
    
    def _generate_session_id(self) -> str:
        """Генерирование уникального ID сеанса"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        import random
        random_id = random.randint(1000, 9999)
        return f"session_{timestamp}_{random_id}"
    
    def load_analytics(self) -> None:
        """Загрузка сохраненной аналитики"""
        try:
            if os.path.exists(self.analytics_file):
                with open(self.analytics_file, 'r', encoding='utf-8') as f:
                    self.all_analytics = json.load(f)
            else:
                self.all_analytics = {
                    "total_sessions": 0,
                    "sessions": [],
                    "player_stats": self._get_default_stats()
                }
        except Exception as e:
            logging.error(f"Error loading analytics: {e}")
            self.all_analytics = {
                "total_sessions": 0,
                "sessions": [],
                "player_stats": self._get_default_stats()
            }
    
    def _get_default_stats(self) -> Dict:
        """Получение стандартных статистик"""
        return {
            "total_sessions": 0,
            "total_playtime": 0,
            "total_jumps": 0,
            "total_deaths": 0,
            "total_items_collected": 0,
            "levels_completed": 0,
            "best_score": 0,
            "best_combo": 0,
            "average_session_length": 0,
            "completion_rate": 0.0,
            "favorite_level": None,
            "skill_progression": []
        }
    
    def record_jump(self, height: float, distance: float) -> None:
        """Запись данных о прыжке"""
        try:
            self.session_data["jump_data"].append({
                "timestamp": datetime.now().isoformat(),
                "height": height,
                "distance": distance
            })
            self.current_session_jumps += 1
            self.all_analytics["player_stats"]["total_jumps"] += 1
        except Exception as e:
            logging.error(f"Error recording jump: {e}")
    
    def record_combo(self, combo_count: int) -> None:
        """Запись данных о комбо"""
        try:
            self.session_data["combo_data"].append({
                "timestamp": datetime.now().isoformat(),
                "combo": combo_count
            })
            self.current_combo = combo_count
            if combo_count > self.all_analytics["player_stats"]["best_combo"]:
                self.all_analytics["player_stats"]["best_combo"] = combo_count
        except Exception as e:
            logging.error(f"Error recording combo: {e}")
    
    def record_death(self, reason: str, level: str, distance: float) -> None:
        """Запись смерти игрока"""
        try:
            self.session_data["death_data"].append({
                "timestamp": datetime.now().isoformat(),
                "reason": reason,
                "level": level,
                "distance": distance,
                "combo": self.current_combo
            })
            self.all_analytics["player_stats"]["total_deaths"] += 1
            
            # Обновление попыток уровня
            if level not in self.session_data["level_attempts"]:
                self.session_data["level_attempts"][level] = {"attempts": 0, "deaths": 0}
            self.session_data["level_attempts"][level]["deaths"] += 1
        except Exception as e:
            logging.error(f"Error recording death: {e}")
    
    def record_level_start(self, level_name: str) -> None:
        """Запись начала уровня"""
        try:
            self.current_level = level_name
            self.level_start_time = datetime.now()
            self.current_combo = 0
            self.current_session_jumps = 0
            
            if level_name not in self.session_data["level_attempts"]:
                self.session_data["level_attempts"][level_name] = {"attempts": 0, "deaths": 0}
            self.session_data["level_attempts"][level_name]["attempts"] += 1
        except Exception as e:
            logging.error(f"Error recording level start: {e}")
    
    def record_level_complete(self, level_name: str, time_taken: float, score: int) -> None:
        """Запись завершения уровня"""
        try:
            if level_name in self.session_data["level_attempts"]:
                self.session_data["level_attempts"][level_name]["completed"] = True
                self.session_data["level_attempts"][level_name]["time"] = time_taken
                self.session_data["level_attempts"][level_name]["score"] = score
            
            self.all_analytics["player_stats"]["levels_completed"] += 1
            if score > self.all_analytics["player_stats"]["best_score"]:
                self.all_analytics["player_stats"]["best_score"] = score
        except Exception as e:
            logging.error(f"Error recording level complete: {e}")
    
    def record_item_collected(self, item_type: str, quantity: int = 1) -> None:
        """Запись сбора предметов"""
        try:
            if item_type not in self.session_data["item_collected"]:
                self.session_data["item_collected"][item_type] = 0
            self.session_data["item_collected"][item_type] += quantity
            
            self.all_analytics["player_stats"]["total_items_collected"] += quantity
        except Exception as e:
            logging.error(f"Error recording item: {e}")
    
    def end_session(self, playtime_seconds: float) -> None:
        """Завершение сеанса и сохранение аналитики"""
        try:
            self.session_data["end_time"] = datetime.now().isoformat()
            self.session_data["playtime_seconds"] = playtime_seconds
            
            # Добавляем сеанс к истории
            self.all_analytics["sessions"].append(self.session_data)
            self.all_analytics["total_sessions"] += 1
            self.all_analytics["player_stats"]["total_playtime"] += playtime_seconds
            
            # Вычисляем среднюю длину сеанса
            if self.all_analytics["total_sessions"] > 0:
                self.all_analytics["player_stats"]["average_session_length"] = \
                    self.all_analytics["player_stats"]["total_playtime"] / self.all_analytics["total_sessions"]
            
            self.save_analytics()
        except Exception as e:
            logging.error(f"Error ending session: {e}")
    
    def save_analytics(self) -> None:
        """Сохранение аналитики в файл"""
        try:
            os.makedirs(self.data_dir, exist_ok=True)
            with open(self.analytics_file, 'w', encoding='utf-8') as f:
                json.dump(self.all_analytics, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logging.error(f"Error saving analytics: {e}")
    
    # ====== МЕТОДЫ ДЛЯ АНАЛИЗА И ПОЛУЧЕНИЯ ДАННЫХ ======
    
    def get_session_stats(self) -> Dict:
        """Получение статистики текущего сеанса"""
        return {
            "session_id": self.session_data["session_id"],
            "jumps": self.current_session_jumps,
            "combo": self.current_combo,
            "items_collected": self.session_data["item_collected"],
            "deaths": sum(d["deaths"] for d in self.session_data["level_attempts"].values()),
            "levels_attempted": len(self.session_data["level_attempts"])
        }
    
    def get_player_stats(self) -> Dict:
        """Получение общей статистики игрока"""
        return self.all_analytics["player_stats"]
    
    def get_level_stats(self, level_name: str) -> Dict:
        """Получение статистики по уровню"""
        stats = {
            "attempts": 0,
            "completions": 0,
            "best_time": float('inf'),
            "best_score": 0,
            "average_attempts": 0
        }
        
        for session in self.all_analytics["sessions"]:
            if level_name in session["level_attempts"]:
                level_data = session["level_attempts"][level_name]
                stats["attempts"] += level_data.get("attempts", 0)
                if level_data.get("completed", False):
                    stats["completions"] += 1
                    if "time" in level_data:
                        stats["best_time"] = min(stats["best_time"], level_data["time"])
                    if "score" in level_data:
                        stats["best_score"] = max(stats["best_score"], level_data["score"])
        
        if stats["attempts"] > 0:
            stats["average_attempts"] = stats["attempts"] / max(1, stats["completions"])
        
        return stats
    
    def get_skill_progression(self) -> List[Dict]:
        """Получение прогрессии умений игрока"""
        progression = []
        
        for session in self.all_analytics["sessions"][-10:]:  # Последние 10 сеансов
            session_score = sum(
                level.get("score", 0) for level in session["level_attempts"].values()
            )
            progression.append({
                "session_id": session["session_id"],
                "date": session["start_time"],
                "score": session_score,
                "jumps": len(session["jump_data"]),
                "levels_completed": sum(
                    1 for level in session["level_attempts"].values() 
                    if level.get("completed", False)
                )
            })
        
        return progression
    
    def get_performance_stats(self) -> Dict:
        """Получение статистики производительности"""
        if not self.all_analytics["sessions"]:
            return {}
        
        all_jumps = []
        all_combos = []
        
        for session in self.all_analytics["sessions"]:
            all_jumps.extend([j["height"] for j in session["jump_data"]])
            all_combos.extend([c["combo"] for c in session["combo_data"]])
        
        return {
            "average_jump_height": statistics.mean(all_jumps) if all_jumps else 0,
            "max_jump_height": max(all_jumps) if all_jumps else 0,
            "average_combo": statistics.mean(all_combos) if all_combos else 0,
            "consistency": statistics.stdev(all_jumps) if len(all_jumps) > 1 else 0
        }
    
    def get_death_analysis(self) -> Dict:
        """Анализ причин смертей"""
        death_causes = {}
        
        for session in self.all_analytics["sessions"]:
            for death in session["death_data"]:
                cause = death["reason"]
                death_causes[cause] = death_causes.get(cause, 0) + 1
        
        return death_causes
    
    def get_time_spent_per_level(self) -> Dict[str, float]:
        """Получение времени, потраченного на каждый уровень"""
        time_per_level = {}
        
        for session in self.all_analytics["sessions"]:
            for level_name, level_data in session["level_attempts"].items():
                if "time" in level_data:
                    if level_name not in time_per_level:
                        time_per_level[level_name] = []
                    time_per_level[level_name].append(level_data["time"])
        
        # Вычисляем среднее время
        return {
            level: statistics.mean(times) for level, times in time_per_level.items()
        }


class AnalyticsVisualizer:
    """Класс для визуализации аналитики в UI"""
    
    def __init__(self, analytics: Analytics) -> None:
        self.analytics = analytics
    
    def get_dashboard_data(self) -> Dict:
        """Получение данных для информационной панели"""
        player_stats = self.analytics.get_player_stats()
        performance = self.analytics.get_performance_stats()
        
        return {
            "total_playtime_hours": player_stats["total_playtime"] / 3600,
            "total_jumps": player_stats["total_jumps"],
            "total_deaths": player_stats["total_deaths"],
            "best_score": player_stats["best_score"],
            "best_combo": player_stats["best_combo"],
            "levels_completed": player_stats["levels_completed"],
            "average_jump_height": performance.get("average_jump_height", 0),
            "session_count": self.analytics.all_analytics["total_sessions"]
        }
