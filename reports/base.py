from abc import ABC, abstractmethod
from typing import List, Dict, Any
import csv
from statistics import median


class BaseReport(ABC):
    """Базовый класс для всех отчетов"""

    @abstractmethod
    def calculate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Основной метод расчета отчета"""
        pass

    @abstractmethod
    def format_output(self, result: List[Dict[str, Any]]) -> str:
        """Форматирование вывода"""
        pass

    def read_csv_files(self, file_paths: List[str]) -> List[Dict[str, Any]]:
        """Чтение CSV файлов"""
        all_data = []
        for file_path in file_paths:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        # Конвертируем числовые значения
                        try:
                            row['coffee_spent'] = float(row['coffee_spent'])
                            row['sleep_hours'] = float(row['sleep_hours'])
                            row['study_hours'] = float(row['study_hours'])
                        except (ValueError, KeyError):
                            pass
                        all_data.append(row)
            except FileNotFoundError:
                print(f"Предупреждение: файл {file_path} не найден")
            except Exception as e:
                print(f"Ошибка при чтении {file_path}: {e}")

        if not all_data:
            raise ValueError("Нет данных для обработки")

        return all_data

    def validate_files(self, file_paths: List[str]) -> bool:
        """Валидация файлов"""
        if not file_paths:
            raise ValueError("Не указаны файлы для обработки")

        for file_path in file_paths:
            if not file_path.endswith('.csv'):
                raise ValueError(f"Файл {file_path} должен быть в формате CSV")

        return True