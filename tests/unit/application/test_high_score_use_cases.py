"""@file test_high_score_use_cases.py
@brief Tests of SaveHighScore, ListHighScores and ListSampleTexts with fakes.
"""

from datetime import date

import pytest

from tests.fake_clock import FakeClock
from tests.fake_high_score_store import FakeHighScoreStore
from typing_speed_test.application.errors import HighScoreStoreError
from typing_speed_test.application.use_cases.list_high_scores import ListHighScores
from typing_speed_test.application.use_cases.list_sample_texts import ListSampleTexts
from typing_speed_test.application.use_cases.save_high_score import SaveHighScore
from typing_speed_test.domain.high_score import HighScore
from typing_speed_test.domain.high_score_list import HighScoreList
from typing_speed_test.domain.sample_text import SampleText
from typing_speed_test.domain.typing_result import TypingResult

TODAY = date(2026, 5, 17)
RESULT = TypingResult(correct_characters=100, wrong_characters=2, elapsed_seconds=60)


def test_save_high_score_adds_a_score_dated_today_and_stores_it() -> None:
    store = FakeHighScoreStore()
    saved = SaveHighScore(store, FakeClock(today=TODAY)).save_high_score(RESULT)
    assert saved.scores == (HighScore(RESULT, TODAY),)
    assert store.scores == saved


def test_save_high_score_keeps_the_stored_scores() -> None:
    older = HighScore(TypingResult(500, 0, 60), date(2025, 1, 1))
    store = FakeHighScoreStore(HighScoreList((older,)))
    saved = SaveHighScore(store, FakeClock(today=TODAY)).save_high_score(RESULT)
    assert saved.scores[0] == older
    assert len(saved.scores) == 2


def test_save_high_score_raises_and_keeps_the_old_list_when_store_fails() -> None:
    older = HighScore(TypingResult(500, 0, 60), date(2025, 1, 1))
    store = FakeHighScoreStore(HighScoreList((older,)), fail=True)
    with pytest.raises(HighScoreStoreError):
        SaveHighScore(store, FakeClock(today=TODAY)).save_high_score(RESULT)
    assert store.scores.scores == (older,)


def test_list_high_scores_gives_the_stored_list() -> None:
    stored = HighScoreList((HighScore(RESULT, TODAY),))
    assert ListHighScores(FakeHighScoreStore(stored)).list_high_scores() == stored


def test_list_high_scores_gives_an_empty_list_when_nothing_is_stored() -> None:
    assert ListHighScores(FakeHighScoreStore()).list_high_scores().scores == ()


class FakeSource:
    def all_texts(self) -> tuple[SampleText, ...]:
        return (SampleText("a"), SampleText("b"))

    def random_text(self) -> SampleText:
        return SampleText("a")


def test_list_sample_texts_gives_every_text_of_the_source() -> None:
    texts = ListSampleTexts(FakeSource()).list_sample_texts()
    assert texts == (SampleText("a"), SampleText("b"))
