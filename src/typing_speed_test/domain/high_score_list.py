"""@file high_score_list.py
@brief The best results, best first.
"""

from dataclasses import dataclass

from typing_speed_test.constants import MAX_HIGH_SCORES
from typing_speed_test.domain.high_score import HighScore


def _rank_key(score: HighScore) -> tuple[float, float, int]:
    """@brief Order scores: more words per minute, more accuracy, earlier day."""
    return (
        -score.result.words_per_minute(),
        -score.result.accuracy_percent(),
        score.achieved_on.toordinal(),
    )


@dataclass(frozen=True, slots=True)
class HighScoreList:
    """@brief An immutable list of the best results; a change makes a new list."""

    scores: tuple[HighScore, ...] = ()

    def add(self, score: HighScore) -> "HighScoreList":
        """@brief Add a result and keep only the best ones.

        Best first by words per minute; a tie goes to the higher accuracy, then
        to the earlier day, then to the result that was already in the list.

        @param score The result to add.
        @return A new list with at most the ten best results.
        """
        ranked = sorted((*self.scores, score), key=_rank_key)
        return HighScoreList(tuple(ranked[:MAX_HIGH_SCORES]))
