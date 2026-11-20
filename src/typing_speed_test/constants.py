"""@file constants.py
@brief Every constant of the application, defined once.
"""

from typing import Final

## @brief Name shown in the window title.
APP_NAME: Final[str] = "Typing Speed Test"

## @brief Length of one typing test, in seconds.
TEST_DURATION_SECONDS: Final[int] = 60

## @brief Characters that count as one word when speed is measured.
CHARACTERS_PER_WORD: Final[int] = 5

## @brief Seconds in one minute, used to turn a duration into words per minute.
SECONDS_PER_MINUTE: Final[int] = 60

## @brief The value of a whole, used to express a share as a percentage.
PERCENT_FULL: Final[int] = 100

## @brief Largest number of results the high score list keeps.
MAX_HIGH_SCORES: Final[int] = 10

## @brief Fewest sample texts the application must offer.
MINIMUM_SAMPLE_TEXTS: Final[int] = 5

## @brief Name of the folder in the user's home folder that holds the high scores.
HIGH_SCORE_FOLDER_NAME: Final[str] = ".typing_speed_test"

## @brief Name of the file that holds the high scores.
HIGH_SCORE_FILE_NAME: Final[str] = "high_scores.json"

## @brief Status line shown while the test is ready; `{seconds}` is the test length.
STATUS_READY_TEMPLATE: Final[str] = "{seconds} s - the time starts when you type"

## @brief Width of the main window, in pixels.
WINDOW_WIDTH: Final[int] = 720

## @brief Height of the main window, in pixels.
WINDOW_HEIGHT: Final[int] = 600

## @brief Space around the widgets of the main window, in pixels.
WINDOW_PADDING: Final[int] = 16

## @brief Font of the sample text, as family, size.
SAMPLE_TEXT_FONT: Final[tuple[str, int]] = ("DejaVu Sans", 16)

## @brief Font of the input field, as family, size.
INPUT_FONT: Final[tuple[str, int]] = ("DejaVu Sans", 16)

## @brief Font of the status line, as family, size.
STATUS_FONT: Final[tuple[str, int]] = ("DejaVu Sans", 12)

## @brief Width of the sample text box, in characters.
SAMPLE_TEXT_WIDTH_CHARS: Final[int] = 60

## @brief Height of the sample text box, in lines.
SAMPLE_TEXT_HEIGHT_LINES: Final[int] = 4

## @brief Status line while the test runs; `{seconds}` is the whole seconds left.
STATUS_RUNNING_TEMPLATE: Final[str] = "{seconds} s left"

## @brief Status line when the test has ended.
STATUS_FINISHED_TEXT: Final[str] = "Time is up or the text is complete - finished"

## @brief Milliseconds between two looks at the clock while a test runs.
TIMER_INTERVAL_MS: Final[int] = 200

## @brief Name of the text tag of a correctly typed character.
TAG_CORRECT: Final[str] = "correct"

## @brief Name of the text tag of a wrongly typed character.
TAG_WRONG: Final[str] = "wrong"

## @brief Name of the text tag of a character not typed yet.
TAG_PENDING: Final[str] = "pending"

## @brief Text colour of a correctly typed character.
COLOR_CORRECT_FOREGROUND: Final[str] = "#1b7f1b"

## @brief Text colour of a wrongly typed character.
COLOR_WRONG_FOREGROUND: Final[str] = "#b00020"

## @brief Background colour of a wrongly typed character.
COLOR_WRONG_BACKGROUND: Final[str] = "#f9d6d9"

## @brief Text colour of a character not typed yet.
COLOR_PENDING_FOREGROUND: Final[str] = "#555555"

## @brief Background colour of the sample text box.
COLOR_SAMPLE_BACKGROUND: Final[str] = "#f4f4f4"

## @brief Result line; the words per minute, the accuracy and the two counts.
RESULT_TEMPLATE: Final[str] = (
    "{words_per_minute:.1f} WPM - accuracy {accuracy_percent:.1f} % - "
    "{correct} correct, {wrong} wrong"
)

## @brief Label of the button that starts a new test.
RESTART_BUTTON_TEXT: Final[str] = "Restart"

## @brief Font of the result line, as family, size, weight.
RESULT_FONT: Final[tuple[str, int, str]] = ("DejaVu Sans", 14, "bold")

## @brief Name of the widget that shows the result.
WIDGET_NAME_RESULT: Final[str] = "result"

## @brief Name of the restart button.
WIDGET_NAME_RESTART: Final[str] = "restart"

## @brief Key of the list of results in the high score file.
HIGH_SCORE_KEY_SCORES: Final[str] = "scores"

## @brief Key of the correct character count of one stored result.
HIGH_SCORE_KEY_CORRECT: Final[str] = "correct_characters"

## @brief Key of the wrong character count of one stored result.
HIGH_SCORE_KEY_WRONG: Final[str] = "wrong_characters"

## @brief Key of the seconds a stored result used.
HIGH_SCORE_KEY_ELAPSED: Final[str] = "elapsed_seconds"

## @brief Key of the date a stored result was reached, as an ISO 8601 date.
HIGH_SCORE_KEY_DATE: Final[str] = "achieved_on"

## @brief Text encoding of the high score file.
HIGH_SCORE_FILE_ENCODING: Final[str] = "utf-8"

## @brief Spaces of indentation in the high score file.
HIGH_SCORE_FILE_INDENT: Final[int] = 2

## @brief Suffix of the file a save is written to before it replaces the real one.
HIGH_SCORE_TEMP_SUFFIX: Final[str] = ".tmp"

## @brief Number of words of a sample text shown in the chooser.
CHOOSER_LABEL_WORDS: Final[int] = 4

## @brief Chooser entry; `{number}` counts from 1, `{words}` is the start of the text.
CHOOSER_LABEL_TEMPLATE: Final[str] = "{number}. {words}..."

## @brief Caption in front of the text chooser.
CHOOSER_CAPTION: Final[str] = "Text:"

## @brief Heading of the high score list.
HIGH_SCORES_HEADING: Final[str] = "High scores"

## @brief One high score line; rank, words per minute, accuracy and date.
HIGH_SCORE_LINE_TEMPLATE: Final[str] = (
    "{rank:>2}. {words_per_minute:6.1f} WPM  {accuracy_percent:5.1f} %  "
    "{achieved_on:%Y-%m-%d}"
)

## @brief Line shown while no result is stored.
HIGH_SCORES_EMPTY_TEXT: Final[str] = "No results yet"

## @brief Status line when the test ended and the result could not be stored.
STATUS_SAVE_FAILED_TEMPLATE: Final[str] = "{finished} - could not remember the result"

## @brief Font of the high score heading, as family, size, weight.
HIGH_SCORES_HEADING_FONT: Final[tuple[str, int, str]] = ("DejaVu Sans", 12, "bold")

## @brief Font of the high score lines, as family, size.
HIGH_SCORES_FONT: Final[tuple[str, int]] = ("DejaVu Sans Mono", 10)

## @brief Name of the frame that holds the caption and the text chooser.
WIDGET_NAME_CHOOSER: Final[str] = "chooser"

## @brief Name of the frame that holds the high score heading and its lines.
WIDGET_NAME_HIGH_SCORES: Final[str] = "high_scores"

## @brief Space above and below the text chooser, in pixels.
CHOOSER_PADDING: Final[int] = 8
