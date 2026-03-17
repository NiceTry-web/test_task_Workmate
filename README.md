Django CSV Reports

	Описание
Проект реализует обработку CSV-файлов через Django management command
и формирование отчетов (например: median-coffee).

	Возможности
- Поддержка нескольких файлов
- Расширяемая архитектура отчетов (Strategy pattern)
- Тесты на pytest

	Запуск

python manage.py process_csv --files data1.csv data2.csv --report median-coffee


	Формат CSV

Обязательные колонки:
- student
- coffee spent

	Добавление нового отчета

1. Создайте класс в reports/new_report.py
class NewReport(BaseReport):
    def calculate(self, data):
        # Ваша логика расчета
        pass
    
    def format_output(self, result):
        # Ваше форматирование
        pass
2. Зарегистрируйте отчет в reports/__init__.py
class ReportFactory:
    _reports = {
        'median-coffee': MedianCoffeeReport,
        'new-report': NewReport,  # Добавьте новую регистрацию
    }
