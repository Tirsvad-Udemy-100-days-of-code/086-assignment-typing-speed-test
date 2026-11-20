"""@file typing_result.py
@brief How well someone did in one typing test.
"""

from dataclasses import dataclass

from typing_speed_test.domain.scoring import calculate_accuracy, calculate_wpm


@dataclass(frozen=True, slots=True)
class TypingResult:
    """@brief The counts of a finished test and the seconds it used."""

    correct_characters: int
    wrong_characters: int
    elapsed_seconds: float

    def typed_characters(self) -> int:
        """@brief Count every typed character.

        @return The correct characters plus the wrong ones.
        """
        return self.correct_characters + self.wrong_characters

    def words_per_minute(self) -> float:
        """@brief Give the typing speed.

        @return The words per minute of the correct characters.
        @throws InvalidScoreInputError When a count or the time is negative.
        """
        return calculate_wpm(self.correct_characters, self.elapsed_seconds)

    def accuracy_percent(self) -> float:
        """@brief Give the share of typed characters that are correct.

        @return The accuracy in percent; 0 when nothing was typed.
        @throws InvalidScoreInputError When a count is negative.
        """
        return calculate_accuracy(self.correct_characters, self.typed_characters())
