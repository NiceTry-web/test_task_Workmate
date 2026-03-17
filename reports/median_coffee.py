from typing import List, Dict, Any
from collections import defaultdict
from statistics import median
from .base import BaseReport


class MedianCoffeeReport(BaseReport):
    """Отчет по медианным тратам на кофе каждого студента"""

    def calculate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Расчет медианных трат на кофе по каждому студенту
        """
        student_spent = defaultdict(list)

        for row in data:
            student = row.get('student')
            coffee = row.get('coffee_spent')

            if student and coffee is not None:
                try:
                    student_spent[student].append(float(coffee))
                except (ValueError, TypeError):
                    continue

        # Расчет медианы для каждого студента
        result = []
        for student, spends in student_spent.items():
            if spends:
                median_spent = median(spends)
                result.append({
                    'student': student,
                    'median_coffee': round(median_spent, 2)
                })

        # Сортировка по убыванию трат
        result.sort(key=lambda x: x['median_coffee'], reverse=True)

        return result

    def format_output(self, result: List[Dict[str, Any]]) -> str:
        """Форматирование вывода в виде таблицы"""
        if not result:
            return "Нет данных для отображения"

        # Заголовки
        output = []
        output.append("Отчет: Медианные траты на кофе по студентам")
        output.append("=" * 50)
        output.append(f"{'Студент':<30} {'Медианные траты':>15}")
        output.append("-" * 50)

        # Данные
        for item in result:
            output.append(f"{item['student']:<30} {item['median_coffee']:>15.2f}")

        output.append("=" * 50)
        output.append(f"Всего студентов: {len(result)}")

        return "\n".join(output)