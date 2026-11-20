"""@file save_high_score.py
@brief Use case that remembers the result of a finished test.
"""

from typing_speed_test.application.ports.clock import Clock
from typing_speed_test.application.ports.high_score_store import HighScoreStore
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.typing_result import TypingResult


class SaveHighScore:
    """@brief Adds a result to the stored high scores."""

    def __init__(self, store: HighScoreStore, clock: Clock) -> None:
        """@brief Build the use case.

        @param store Where the high scores are kept.
        @param clock Tells today's date.
        """
        self._store = store
        self._clock = clock

    def save_high_score(self, result: TypingResult) -> HighScoreList:
        """@brief Remember a result when it is among the ten best.

        @param result The result of a finished test.
        @return The stored list after the result was added.
        @throws HighScoreStoreError When the list cannot be stored; the earlier
            list stays as it was.
        """
        score = HighScore(result=result, achieved_on=self._clock.today())
        scores = self._store.load().add(score)
        self._store.save(scores)
        return scores
