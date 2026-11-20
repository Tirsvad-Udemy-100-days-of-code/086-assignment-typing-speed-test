"""@file test_result_window.py
@brief Graphical test: finishes a test, checks the result, restarts, two screenshots.

Runs only in the Docker harness:
`bash scripts/run-gui-tests.sh python -m pytest -m gui`.
The clock is a fake, so the test never waits for real time.
"""

import tkinter
from pathlib import Path

import pytest

from tests.fake_clock import FakeClock
from tests.gui.screenshot import take_screenshot
from typing_speed_test.constants import (
    STATUS_FINISHED_TEXT,
    TEST_DURATION_SECONDS,
    WIDGET_NAME_RESTART,
    WIDGET_NAME_RESULT,
)
from typing_speed_test.infrastructure.built_in_texts import BUILT_IN_TEXTS
from typing_speed_test.infrastructure.composition_root import CompositionRoot

pytestmark = pytest.mark.gui

## @brief Seconds that pass between the first key and the end of the test.
SECONDS_TO_FINISH = 40

## @brief Index of the one wrong character in the typed text.
MISTAKE_INDEX = 12


def typed_with_one_mistake(sample: str) -> str:
    wrong = "#" if sample[MISTAKE_INDEX] != "#" else "%"
    return sample[:MISTAKE_INDEX] + wrong + sample[MISTAKE_INDEX + 1 :]


def type_into(root: tkinter.Tk, entry: tkinter.Entry, text: str) -> None:
    root.setvar(str(entry.cget("textvariable")), text)
    root.update()


def shown_sample(root: tkinter.Tk) -> str:
    sample = next(c for c in root.winfo_children() if isinstance(c, tkinter.Text))
    return str(sample.get("1.0", "end-1c"))


def test_finishing_shows_the_result_and_restart_resets_the_window(
    tmp_path: Path,
) -> None:
    clock = FakeClock(now=1000.0)
    view = CompositionRoot().build(clock, tmp_path / "scores.json")
    root = view.open_window()
    try:
        entry = next(c for c in root.winfo_children() if isinstance(c, tkinter.Entry))
        result = root.nametowidget(f".{WIDGET_NAME_RESULT}")
        restart = root.nametowidget(f".{WIDGET_NAME_RESTART}")
        status = next(
            c
            for c in root.winfo_children()
            if isinstance(c, tkinter.Label) and c is not result
        )
        first_sample = shown_sample(root)
        text = typed_with_one_mistake(first_sample)
        assert result.cget("text") == ""
        type_into(root, entry, text[:1])
        clock.advance(SECONDS_TO_FINISH)
        type_into(root, entry, text)
        assert str(entry.cget("state")) == tkinter.DISABLED
        assert status.cget("text") == STATUS_FINISHED_TEXT
        wpm = (len(text) - 1) / 5 / (SECONDS_TO_FINISH / 60)
        assert str(result.cget("text")).startswith(f"{wpm:.1f} WPM")
        assert f"{len(text) - 1} correct, 1 wrong" in str(result.cget("text"))
        result_file = take_screenshot(root, "step-3-result.png")

        restart.invoke()
        root.update()
        assert entry.get() == ""
        assert str(entry.cget("state")) == tkinter.NORMAL
        assert result.cget("text") == ""
        assert str(status.cget("text")).startswith(f"{TEST_DURATION_SECONDS} s")
        assert shown_sample(root) in BUILT_IN_TEXTS
        view.focus_input()
        restart_file = take_screenshot(root, "step-3-restart.png")
        type_into(root, entry, shown_sample(root)[:1])
        assert str(status.cget("text")) == f"{TEST_DURATION_SECONDS} s left"
        restart.invoke()
        root.update()
        assert entry.get() == ""
    finally:
        root.destroy()
    assert result_file.is_file()
    assert restart_file.is_file()
