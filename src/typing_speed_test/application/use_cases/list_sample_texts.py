"""@file list_sample_texts.py
@brief Use case that lists the sample texts to choose from.
"""

from typing_speed_test.application.ports.sample_text_source import SampleTextSource
from typing_speed_test.domain.sample_text import SampleText


class ListSampleTexts:
    """@brief Gives the sample texts a person can choose from."""

    def __init__(self, source: SampleTextSource) -> None:
        """@brief Build the use case.

        @param source Where the sample texts come from.
        """
        self._source = source

    def list_sample_texts(self) -> tuple[SampleText, ...]:
        """@brief List every sample text.

        @return The sample texts.
        """
        return self._source.all_texts()
