"""@file test_high_score_list.py
@brief Tests of HighScore and HighScoreList.
"""

import dataclasses
from datetime import date

import pytest

from typing_speed_test.constants import MAX_HIGH_SCORES
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.typing_result import TypingResult

DAY = date(2026, 1, 1)


def score(correct: int, wrong: int = 0, day: date = DAY) -> HighScore:
    return HighScore(TypingResult(correct, wrong, 60.0), day)


def test_add_to_empty_list_keeps_the_score() -> None:
    first = score(50)
    assert HighScoreList().add(first).scores == (first,)


def test_add_returns_a_new_list_and_leaves_the_old_one() -> None:
    empty = HighScoreList()
    empty.add(score(50))
    assert empty.scores == ()


def test_add_orders_best_words_per_minute_first() -> None:
    low, high, mid = score(100), score(300), score(200)
    scores = HighScoreList().add(low).add(high).add(mid)
    assert scores.scores == (high, mid, low)


def test_add_breaks_a_tie_by_higher_accuracy() -> None:
    sloppy = score(100, wrong=20)
    clean = score(100, wrong=0)
    assert HighScoreList().add(sloppy).add(clean).scores == (clean, sloppy)


def test_add_breaks_a_full_tie_by_earlier_day() -> None:
    late = score(100, day=date(2026, 3, 1))
    early = score(100, day=date(2026, 2, 1))
    assert HighScoreList().add(late).add(early).scores == (early, late)


def test_add_keeps_the_existing_score_first_on_a_complete_tie() -> None:
    first, second = score(100), score(100)
    scores = HighScoreList().add(first).add(second)
    assert scores.scores[0] is first


def test_add_keeps_only_the_best_ten() -> None:
    scores = HighScoreList()
    for correct in range(1, MAX_HIGH_SCORES + 3):
        scores = scores.add(score(correct * 10))
    assert len(scores.scores) == MAX_HIGH_SCORES
    assert scores.scores[0].result.correct_characters == (MAX_HIGH_SCORES + 2) * 10
    assert scores.scores[-1].result.correct_characters == 30


def test_add_drops_a_score_below_the_tenth() -> None:
    scores = HighScoreList()
    for correct in range(1, MAX_HIGH_SCORES + 1):
        scores = scores.add(score(correct * 10 + 100))
    assert scores.add(score(1)) == scores


def test_high_score_list_is_immutable() -> None:
    with pytest.raises(dataclasses.FrozenInstanceError):
        HighScoreList().scores = ()  # type: ignore[misc]
