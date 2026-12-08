from datetime import date

from pulse.report import weekly_report
from pulse.survey import Response

DAY = date(2026, 11, 23)
RESPONSES = [
    Response(DAY, "Mill Lane", 10, "Great flat white"),
    Response(DAY, "Mill Lane", 10, ""),
    Response(DAY, "Riverside", 8, ""),
    Response(DAY, "Riverside", 2, "Waited twenty minutes"),
]


def test_report_names_the_source_file():
    report = weekly_report(RESPONSES, ["Mill Lane", "Riverside"], source="2026-w48.csv")
    assert "Source: 2026-w48.csv" in report


def test_report_gives_the_overall_score_and_count():
    report = weekly_report(RESPONSES, ["Mill Lane", "Riverside"], source="2026-w48.csv")
    assert "All cafés     NPS +25   (4 responses)" in report


def test_report_has_one_line_per_cafe_in_the_given_order():
    report = weekly_report(RESPONSES, ["Riverside", "Mill Lane"], source="2026-w48.csv")
    cafe_lines = [line for line in report.splitlines() if line.startswith(("Riverside", "Mill Lane"))]
    assert cafe_lines == ["Riverside     NPS -50", "Mill Lane     NPS +100"]
