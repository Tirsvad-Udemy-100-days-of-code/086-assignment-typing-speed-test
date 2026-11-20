"""@file test_json_high_score_store.py
@brief Tests of JsonHighScoreStore against real files in a temporary folder.
"""

import json
from datetime import date
from pathlib import Path

import pytest

from typing_speed_test.application.errors import HighScoreStoreError
from typing_speed_test.constants import MAX_HIGH_SCORES
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.typing_result import TypingResult
from typing_speed_test.infrastructure.json_high_score_store import JsonHighScoreStore

SCORES = HighScoreList(
    (
        HighScore(TypingResult(300, 3, 59.5), date(2026, 2, 3)),
        HighScore(TypingResult(200, 0, 60.0), date(2026, 1, 2)),
    )
)


def test_save_then_load_gives_the_same_list(tmp_path: Path) -> None:
    store = JsonHighScoreStore(tmp_path / "scores.json")
    store.save(SCORES)
    assert store.load() == SCORES


def test_save_creates_the_missing_folder_and_leaves_no_temporary_file(
    tmp_path: Path,
) -> None:
    path = tmp_path / "new" / "folder" / "scores.json"
    JsonHighScoreStore(path).save(SCORES)
    assert [p.name for p in path.parent.iterdir()] == ["scores.json"]


def test_save_replaces_the_earlier_file(tmp_path: Path) -> None:
    store = JsonHighScoreStore(tmp_path / "scores.json")
    store.save(SCORES)
    store.save(HighScoreList())
    assert store.load() == HighScoreList()


def test_load_gives_an_empty_list_for_a_missing_file(tmp_path: Path) -> None:
    assert JsonHighScoreStore(tmp_path / "none.json").load() == HighScoreList()


@pytest.mark.parametrize(
    "content",
    [
        "",
        "{not json",
        "[]",
        "null",
        '{"other": 1}',
        '{"scores": "text"}',
        '{"scores": [1]}',
        '{"scores": [{"correct_characters": 1}]}',
        '{"scores": [{"correct_characters": -1, "wrong_characters": 0,'
        ' "elapsed_seconds": 1, "achieved_on": "2026-01-01"}]}',
        '{"scores": [{"correct_characters": true, "wrong_characters": 0,'
        ' "elapsed_seconds": 1, "achieved_on": "2026-01-01"}]}',
        '{"scores": [{"correct_characters": 1, "wrong_characters": 0,'
        ' "elapsed_seconds": "1", "achieved_on": "2026-01-01"}]}',
        '{"scores": [{"correct_characters": 1, "wrong_characters": 0,'
        ' "elapsed_seconds": 1, "achieved_on": "not a date"}]}',
        '{"scores": [{"correct_characters": 1, "wrong_characters": 0,'
        ' "elapsed_seconds": 1, "achieved_on": 5}]}',
    ],
)
def test_load_gives_an_empty_list_for_a_corrupt_or_wrong_shape_file(
    tmp_path: Path, content: str
) -> None:
    path = tmp_path / "scores.json"
    path.write_text(content, encoding="utf-8")
    assert JsonHighScoreStore(path).load() == HighScoreList()


def test_load_gives_an_empty_list_for_bytes_that_are_not_utf8(
    tmp_path: Path,
) -> None:
    path = tmp_path / "scores.json"
    path.write_bytes(b"\xff\xfe\x00")
    assert JsonHighScoreStore(path).load() == HighScoreList()


def test_load_gives_an_empty_list_when_the_path_is_a_folder(tmp_path: Path) -> None:
    assert JsonHighScoreStore(tmp_path).load() == HighScoreList()


def test_load_keeps_only_the_best_ten_of_a_long_file(tmp_path: Path) -> None:
    entries = [
        {
            "correct_characters": number,
            "wrong_characters": 0,
            "elapsed_seconds": 60,
            "achieved_on": "2026-01-01",
        }
        for number in range(1, MAX_HIGH_SCORES + 6)
    ]
    path = tmp_path / "scores.json"
    path.write_text(json.dumps({"scores": entries}), encoding="utf-8")
    loaded = JsonHighScoreStore(path).load()
    assert len(loaded.scores) == MAX_HIGH_SCORES
    assert loaded.scores[0].result.correct_characters == MAX_HIGH_SCORES + 5


def test_save_raises_store_error_when_the_folder_cannot_be_made(
    tmp_path: Path,
) -> None:
    blocker = tmp_path / "blocker"
    blocker.write_text("a file, not a folder", encoding="utf-8")
    with pytest.raises(HighScoreStoreError):
        JsonHighScoreStore(blocker / "scores.json").save(SCORES)


def test_save_raises_store_error_when_the_target_is_a_folder(tmp_path: Path) -> None:
    target = tmp_path / "scores.json"
    target.mkdir()
    with pytest.raises(HighScoreStoreError):
        JsonHighScoreStore(target).save(SCORES)


def test_default_path_is_in_the_home_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    JsonHighScoreStore().save(SCORES)
    assert JsonHighScoreStore().load() == SCORES
    assert any(tmp_path.rglob("high_scores.json"))
