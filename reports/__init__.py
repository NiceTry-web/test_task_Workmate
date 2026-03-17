from .median_coffee import MedianCoffeeReport


class ReportFactory:
    """Фабрика для создания отчетов"""

    _reports = {
        'median-coffee': MedianCoffeeReport,
    }

    @classmethod
    def get_report(cls, report_name: str):
        """Получение экземпляра отчета по имени"""
        report_class = cls._reports.get(report_name)
        if not report_class:
            available = ', '.join(cls._reports.keys())
            raise ValueError(
                f"Неизвестный тип отчета: {report_name}. "
                f"Доступные отчеты: {available}"
            )
        return report_class()

    @classmethod
    def register_report(cls, name: str, report_class):
        """Регистрация нового отчета"""
        cls._reports[name] = report_class