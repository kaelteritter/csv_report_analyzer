from abc import ABC, abstractmethod
import argparse
import csv
import logging
from typing import List

from tabulate import tabulate



class BaseReport(ABC):
    @abstractmethod
    def generate(self, file_paths: List[str]) -> str:
        """Генерирует отчет и возвращает строку для вывода"""
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Уникальное имя отчета"""
        pass


class AverageRatingReport(BaseReport):
    @property
    def name(self):
        return 'average-rating'
    
    def generate(self, file_paths: list[str]) -> list[tuple[str, str]]:
        brands_ratings = self.collect_ratings(file_paths)
        brands_avg_rating = self.calculate_avg_rating(brands_ratings)
        sorted_brands_avg_rating = list(sorted(
            brands_avg_rating.items(),
            key=lambda x: float(x[1]),
            reverse=True
        ))
        return sorted_brands_avg_rating
    
    def collect_ratings(self, file_paths: list[str]) -> dict[str, list[float]]:
        brands_ratings = {}
        for file_path in file_paths:
            try:
                with open(file_path, 'r', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        brand = row['brand']
                        rating = float(row['rating'])
                        brands_ratings.setdefault(brand, []).append(rating)
            except FileNotFoundError:
                logging.warning(f"Файл не найден: {file_path}")
            except Exception as e:
                logging.error(f"Ошибка при чтении {file_path}: {e}")
        return brands_ratings
    
    def calculate_avg_rating(self, brands_ratings: dict[str, list[float]]) -> dict[str, float]:
        avg_ratings = {}
        for brand, ratings in brands_ratings.items():
            avg = round(sum(ratings) / len(ratings), 2)
            avg_ratings[brand] = f"{avg:.2f}"

        return avg_ratings
    
    def format_report(self, data: list[tuple[str, str]]) -> str:
        output = [(i, brand, rating) for i, (brand, rating) in enumerate(data, 1)]
        print(tabulate(output, headers=['', 'Brand', 'Rating'], tablefmt="psql"))
    

class ReportRegistry:
    def __init__(self):
        self._reports = {}
    
    def register(self, report: BaseReport):
        self._reports[report.name] = report
    
    def get_report(self, name: str) -> BaseReport:
        if name not in self._reports:
            raise ValueError(f"Unknown report: {name}")
        return self._reports[name]
    
    def list_reports(self) -> List[str]:
        return list(self._reports.keys())


def setup_reports():
    registry = ReportRegistry()
    registry.register(AverageRatingReport())
    return registry

def parse_arguments(registry):
    parser = argparse.ArgumentParser()
    parser.add_argument('--files', nargs='+', required=True, help='CSV файлы для обработки')
    parser.add_argument('--report', required=True, choices=registry.list_reports(), 
                       help='Вид отчета')
    parser.add_argument('--name', help='Название отчета')
    return parser.parse_args()

def main():
    registry = setup_reports()
    args = parse_arguments(registry)
    

    report_generator = registry.get_report(args.report)
    report = report_generator.generate(args.files)
    report_generator.format_report(report)




if __name__ == '__main__':
    main()