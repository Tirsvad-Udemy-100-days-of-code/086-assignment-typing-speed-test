"""@file typing_view.py
@brief The main window: draws what the view model holds and holds no rule.
"""

import tkinter

from typing_speed_test.constants import (
    APP_NAME,
    CHOOSER_CAPTION,
    CHOOSER_PADDING,
    COLOR_CORRECT_FOREGROUND,
    COLOR_PENDING_FOREGROUND,
    COLOR_SAMPLE_BACKGROUND,
    COLOR_WRONG_BACKGROUND,
    COLOR_WRONG_FOREGROUND,
    HIGH_SCORES_FONT,
    HIGH_SCORES_HEADING,
    HIGH_SCORES_HEADING_FONT,
    INPUT_FONT,
    RESTART_BUTTON_TEXT,
    RESULT_FONT,
    SAMPLE_TEXT_FONT,
    SAMPLE_TEXT_HEIGHT_LINES,
    SAMPLE_TEXT_WIDTH_CHARS,
    STATUS_FONT,
    TAG_CORRECT,
    TAG_PENDING,
    TAG_WRONG,
    TIMER_INTERVAL_MS,
    WIDGET_NAME_CHOOSER,
    WIDGET_NAME_HIGH_SCORES,
    WIDGET_NAME_RESTART,
    WIDGET_NAME_RESULT,
    WINDOW_HEIGHT,
    WINDOW_PADDING,
    WINDOW_WIDTH,
)
from typing_speed_test.domain.enums import CharacterMark
from typing_speed_test.domain.sample_text import SampleText
from typing_speed_test.presentation.features.typing_test.typing_view_model import (
    TypingViewModel,
)

_TAG_OF_MARK = {
    CharacterMark.CORRECT: TAG_CORRECT,
    CharacterMark.WRONG: TAG_WRONG,
    CharacterMark.PENDING: TAG_PENDING,
}


class TypingView:
    """@brief The Tkinter main window of the typing test."""

    def __init__(self, view_model: TypingViewModel) -> None:
        """@brief Build the view; no window is opened yet.

        @param view_model What the window shows.
        """
        self._view_model = view_model
        self._root: tkinter.Tk | None = None
        self._sample: tkinter.Text | None = None
        self._input: tkinter.Entry | None = None
        self._input_text: tkinter.StringVar | None = None
        self._status: tkinter.Label | None = None
        self._result: tkinter.Label | None = None
        self._tick_job: str | None = None
        self._chooser: tkinter.OptionMenu | None = None
        self._chooser_choice: tkinter.StringVar | None = None
        self._high_scores: tkinter.Label | None = None
        self._texts_by_label: dict[str, SampleText] = {}

    def open_window(self) -> tkinter.Tk:
        """@brief Start a test and draw the window.

        @return The window, shown and not yet in its event loop.
        """
        self._view_model.start_test()
        self._view_model.list_high_scores()
        root = tkinter.Tk()
        self._root = root
        root.title(APP_NAME)
        root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self._build_chooser(root)
        self._sample = self._build_sample(root)
        self._input_text = tkinter.StringVar(root, self._view_model.typed_text())
        self._input = tkinter.Entry(
            root, font=INPUT_FONT, textvariable=self._input_text
        )
        self._input.pack(fill=tkinter.X, padx=WINDOW_PADDING)
        self._status = tkinter.Label(root, font=STATUS_FONT)
        self._status.pack(padx=WINDOW_PADDING, pady=WINDOW_PADDING, anchor=tkinter.W)
        self._result = tkinter.Label(root, font=RESULT_FONT, name=WIDGET_NAME_RESULT)
        self._result.pack(padx=WINDOW_PADDING, anchor=tkinter.W)
        tkinter.Button(
            root,
            text=RESTART_BUTTON_TEXT,
            name=WIDGET_NAME_RESTART,
            command=self._on_restart,
        ).pack(padx=WINDOW_PADDING, pady=WINDOW_PADDING, anchor=tkinter.W)
        self._build_high_scores(root)
        self._input_text.trace_add("write", self._on_input_changed)
        self._render()
        self._schedule_tick()
        return root

    def focus_input(self) -> None:
        """@brief Put the keyboard focus in the input field."""
        if self._input is not None:
            self._input.focus_force()

    def run(self) -> None:
        """@brief Open the window and wait until it is closed."""
        root = self.open_window()
        self.focus_input()
        root.mainloop()

    def _build_chooser(self, root: tkinter.Tk) -> None:
        """@brief Draw the caption and the drop-down list of sample texts."""
        row = tkinter.Frame(root, name=WIDGET_NAME_CHOOSER)
        tkinter.Label(row, text=CHOOSER_CAPTION, font=STATUS_FONT).pack(
            side=tkinter.LEFT
        )
        labels = self._view_model.sample_text_labels()
        self._texts_by_label = dict(
            zip(labels, self._view_model.list_sample_texts(), strict=True)
        )
        self._chooser_choice = tkinter.StringVar(root, self._view_model.current_label())
        self._chooser = tkinter.OptionMenu(
            row, self._chooser_choice, *labels, command=self._on_text_chosen
        )
        self._chooser.configure(font=STATUS_FONT)
        self._chooser.pack(side=tkinter.LEFT, padx=WINDOW_PADDING)
        row.pack(padx=WINDOW_PADDING, pady=CHOOSER_PADDING, anchor=tkinter.W)

    def _build_high_scores(self, root: tkinter.Tk) -> None:
        """@brief Draw the heading and the lines of the high score list."""
        box = tkinter.Frame(root, name=WIDGET_NAME_HIGH_SCORES)
        tkinter.Label(
            box, text=HIGH_SCORES_HEADING, font=HIGH_SCORES_HEADING_FONT
        ).pack(anchor=tkinter.W)
        self._high_scores = tkinter.Label(
            box,
            font=HIGH_SCORES_FONT,
            justify=tkinter.LEFT,
        )
        self._high_scores.pack(anchor=tkinter.W)
        box.pack(padx=WINDOW_PADDING, anchor=tkinter.W)

    def _on_text_chosen(self, label: str) -> None:
        """@brief Start a ready test with the chosen text and draw it."""
        if self._sample is None or self._input_text is None:
            return
        self._view_model.choose_text(self._texts_by_label[label])
        self._show_sample(self._sample)
        self._input_text.set(self._view_model.typed_text())
        self._render()

    def _build_sample(self, root: tkinter.Tk) -> tkinter.Text:
        """@brief Draw the sample text box with its colour tags."""
        sample = tkinter.Text(
            root,
            font=SAMPLE_TEXT_FONT,
            width=SAMPLE_TEXT_WIDTH_CHARS,
            height=SAMPLE_TEXT_HEIGHT_LINES,
            wrap=tkinter.WORD,
            background=COLOR_SAMPLE_BACKGROUND,
            relief=tkinter.FLAT,
        )
        sample.tag_config(TAG_CORRECT, foreground=COLOR_CORRECT_FOREGROUND)
        sample.tag_config(
            TAG_WRONG,
            foreground=COLOR_WRONG_FOREGROUND,
            background=COLOR_WRONG_BACKGROUND,
        )
        sample.tag_config(TAG_PENDING, foreground=COLOR_PENDING_FOREGROUND)
        self._show_sample(sample)
        sample.pack(padx=WINDOW_PADDING, pady=WINDOW_PADDING, anchor=tkinter.W)
        return sample

    def _show_sample(self, sample: tkinter.Text) -> None:
        """@brief Put the current sample text in the read-only box."""
        sample.configure(state=tkinter.NORMAL)
        sample.delete("1.0", tkinter.END)
        sample.insert("1.0", self._view_model.sample_text())
        sample.configure(state=tkinter.DISABLED)

    def _on_input_changed(self, *_: str) -> None:
        """@brief Pass the changed input to the view model and redraw."""
        if self._input_text is None:
            return
        self._view_model.type_text(self._input_text.get())
        self._render()

    def _on_tick(self) -> None:
        """@brief Look at the clock, redraw, and ask for the next look."""
        self._tick_job = None
        if self._root is None:
            return
        self._view_model.check_time()
        self._render()
        if not self._view_model.is_locked():
            self._schedule_tick()

    def _schedule_tick(self) -> None:
        """@brief Ask for one look at the clock, replacing any earlier ask."""
        if self._root is None:
            return
        if self._tick_job is not None:
            self._root.after_cancel(self._tick_job)
        self._tick_job = self._root.after(TIMER_INTERVAL_MS, self._on_tick)

    def _on_restart(self) -> None:
        """@brief Ask the view model for a new test and draw it."""
        if self._sample is None or self._input_text is None:
            return
        self._view_model.restart()
        self._show_sample(self._sample)
        self._input_text.set(self._view_model.typed_text())
        self._render()
        self._schedule_tick()
        self.focus_input()

    def _render(self) -> None:
        """@brief Draw the colours, the status line and the lock."""
        if (
            self._sample is None
            or self._input is None
            or self._input_text is None
            or self._status is None
            or self._result is None
            or self._chooser is None
            or self._chooser_choice is None
            or self._high_scores is None
        ):
            return
        self._draw_marks(self._sample)
        self._status.configure(text=self._view_model.status_text())
        self._result.configure(text=self._view_model.result_text())
        if self._input_text.get() != self._view_model.typed_text():
            self._input_text.set(self._view_model.typed_text())
        lines = self._view_model.high_score_lines()
        self._high_scores.configure(text="\n".join(lines))
        self._chooser_choice.set(self._view_model.current_label())
        self._chooser.configure(
            state=tkinter.NORMAL
            if self._view_model.can_choose_text()
            else tkinter.DISABLED
        )
        locked = self._view_model.is_locked()
        self._input.configure(state=tkinter.DISABLED if locked else tkinter.NORMAL)

    def _draw_marks(self, sample: tkinter.Text) -> None:
        """@brief Tag every sample character as correct, wrong or pending."""
        for tag in (TAG_CORRECT, TAG_WRONG, TAG_PENDING):
            sample.tag_remove(tag, "1.0", tkinter.END)
        for index, mark in enumerate(self._view_model.marks()):
            sample.tag_add(_TAG_OF_MARK[mark], f"1.0+{index}c", f"1.0+{index + 1}c")
