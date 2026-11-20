"""@file scoring.py
@brief The two scoring formulas, as pure functions.
"""

from typing_speed_test.constants import (
    CHARACTERS_PER_WORD,
    PERCENT_FULL,
    SECONDS_PER_MINUTE,
)
from typing_speed_test.domain.errors import InvalidScoreInputError


def calculate_wpm(correct_characters: int, elapsed_seconds: float) -> float:
    """@brief Work out the words per minute.

    Every five correct characters count as one word.

    @param correct_characters The number of correctly typed characters.
    @param elapsed_seconds The seconds the test really lasted.
    @return The words per minute; 0 when no time has passed.
    @throws InvalidScoreInputError When an argument is negative.
    """
    if correct_characters < 0:
        raise InvalidScoreInputError("correct_characters must not be negative.")
    if elapsed_seconds < 0:
        raise InvalidScoreInputError("elapsed_seconds must not be negative.")
    if elapsed_seconds == 0:
        return 0.0
    words = correct_characters / CHARACTERS_PER_WORD
    return words / (elapsed_seconds / SECONDS_PER_MINUTE)


def calculate_accuracy(correct_characters: int, typed_characters: int) -> float:
    """@brief Work out the share of typed characters that are correct.

    @param correct_characters The number of correctly typed characters.
    @param typed_characters The number of characters typed.
    @return The accuracy in percent; 0 when nothing was typed.
    @throws InvalidScoreInputError When an argument is negative or there are
        more correct characters than typed characters.
    """
    if correct_characters < 0:
        raise InvalidScoreInputError("correct_characters must not be negative.")
    if typed_characters < 0:
        raise InvalidScoreInputError("typed_characters must not be negative.")
    if correct_characters > typed_characters:
        raise InvalidScoreInputError(
            "correct_characters must not be greater than typed_characters."
        )
    if typed_characters == 0:
        return 0.0
    return correct_characters / typed_characters * PERCENT_FULL
