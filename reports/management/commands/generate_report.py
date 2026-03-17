import argparse
from django.core.management.base import BaseCommand
from reports import ReportFactory


class Command(BaseCommand):
    help = 'Генерация отчетов по данным CSV файлов'

    def add_arguments(self, parser):
        parser.add_argument(
            '--files',
            nargs='+',
            required=True,
            help='Список CSV файлов для обработки'
        )
        parser.add_argument(
            '--report',
            required=True,
            help='Тип отчета (например: median-coffee)'
        )

    def handle(self, *args, **options):
        file_paths = options['files']
        report_name = options['report']

        try:
            # Получаем отчет
            report = ReportFactory.get_report(report_name)

            # Валидация файлов
            report.validate_files(file_paths)

            # Чтение данных
            self.stdout.write(f"Чтение файлов: {', '.join(file_paths)}")
            data = report.read_csv_files(file_paths)
            self.stdout.write(f"Загружено записей: {len(data)}")

            # Расчет отчета
            result = report.calculate(data)

            # Вывод результата
            output = report.format_output(result)
            self.stdout.write(output)

        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Ошибка: {e}"))
            raise