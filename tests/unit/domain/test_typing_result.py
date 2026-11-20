"""@file test_typing_result.py
@brief Tests of TypingResult.
"""

import dataclasses

import pytest

from typing_speed_test.domain.errors import InvalidScoreInputError
from typing_speed_test.domain.typing_result import TypingResult


def test_typed_characters_adds_correct_and_wrong() -> None:
    assert TypingResult(7, 3, 10.0).typed_characters() == 10


def test_words_per_minute_uses_the_elapsed_seconds() -> None:
    assert TypingResult(300, 0, 60.0).words_per_minute() == pytest.approx(60.0)


def test_words_per_minute_is_zero_for_zero_seconds() -> None:
    assert TypingResult(10, 0, 0.0).words_per_minute() == 0.0


def test_accuracy_is_the_share_of_correct_characters() -> None:
    assert TypingResult(9, 1, 10.0).accuracy_percent() == pytest.approx(90.0)


def test_accuracy_is_zero_when_nothing_was_typed() -> None:
    assert TypingResult(0, 0, 5.0).accuracy_percent() == 0.0


def test_negative_count_is_refused() -> None:
    with pytest.raises(InvalidScoreInputError):
        TypingResult(-1, 0, 5.0).words_per_minute()


def test_result_is_immutable() -> None:
    result = TypingResult(1, 1, 1.0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.correct_characters = 5  # type: ignore[misc]
