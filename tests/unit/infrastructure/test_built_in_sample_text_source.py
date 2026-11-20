"""@file test_built_in_sample_text_source.py
@brief Tests of BuiltInSampleTextSource.
"""

import random

from typing_speed_test.constants import MINIMUM_SAMPLE_TEXTS
from typing_speed_test.infrastructure.built_in_sample_text_source import (
    BuiltInSampleTextSource,
)


def test_all_texts_gives_at_least_one_text() -> None:
    assert len(BuiltInSampleTextSource().all_texts()) >= 1


def test_all_texts_are_not_empty() -> None:
    assert all(text.text for text in BuiltInSampleTextSource().all_texts())


def test_random_text_is_one_of_all_texts() -> None:
    source = BuiltInSampleTextSource()
    assert source.random_text() in source.all_texts()


def test_all_texts_offers_the_minimum_number_of_texts() -> None:
    assert len(BuiltInSampleTextSource().all_texts()) >= MINIMUM_SAMPLE_TEXTS


def test_all_texts_are_distinct_plain_ascii() -> None:
    texts = [text.text for text in BuiltInSampleTextSource().all_texts()]
    assert len(set(texts)) == len(texts)
    assert all(text.isascii() for text in texts)


def test_random_text_is_repeatable_with_the_same_seed() -> None:
    first = BuiltInSampleTextSource(random.Random(7))
    second = BuiltInSampleTextSource(random.Random(7))
    assert [first.random_text() for _ in range(5)] == [
        second.random_text() for _ in range(5)
    ]


def test_random_text_uses_the_injected_generator() -> None:
    source = BuiltInSampleTextSource(random.Random(3))
    expected = random.Random(3).choice(source.all_texts())
    assert source.random_text() == expected
