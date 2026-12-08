from datetime import date

from pulse.survey import load_cafes, load_responses


def write(path, text):
    path.write_text(text, encoding="utf-8")
    return path


def test_load_reads_every_column(tmp_path):
    export = write(tmp_path / "week.csv", "day,cafe,score,comment\n2026-11-23,Mill Lane,9,Great flat white\n")
    [response] = load_responses(export)
    assert response.day == date(2026, 11, 23)
    assert response.cafe == "Mill Lane"
    assert response.score == 9
    assert response.comment == "Great flat white"


def test_load_keeps_responses_without_comments(tmp_path):
    export = write(
        tmp_path / "week.csv",
        "day,cafe,score,comment\n"
        "2026-11-23,Mill Lane,9,\n"
        "2026-11-23,Mill Lane,3,Cold toast\n"
        "2026-11-24,Riverside,8,\n"
        "2026-11-24,Riverside,10,Lovely staff\n",
    )
    responses = load_responses(export)
    assert len(responses) == 4
    assert [response.comment for response in responses] == ["", "Cold toast", "", "Lovely staff"]


def test_load_strips_stray_spaces(tmp_path):
    export = write(tmp_path / "week.csv", "day,cafe,score,comment\n2026-11-23, Mill Lane ,7, Fine \n")
    [response] = load_responses(export)
    assert response.cafe == "Mill Lane"
    assert response.comment == "Fine"


def test_load_cafes_keeps_the_file_order(tmp_path):
    cafes = write(tmp_path / "cafes.csv", "cafe,opened\nRiverside,2019-04-01\nMill Lane,2015-09-12\n")
    assert load_cafes(cafes) == ["Riverside", "Mill Lane"]
