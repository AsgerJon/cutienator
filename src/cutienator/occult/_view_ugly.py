"""
ViewUgly is the Ugly of a view of rows: it is told first of rows that went in
silence.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class ViewUgly(Ugly):
  """
  Stands for one QAbstractItemView, as a QTreeView.

  Rows that go while the signals of their model are blocked are told of once
  these are open again, and until then a view has places inside of rows that
  are gone. A program may ask it for something before that:

    model.blockSignals(True)
    model.clear()
    view.resizeColumnToContents(0)
    model.blockSignals(False)

  So the view is told first here. See cute_quiet_rows.cpp. A cute class says
  in '__ugly_class__' that its objects are stood for by one of these; see
  'CuteMixin._createUgly'. Written by hand on 2026-12-23 (the ledger's P248).
  """

  #  Class Variables
  #  How many models had rows go in silence and were not told of, and how
  #  many are being told of now: two numbers C++ keeps, read where they are.
  #  None as long as there was no such model.
  __row_counts__ = None

  @classmethod
  def learnCounts(cls) -> None:
    """Finds the two numbers. A model whose rows go in silence asks this."""
    if ViewUgly.__row_counts__ is None:
      address = Rituals.callFrom('QtCore', 'ritual_cute_rows_counts')
      ViewUgly.__row_counts__ = (ctypes.c_int * 2).from_address(address)

  @classmethod
  def isTelling(cls, hearer: Any = None) -> bool:
    """Says whether views are told of such a model now, in this thread: by
    a signal its own functions are not to hear. Where 'hearer' is the address
    of an object, whether it is that object that is told."""
    counts = ViewUgly.__row_counts__
    return counts is not None and counts[1] > 0 and Rituals.callFrom(
        'QtCore', 'ritual_cute_rows_telling', hearer)

  def call(self, ritualName: str, *args: Any) -> Any:
    """Runs one ritual on the view, as 'Ugly.call', which has heard by then
    of every row that is gone."""
    counts = ViewUgly.__row_counts__
    if counts is not None and counts[0] > 0:
      Rituals.callFrom('QtCore', 'ritual_cute_rows_look')
    return Ugly.call(self, ritualName, *args)
