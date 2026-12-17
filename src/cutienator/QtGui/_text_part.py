"""
What the classes have in common that point into a QTextDocument of Qt
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple


class TextPart(CuteMixin):
  """
  The base of the cute classes whose C++ objects point into a QTextDocument
  and say nothing of it: QTextBlock with its iterator, QTextFragment,
  QTextTableCell, the iterator of QTextFrame, and QTextLayout.

  In C++ such an object is a bare pointer and a number: once the document is
  removed, asking it anything reads memory that is gone. So a cute one holds
  what it goes with, in '__goes_with__':

  - The document lives as long as a program holds a block of it, as in
    'QTextDocument('abc').firstBlock()'.
  - Where Qt removes the document all the same, as by 'deleteLater', or a
    table with 'document.clear()', each use raises 'RuntimeError' and nothing
    reaches C++.
  """

  #  The cute objects this one goes with, each held by it: the document, and
  #  the frame or table where it is of one. Empty where nobody knows any.
  __goes_with__: Tuple[Any, ...] = ()

  @classmethod
  def _cutePart(cls, address: int, *holders: Any) -> Any:
    """
    Gives a new cute object around a copy a ritual has just made for Python,
    as '_cuteOwning', which goes with the objects given.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    *holders : Any
      The cute objects it goes with. None stands for one that is not there.

    Returns
    -------

    Any
      The cute object, which holds them.
    """
    cuteSide = super()._cuteOwning(address)
    cuteSide.__goes_with__ = (
        *(holder for holder in holders if holder is not None),)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once all this one goes with has been found
    to be there.

    Raises
    ------

    RuntimeError
      Qt has removed the document, frame or table, and what this one points
      at with it.
    """
    for holder in self.__goes_with__:
      if holder.__ugly_side__.isGone():
        infoSpec = """Qt has removed the '%s' this '%s' was of, and what it
        stood for with it."""
        info = infoSpec % (type(holder).__name__, type(self).__name__)
        raise RuntimeError(' '.join(info.split()))
    return super()._getUglySide(**kwargs)
