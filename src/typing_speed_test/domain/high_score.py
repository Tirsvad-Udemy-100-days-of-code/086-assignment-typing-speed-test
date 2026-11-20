"""@file high_score.py
@brief A result and the day it was reached.
"""

from dataclasses import dataclass
from datetime import date

from typing_speed_test.domain.typing_result import TypingResult


@dataclass(frozen=True, slots=True)
class HighScore:
    """@brief One remembered result."""

    result: TypingResult
    achieved_on: date
