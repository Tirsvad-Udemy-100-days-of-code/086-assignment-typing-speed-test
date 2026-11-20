"""@file high_score_store.py
@brief Port that keeps the high scores between runs.
"""

from typing import Protocol

from typing_speed_test.domain.high_score_list import HighScoreList


class HighScoreStore(Protocol):
    """@brief Where the high scores are kept."""

    def load(self) -> HighScoreList:
        """@brief Give the stored high scores.

        @return The stored list; empty when nothing usable is stored.
        """
        ...

    def save(self, scores: HighScoreList) -> None:
        """@brief Store the high scores, replacing the earlier list.

        @param scores The list to keep.
        @throws HighScoreStoreError When the list cannot be stored.
        """
        ...
