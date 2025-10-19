import pytest

from main import AverageRatingReport, ReportRegistry


class TestReportRegistry:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.registry = ReportRegistry()
        self.report1 = AverageRatingReport()
        self.report2 = AverageRatingReport()

    def test_register_report(self):
        self.registry.register(self.report1)
        assert self.registry.list_reports() == ['average-rating']
        self.registry.register(self.report2)
        assert self.registry.list_reports() == ['average-rating']

    def test_get_report(self):
        self.registry.register(self.report1)
        assert self.registry.list_reports() == ['average-rating']
        assert self.registry.get_report(self.report1.name) == self.report1