"""@file test_typing_view_model.py
@brief Tests of TypingViewModel, with no window and a fake clock.
"""

from datetime import date

import pytest

from tests.fake_clock import FakeClock
from tests.fake_high_score_store import FakeHighScoreStore
from typing_speed_test.application.errors import NoActiveTestError
from typing_speed_test.application.test_session import TestSession
from typing_speed_test.application.use_cases.list_high_scores import ListHighScores
from typing_speed_test.application.use_cases.list_sample_texts import ListSampleTexts
from typing_speed_test.application.use_cases.record_input import RecordInput
from typing_speed_test.application.use_cases.save_high_score import SaveHighScore
from typing_speed_test.application.use_cases.start_test import StartTest
from typing_speed_test.constants import (
    STATUS_FINISHED_TEXT,
    TEST_DURATION_SECONDS,
)
from typing_speed_test.domain.enums import CharacterMark
from typing_speed_test.domain.errors import TestNotFinishedError
from typing_speed_test.domain.sample_text import SampleText
from typing_speed_test.presentation.features.typing_test.typing_view_model import (
    TypingViewModel,
)

TEXT = SampleText("hello world")
OTHER_TEXT = SampleText("one two three four five six")


class FakeSampleTextSource:
    def all_texts(self) -> tuple[SampleText, ...]:
        return (OTHER_TEXT, TEXT)

    def random_text(self) -> SampleText:
        return TEXT


def make_view_model(
    clock: FakeClock | None = None, store: FakeHighScoreStore | None = None
) -> TypingViewModel:
    used_clock = clock if clock is not None else FakeClock()
    used_store = store if store is not None else FakeHighScoreStore()
    session = TestSession()
    source = FakeSampleTextSource()
    return TypingViewModel(
        start_test_use_case=StartTest(source, session),
        record_input_use_case=RecordInput(session, used_clock),
        list_sample_texts_use_case=ListSampleTexts(source),
        save_high_score_use_case=SaveHighScore(used_store, used_clock),
        list_high_scores_use_case=ListHighScores(used_store),
        clock=used_clock,
    )


def test_texts_are_empty_before_a_test_starts() -> None:
    view_model = make_view_model()
    assert view_model.sample_text() == ""
    assert view_model.typed_text() == ""
    assert view_model.status_text() == ""
    assert view_model.marks() == ()
    assert view_model.remaining_seconds() == 0
    assert not view_model.is_locked()


def test_start_test_exposes_the_sample_text() -> None:
    view_model = make_view_model()
    view_model.start_test()
    assert view_model.sample_text() == "hello world"


def test_start_test_leaves_the_input_empty() -> None:
    view_model = make_view_model()
    view_model.start_test()
    assert view_model.typed_text() == ""


def test_status_text_names_the_length_and_the_hint() -> None:
    view_model = make_view_model()
    view_model.start_test()
    assert view_model.status_text() == (
        f"{TEST_DURATION_SECONDS} s - the time starts when you type"
    )


def test_type_text_exposes_the_marks() -> None:
    view_model = make_view_model()
    view_model.start_test()
    view_model.type_text("hx")
    assert view_model.typed_text() == "hx"
    assert view_model.marks()[:3] == (
        CharacterMark.CORRECT,
        CharacterMark.WRONG,
        CharacterMark.PENDING,
    )


def test_status_text_counts_down_while_running() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text("h")
    clock.advance(20)
    view_model.check_time()
    assert view_model.status_text() == "40 s left"
    assert view_model.remaining_seconds() == 40


def test_status_text_rounds_the_countdown_up() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text("h")
    clock.advance(20.5)
    assert view_model.status_text() == "40 s left"


def test_input_is_not_locked_while_running() -> None:
    view_model = make_view_model()
    view_model.start_test()
    view_model.type_text("h")
    assert not view_model.is_locked()


def test_input_is_locked_when_the_text_is_complete() -> None:
    view_model = make_view_model()
    view_model.start_test()
    view_model.type_text("hello world")
    assert view_model.is_locked()
    assert view_model.status_text() == STATUS_FINISHED_TEXT


def test_input_is_locked_when_the_time_is_up() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text("h")
    clock.advance(TEST_DURATION_SECONDS)
    view_model.check_time()
    assert view_model.is_locked()
    assert view_model.remaining_seconds() == 0


def finished_view_model(typed: str = "hello worlx") -> TypingViewModel:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text(typed[:1])
    clock.advance(30)
    view_model.type_text(typed)
    return view_model


def test_result_text_is_empty_until_the_test_is_finished() -> None:
    view_model = make_view_model()
    view_model.start_test()
    view_model.type_text("h")
    assert view_model.result_text() == ""
    assert not view_model.has_result()


def test_calculate_wpm_gives_the_speed_of_the_finished_test() -> None:
    view_model = finished_view_model()
    assert view_model.calculate_wpm() == pytest.approx(10 / 5 / 0.5)


def test_calculate_accuracy_gives_the_share_of_correct_characters() -> None:
    view_model = finished_view_model()
    assert view_model.calculate_accuracy() == pytest.approx(10 / 11 * 100)


def test_result_text_shows_speed_accuracy_and_counts() -> None:
    assert finished_view_model().result_text() == (
        "4.0 WPM - accuracy 90.9 % - 10 correct, 1 wrong"
    )


def test_result_is_refused_while_the_test_is_not_finished() -> None:
    view_model = make_view_model()
    view_model.start_test()
    with pytest.raises(TestNotFinishedError):
        view_model.calculate_wpm()
    with pytest.raises(TestNotFinishedError):
        view_model.calculate_accuracy()


def test_result_is_refused_before_a_test_starts() -> None:
    with pytest.raises(NoActiveTestError):
        make_view_model().calculate_wpm()


def test_result_comes_from_a_time_out_with_the_full_duration() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text("hello")
    clock.advance(TEST_DURATION_SECONDS)
    view_model.check_time()
    assert view_model.calculate_wpm() == pytest.approx(1.0)
    assert view_model.calculate_accuracy() == pytest.approx(100.0)


def test_restart_from_a_finished_test_gives_a_fresh_ready_test() -> None:
    view_model = finished_view_model()
    view_model.restart()
    assert view_model.typed_text() == ""
    assert view_model.sample_text() == "hello world"
    assert view_model.marks() == (CharacterMark.PENDING,) * len("hello world")
    assert view_model.result_text() == ""
    assert not view_model.is_locked()
    assert view_model.status_text() == (
        f"{TEST_DURATION_SECONDS} s - the time starts when you type"
    )
    assert view_model.remaining_seconds() == TEST_DURATION_SECONDS


def test_restart_from_a_running_test_resets_the_time_and_input() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    view_model.start_test()
    view_model.type_text("hel")
    clock.advance(20)
    view_model.restart()
    assert view_model.typed_text() == ""
    assert view_model.remaining_seconds() == TEST_DURATION_SECONDS
    assert not view_model.is_locked()
    clock.advance(100)
    view_model.check_time()
    assert not view_model.is_locked()


def test_restart_starts_the_clock_again_on_the_first_key() -> None:
    view_model = finished_view_model()
    view_model.restart()
    view_model.type_text("h")
    assert view_model.status_text() == f"{TEST_DURATION_SECONDS} s left"


def finish(view_model: TypingViewModel, clock: FakeClock) -> None:
    view_model.start_test()
    view_model.type_text("h")
    clock.advance(30)
    view_model.type_text("hello world")


def test_list_sample_texts_gives_the_texts_of_the_use_case() -> None:
    assert make_view_model().list_sample_texts() == (OTHER_TEXT, TEXT)


def test_sample_text_labels_use_the_first_words_with_a_number() -> None:
    assert make_view_model().sample_text_labels() == (
        "1. one two three four...",
        "2. hello world...",
    )


def test_current_label_is_empty_before_a_test_starts() -> None:
    assert make_view_model().current_label() == ""


def test_current_label_names_the_text_shown() -> None:
    view_model = make_view_model()
    view_model.start_test()
    assert view_model.current_label() == "2. hello world..."


def test_current_label_is_empty_for_a_text_outside_the_list() -> None:
    view_model = make_view_model()
    view_model.start_test(SampleText("unlisted"))
    assert view_model.current_label() == ""


def test_choose_text_before_a_test_starts_starts_one() -> None:
    view_model = make_view_model()
    assert view_model.can_choose_text() is False
    assert view_model.choose_text(OTHER_TEXT) is None


def test_choose_text_changes_the_text_while_ready() -> None:
    view_model = make_view_model()
    view_model.start_test()
    assert view_model.can_choose_text()
    view_model.choose_text(OTHER_TEXT)
    assert view_model.sample_text() == OTHER_TEXT.text


def test_choose_text_is_refused_after_the_first_character() -> None:
    view_model = make_view_model()
    view_model.start_test()
    view_model.type_text("h")
    assert not view_model.can_choose_text()
    assert view_model.choose_text(OTHER_TEXT) is None
    assert view_model.sample_text() == TEXT.text
    assert view_model.typed_text() == "h"


def test_choose_text_is_refused_when_finished() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock)
    finish(view_model, clock)
    assert view_model.choose_text(OTHER_TEXT) is None


def test_finishing_saves_the_result_once() -> None:
    clock = FakeClock(today=date(2026, 4, 5))
    store = FakeHighScoreStore()
    view_model = make_view_model(clock, store)
    finish(view_model, clock)
    view_model.check_time()
    view_model.type_text("hello world")
    assert store.save_calls == 1
    assert store.scores.scores[0].achieved_on == date(2026, 4, 5)


def test_a_new_test_saves_its_own_result() -> None:
    clock = FakeClock()
    store = FakeHighScoreStore()
    view_model = make_view_model(clock, store)
    finish(view_model, clock)
    finish(view_model, clock)
    assert store.save_calls == 2


def test_running_test_saves_nothing() -> None:
    store = FakeHighScoreStore()
    view_model = make_view_model(store=store)
    view_model.start_test()
    view_model.type_text("h")
    assert store.save_calls == 0


def test_time_running_out_saves_the_result() -> None:
    clock = FakeClock()
    store = FakeHighScoreStore()
    view_model = make_view_model(clock, store)
    view_model.start_test()
    view_model.type_text("hel")
    clock.advance(TEST_DURATION_SECONDS)
    view_model.check_time()
    assert store.save_calls == 1


def test_high_score_lines_say_so_when_there_is_no_result() -> None:
    view_model = make_view_model()
    view_model.list_high_scores()
    assert view_model.high_score_lines() == ("No results yet",)


def test_high_score_lines_show_rank_speed_accuracy_and_date() -> None:
    clock = FakeClock(today=date(2026, 4, 5))
    view_model = make_view_model(clock)
    finish(view_model, clock)
    assert view_model.high_score_lines() == (" 1.    4.4 WPM  100.0 %  2026-04-05",)


def test_list_high_scores_reads_the_stored_list() -> None:
    clock = FakeClock()
    store = FakeHighScoreStore()
    make_view_model(clock, store)
    finish(make_view_model(clock, store), clock)
    fresh = make_view_model(clock, store)
    assert len(fresh.list_high_scores().scores) == 1
    assert len(fresh.high_score_lines()) == 1


def test_store_failure_is_shown_in_the_status_and_does_not_raise() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock, FakeHighScoreStore(fail=True))
    finish(view_model, clock)
    assert view_model.status_text() == (
        f"{STATUS_FINISHED_TEXT} - could not remember the result"
    )
    assert view_model.high_score_lines() == ("No results yet",)
    assert view_model.result_text() != ""


def test_status_is_clean_again_after_a_failed_save_and_a_restart() -> None:
    clock = FakeClock()
    view_model = make_view_model(clock, FakeHighScoreStore(fail=True))
    finish(view_model, clock)
    view_model.restart()
    assert "could not" not in view_model.status_text()
