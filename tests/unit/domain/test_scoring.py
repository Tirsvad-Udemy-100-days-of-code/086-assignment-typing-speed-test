"""@file test_scoring.py
@brief Tests of the two scoring functions.
"""

import pytest

from typing_speed_test.domain.errors import InvalidScoreInputError
from typing_speed_test.domain.scoring import calculate_accuracy, calculate_wpm


@pytest.mark.parametrize(
    ("correct", "seconds", "expected"),
    [
        (300, 60, 60.0),
        (0, 60, 0.0),
        (150, 30, 60.0),
        (5, 60, 1.0),
        (4, 60, 0.8),
        (100, 0, 0.0),
        (0, 0, 0.0),
        (50, 120, 5.0),
    ],
)
def test_calculate_wpm_gives_the_known_value(
    correct: int, seconds: float, expected: float
) -> None:
    assert calculate_wpm(correct, seconds) == pytest.approx(expected)


@pytest.mark.parametrize(("correct", "seconds"), [(-1, 60), (10, -0.1), (-1, -1)])
def test_calculate_wpm_refuses_a_negative_argument(
    correct: int, seconds: float
) -> None:
    with pytest.raises(InvalidScoreInputError):
        calculate_wpm(correct, seconds)


@pytest.mark.parametrize(
    ("correct", "typed", "expected"),
    [
        (10, 10, 100.0),
        (0, 10, 0.0),
        (5, 10, 50.0),
        (1, 3, 100 / 3),
        (0, 0, 0.0),
        (1, 1, 100.0),
    ],
)
def test_calculate_accuracy_gives_the_known_value(
    correct: int, typed: int, expected: float
) -> None:
    assert calculate_accuracy(correct, typed) == pytest.approx(expected)


@pytest.mark.parametrize(("correct", "typed"), [(-1, 5), (1, -1), (6, 5), (1, 0)])
def test_calculate_accuracy_refuses_impossible_counts(correct: int, typed: int) -> None:
    with pytest.raises(InvalidScoreInputError):
        calculate_accuracy(correct, typed)
