"""
The kit the example programs of cutienator are built of, which works
without signals, as cutienator has none yet:

- 'Command' and 'Menu': menus whose entries and keys run Python
  functions, through 'QAction.event' and 'QMenu.mouseReleaseEvent'.
- 'Theme': the dark look and the colors of the examples.
- 'ScaleBar': a bar that sets a number by dragging.
- 'IconStrip': a row of small buttons, each an icon.
- 'Button' and 'CheckBox': a push button and a check box that run
  Python functions, through 'nextCheckState'.
- 'History': the steps that can be undone and redone.
- 'SaveQuestion': save, go on without saving, or cancel.
- 'Row' and 'RowList': a list of rows that draws itself, for panels
  and pickers.
- 'SearchField': a line of text that tells of its keys and of each
  change of its text.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._theme import Theme
from ._history import History
from ._command import Command
from ._menu import Menu
from ._scale_bar import ScaleBar
from ._icon_strip import IconStrip
from ._button import Button
from ._check_box import CheckBox
from ._save_question import SaveQuestion
from ._row import Row
from ._row_list import RowList
from ._search_field import SearchField

__all__ = [
    'Theme', 'History', 'Command', 'Menu', 'ScaleBar', 'IconStrip',
    'Button', 'CheckBox', 'SaveQuestion', 'Row', 'RowList', 'SearchField',
]
