from abc import ABC, abstractmethod
import csv
from typing import List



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
            with open(file_path, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    brand = row['brand']
                    rating = float(row['rating'])
                    brands_ratings.setdefault(brand, []).append(rating)
        return brands_ratings
    
    def calculate_avg_rating(self, brands_ratings: dict[str, list[float]]) -> dict[str, float]:
        avg_ratings = {}
        for brand, ratings in brands_ratings.items():
            avg = round(sum(ratings) / len(ratings), 2)
            avg_ratings[brand] = f"{avg:.2f}"

        return avg_ratings
    
    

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
