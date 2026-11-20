"""@file fake_high_score_store.py
@brief A high score store kept in memory, which can be told to fail.
"""

from typing_speed_test.application.errors import HighScoreStoreError
from typing_speed_test.domain.high_score_list import HighScoreList


class FakeHighScoreStore:
    """@brief Implements the HighScoreStore port in memory."""

    def __init__(self, scores: HighScoreList | None = None, fail: bool = False) -> None:
        """@brief Build the store.

        @param scores The list it holds at the start.
        @param fail True to make every save fail.
        """
        self.scores = scores if scores is not None else HighScoreList()
        self.fail = fail
        self.save_calls = 0

    def load(self) -> HighScoreList:
        """@brief Give the held list.

        @return The list.
        """
        return self.scores

    def save(self, scores: HighScoreList) -> None:
        """@brief Hold the list, or fail when told to.

        @param scores The list to hold.
        @throws HighScoreStoreError When the store was told to fail.
        """
        self.save_calls += 1
        if self.fail:
            raise HighScoreStoreError("fake failure")
        self.scores = scores
