from pathlib import Path
import pytest

from main import AverageRatingReport


class TestAverageRatingReport:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.report = AverageRatingReport()

    @pytest.fixture
    def get_reports(self, tmp_path):
        reports = []
        path1: Path = tmp_path / "report1.csv"
        path1.write_text(
            "name,brand,price,rating\n"
            "iphone 15 pro,apple,999,4.9\n"
            "galaxy s23 ultra,samsung,1199,4.8\n"
            "redmi note 12,xiaomi,199,4.6\n"
            "iphone 14,apple,799,4.7\n"
            "galaxy a54,samsung,349,4.2\n"
        )
        path2: Path = tmp_path / "report2.csv"
        path2.write_text(
            "name,brand,price,rating\n"
            "poco x5 pro,xiaomi,299,4.4\n"
            "iphone se,apple,429,4.1\n"
            "galaxy z flip 5,samsung,999,4.6\n"
            "redmi 10c,xiaomi,149,4.1\n"
            "iphone 13 mini,apple,599,4.5\n"
        )
        reports.append(path1)
        reports.append(path2)
        return reports
    
    def test_name(self):
        assert self.report.name == 'average-rating'

    def test_collect_ratings(self, get_reports):
        expected = {
            "apple": [4.9, 4.7, 4.1, 4.5],
            "samsung": [4.8, 4.2, 4.6],
            "xiaomi": [4.6, 4.4, 4.1],
        }
        assert self.report.collect_ratings([str(report) for report in get_reports]) == expected

    def test_calculate_avg_rating(self):
        brands_ratings = {
            "BMW": [4.3, 4.8, 4.2],
            "Mercedes": [4.5, 4.5],
            "Audi": [5.0, 4.9, 4.8],
        }
        expected = {
            "BMW": '4.43',
            "Mercedes": '4.50',
            "Audi": '4.90',
        }
        assert self.report.calculate_avg_rating(brands_ratings) == expected

    def test_generate_report(self, get_reports):
        expected = [
            ("apple", '4.55'),
            ("samsung", '4.53'),
            ("xiaomi", '4.37'),
        ]
        assert self.report.generate([str(report) for report in get_reports]) == expected

    def test_generate_report_sorted(self, get_reports):
        _, report2 = get_reports
        with open(str(report2), 'a') as f:
            f.write(
                "poco x4,xiaomi,499,5.0\n"
                "poco x3,xiaomi,399,5.0\n"
                )
        expected = [
            ("xiaomi", '4.62'),
            ("apple", '4.55'),
            ("samsung", '4.53'),
        ]
        assert self.report.generate([str(report) for report in get_reports]) == expected
