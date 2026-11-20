"""@file helpers.py
@brief Helpers that find and drive the chooser of the main window in a test.
"""

import tkinter

from typing_speed_test.constants import WIDGET_NAME_CHOOSER


def find_chooser(root: tkinter.Tk) -> tkinter.OptionMenu:
    """@brief Find the text chooser of the main window.

    @param root The main window.
    @return The drop-down list of sample texts.
    """
    row = root.nametowidget(f".{WIDGET_NAME_CHOOSER}")
    return next(c for c in row.winfo_children() if isinstance(c, tkinter.OptionMenu))


def choose_text(root: tkinter.Tk, index: int) -> None:
    """@brief Pick a sample text in the chooser, as a click on its entry would.

    @param root The main window.
    @param index Position of the entry, counted from 0.
    """
    chooser = find_chooser(root)
    menu = root.nametowidget(str(chooser.cget("menu")))
    menu.invoke(index)
    root.update()
