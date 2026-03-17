import pytest
import csv
import tempfile
import os
from reports.median_coffee import MedianCoffeeReport
from reports.base import BaseReport
from reports import ReportFactory


@pytest.fixture
def sample_csv_files():
    """Создание тестовых CSV файлов"""
    files = []

    # Данные для тестов
    test_data = [
        # файл 1
        [
            ['student', 'coffee_spent', 'sleep_hours', 'study_hours', 'mood', 'exam'],
            ['Иван Иванов', '100', '8', '5', 'норм', 'Математика'],
            ['Петр Петров', '200', '6', '8', 'устал', 'Математика'],
            ['Иван Иванов', '150', '7', '6', 'отл', 'Программирование'],
        ],
        # файл 2
        [
            ['student', 'coffee_spent', 'sleep_hours', 'study_hours', 'mood', 'exam'],
            ['Иван Иванов', '120', '7.5', '5.5', 'норм', 'Физика'],
            ['Сидор Сидоров', '300', '5', '10', 'зомби', 'Физика'],
        ]
    ]

    for i, data in enumerate(test_data):
        fd, path = tempfile.mkstemp(suffix='.csv', prefix=f'test_{i}_')
        with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(data)
        files.append(path)

    yield files

    # Очистка
    for path in files:
        os.unlink(path)


def test_median_coffee_report_calculation(sample_csv_files):
    """Тест расчета медианных трат на кофе"""
    report = MedianCoffeeReport()
    data = report.read_csv_files(sample_csv_files)
    result = report.calculate(data)

    # Проверка результатов
    assert len(result) == 3  # три уникальных студента

    # Поиск студента по имени
    ivan = next(r for r in result if r['student'] == 'Иван Иванов')
    assert ivan['median_coffee'] == 120.0  # медиана из [100, 150, 120]

    petr = next(r for r in result if r['student'] == 'Петр Петров')
    assert petr['median_coffee'] == 200.0

    sidor = next(r for r in result if r['student'] == 'Сидор Сидоров')
    assert sidor['median_coffee'] == 300.0

    # Проверка сортировки
    assert result[0]['student'] == 'Сидор Сидоров'  # 300
    assert result[1]['student'] == 'Петр Петров'  # 200
    assert result[2]['student'] == 'Иван Иванов'  # 120


def test_empty_data_handling():
    """Тест обработки пустых данных"""
    report = MedianCoffeeReport()

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['student', 'coffee_spent', 'sleep_hours', 'study_hours', 'mood', 'exam'])
        # Только заголовок, без данных
        f.flush()

        with pytest.raises(ValueError) as excinfo:
            report.read_csv_files([f.name])
        assert "Нет данных для обработки" in str(excinfo.value)

        os.unlink(f.name)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])