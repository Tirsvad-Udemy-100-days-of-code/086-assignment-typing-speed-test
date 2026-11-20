"""@file list_high_scores.py
@brief Use case that lists the stored high scores.
"""

from typing_speed_test.application.ports.high_score_store import HighScoreStore
from typing_speed_test.domain.high_score_list import HighScoreList


class ListHighScores:
    """@brief Gives the stored high scores."""

    def __init__(self, store: HighScoreStore) -> None:
        """@brief Build the use case.

        @param store Where the high scores are kept.
        """
        self._store = store

    def list_high_scores(self) -> HighScoreList:
        """@brief List the stored high scores.

        @return The stored list, best first; empty when none is stored.
        """
        return self._store.load()
