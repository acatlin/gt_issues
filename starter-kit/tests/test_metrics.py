from datetime import date

from pulse.metrics import is_detractor, is_promoter, nps, scores_by_cafe
from pulse.survey import Response


def test_ten_is_a_promoter():
    assert is_promoter(10)


def test_eight_is_not_a_promoter():
    assert not is_promoter(8)


def test_six_is_a_detractor():
    assert is_detractor(6)


def test_seven_is_not_a_detractor():
    assert not is_detractor(7)


def test_nps_when_everyone_is_a_promoter():
    assert nps([10, 10, 10]) == 100


def test_nps_when_everyone_is_a_detractor():
    assert nps([0, 3, 6]) == -100


def test_nps_counts_passives_in_the_total_only():
    # Two promoters and one detractor out of four: 50% - 25% = 25.
    assert nps([10, 10, 8, 2]) == 25


def test_scores_by_cafe_groups_scores_in_order():
    day = date(2026, 11, 23)
    responses = [
        Response(day, "Mill Lane", 10, ""),
        Response(day, "Harbour St", 4, "Long queue"),
        Response(day, "Mill Lane", 7, "Fine"),
    ]
    assert scores_by_cafe(responses) == {"Mill Lane": [10, 7], "Harbour St": [4]}
