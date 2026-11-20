"""@file errors.py
@brief The refusals of the domain.
"""


class DomainError(Exception):
    """@brief Base of every error the domain rules raise."""


class EmptySampleTextError(DomainError):
    """@brief A sample text was empty."""


class TestNotFinishedError(DomainError):
    """@brief A result was asked for before the test was finished."""

    __test__ = False  # not a pytest class, despite the name


class InvalidScoreInputError(DomainError):
    """@brief A score was asked for with a number that cannot be right."""
