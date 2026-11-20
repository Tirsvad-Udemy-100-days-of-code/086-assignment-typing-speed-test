"""@file json_high_score_store.py
@brief Adapter that keeps the high scores in a JSON file.
"""

import json
import math
from datetime import date
from pathlib import Path
from typing import Any

from typing_speed_test.application.errors import HighScoreStoreError
from typing_speed_test.constants import (
    HIGH_SCORE_FILE_ENCODING,
    HIGH_SCORE_FILE_INDENT,
    HIGH_SCORE_FILE_NAME,
    HIGH_SCORE_FOLDER_NAME,
    HIGH_SCORE_KEY_CORRECT,
    HIGH_SCORE_KEY_DATE,
    HIGH_SCORE_KEY_ELAPSED,
    HIGH_SCORE_KEY_SCORES,
    HIGH_SCORE_KEY_WRONG,
    HIGH_SCORE_TEMP_SUFFIX,
)
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.typing_result import TypingResult


def _count(value: object) -> int:
    """@brief Accept a whole number of zero or more; refuse anything else."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("a count must be a whole number of zero or more")
    return value


def _seconds(value: object) -> float:
    """@brief Accept a finite number of seconds of zero or more."""
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ValueError("seconds must be a number")
    if not math.isfinite(value) or value < 0:
        raise ValueError("seconds must be finite and not negative")
    return float(value)


def _to_score(entry: Any) -> HighScore:  # noqa: ANN401 - untrusted JSON
    """@brief Turn one stored entry into a high score.

    @throws ValueError When the entry has the wrong shape.
    """
    if not isinstance(entry, dict):
        raise ValueError("an entry must be an object")
    achieved_on = entry[HIGH_SCORE_KEY_DATE]
    if not isinstance(achieved_on, str):
        raise ValueError("a date must be text")
    result = TypingResult(
        correct_characters=_count(entry[HIGH_SCORE_KEY_CORRECT]),
        wrong_characters=_count(entry[HIGH_SCORE_KEY_WRONG]),
        elapsed_seconds=_seconds(entry[HIGH_SCORE_KEY_ELAPSED]),
    )
    return HighScore(result=result, achieved_on=date.fromisoformat(achieved_on))


def _to_entry(score: HighScore) -> dict[str, object]:
    """@brief Turn a high score into its stored form."""
    return {
        HIGH_SCORE_KEY_CORRECT: score.result.correct_characters,
        HIGH_SCORE_KEY_WRONG: score.result.wrong_characters,
        HIGH_SCORE_KEY_ELAPSED: score.result.elapsed_seconds,
        HIGH_SCORE_KEY_DATE: score.achieved_on.isoformat(),
    }


class JsonHighScoreStore:
    """@brief Implements the HighScoreStore port with a JSON file."""

    def __init__(self, path: Path | None = None) -> None:
        """@brief Build the store.

        @param path The file to use; a test passes one in a temporary folder.
            When None the file is in the user's home folder.
        """
        self._path = (
            path
            if path is not None
            else Path.home() / HIGH_SCORE_FOLDER_NAME / HIGH_SCORE_FILE_NAME
        )

    def load(self) -> HighScoreList:
        """@brief Read the stored high scores.

        @return The stored list; empty when the file is missing, cannot be read
            or holds anything that is not a valid list. It never raises.
        """
        try:
            text = self._path.read_text(encoding=HIGH_SCORE_FILE_ENCODING)
            document = json.loads(text)
            entries = document[HIGH_SCORE_KEY_SCORES]
            if not isinstance(entries, list):
                raise ValueError("the scores must be a list")
            scores = HighScoreList()
            for entry in entries:
                scores = scores.add(_to_score(entry))
        except (OSError, ValueError, KeyError, TypeError, OverflowError):
            return HighScoreList()
        return scores

    def save(self, scores: HighScoreList) -> None:
        """@brief Write the high scores, replacing the file in one step.

        @param scores The list to keep.
        @throws HighScoreStoreError When the folder or file cannot be written.
        """
        document = {HIGH_SCORE_KEY_SCORES: [_to_entry(s) for s in scores.scores]}
        temporary = self._path.with_name(self._path.name + HIGH_SCORE_TEMP_SUFFIX)
        try:
            self._path.parent.mkdir(parents=True, exist_ok=True)
            temporary.write_text(
                json.dumps(document, indent=HIGH_SCORE_FILE_INDENT),
                encoding=HIGH_SCORE_FILE_ENCODING,
                newline="\n",
            )
            temporary.replace(self._path)
        except OSError as error:
            raise HighScoreStoreError("The high scores could not be stored.") from error
