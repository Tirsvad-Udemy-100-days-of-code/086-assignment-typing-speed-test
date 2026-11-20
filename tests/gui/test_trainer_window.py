"""@file test_trainer_window.py
@brief Graphical test: chooses a text, finishes a test and shows the high scores.

Runs only in the Docker harness:
`bash scripts/run-gui-tests.sh python -m pytest -m gui`.
The clock is a fake and the high scores are in a temporary folder, so the test
never waits for real time and never touches the home folder.
"""

import tkinter
from datetime import date
from pathlib import Path

import pytest

from tests.fake_clock import FakeClock
from tests.gui.helpers import choose_text, find_chooser
from tests.gui.screenshot import take_screenshot
from typing_speed_test.constants import WIDGET_NAME_HIGH_SCORES
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.typing_result import TypingResult
from typing_speed_test.infrastructure.built_in_texts import BUILT_IN_TEXTS
from typing_speed_test.infrastructure.composition_root import CompositionRoot
from typing_speed_test.infrastructure.json_high_score_store import JsonHighScoreStore

pytestmark = pytest.mark.gui

## @brief Position of the text the test chooses.
CHOSEN_INDEX = 2

## @brief Position of the text the test tries to choose after typing has begun.
REFUSED_INDEX = 4

## @brief Seconds that pass between the first key and the end of the test.
SECONDS_TO_FINISH = 30

## @brief Today, as the fake clock tells it.
TODAY = date(2026, 11, 20)

## @brief Correct characters of the stored results, each over 60 seconds.
SEEDED_CORRECT_CHARACTERS = (400, 325, 290, 235, 200)


def seeded_scores() -> HighScoreList:
    scores = HighScoreList()
    for number, correct in enumerate(SEEDED_CORRECT_CHARACTERS, start=1):
        result = TypingResult(correct, number, 60.0)
        scores = scores.add(HighScore(result, date(2026, 10, number)))
    return scores


def test_choosing_a_text_finishing_and_the_high_scores(tmp_path: Path) -> None:
    path = tmp_path / "scores.json"
    JsonHighScoreStore(path).save(seeded_scores())
    clock = FakeClock(now=1000.0, today=TODAY)
    view = CompositionRoot().build(clock, path)
    root = view.open_window()
    try:
        entry = next(c for c in root.winfo_children() if isinstance(c, tkinter.Entry))
        sample = next(c for c in root.winfo_children() if isinstance(c, tkinter.Text))
        box = root.nametowidget(f".{WIDGET_NAME_HIGH_SCORES}")
        scores = box.winfo_children()[-1]
        chooser = find_chooser(root)
        assert len(str(scores.cget("text")).splitlines()) == len(
            SEEDED_CORRECT_CHARACTERS
        )

        choose_text(root, CHOSEN_INDEX)
        text = BUILT_IN_TEXTS[CHOSEN_INDEX]
        assert sample.get("1.0", "end-1c") == text
        assert str(chooser.cget("state")) == tkinter.NORMAL
        view.focus_input()
        chooser_file = take_screenshot(root, "step-4-chooser.png")

        root.setvar(str(entry.cget("textvariable")), text[:1])
        root.update()
        assert str(chooser.cget("state")) == tkinter.DISABLED
        choose_text(root, REFUSED_INDEX)
        assert sample.get("1.0", "end-1c") == text

        clock.advance(SECONDS_TO_FINISH)
        root.setvar(str(entry.cget("textvariable")), text)
        root.update()
        lines = str(scores.cget("text")).splitlines()
        assert len(lines) == len(SEEDED_CORRECT_CHARACTERS) + 1
        assert sum("2026-11-20" in line for line in lines) == 1
        wpm = len(text) / 5 / (SECONDS_TO_FINISH / 60)
        assert any(f"{wpm:.1f} WPM" in line for line in lines)
        scores_file = take_screenshot(root, "step-4-scores.png")
        assert len(JsonHighScoreStore(path).load().scores) == len(lines)
    finally:
        root.destroy()
    assert chooser_file.is_file()
    assert scores_file.is_file()
