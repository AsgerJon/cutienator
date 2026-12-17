"""
What the classes have in common that point into a QTextDocument of Qt
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from ..cute import CuteMixin

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class TextPart(CuteMixin):
  """
  The base of the cute classes whose C++ objects point into a QTextDocument
  and say nothing of it: QTextBlock with its iterator, QTextFragment,
  QTextTableCell, the iterator of QTextFrame, and QTextLayout.

  In C++ such an object is a bare pointer and a number: once the document is
  removed, or only its text was changed, asking it anything may read memory
  that is gone. So a cute one holds what it goes with, in '__goes_with__',
  and is looked for in the document before each use:

  - The document lives as long as a program holds a block of it, as in
    'QTextDocument('abc').firstBlock()'.
  - Where Qt removes the document all the same, as by 'deleteLater', or a
    table with 'document.clear()', each use raises 'RuntimeError' and nothing
    reaches C++.
  - Where a change of the text has taken the block, the fragment or the cell
    out of its document, 'isValid()' says False, and every other use raises
    'RuntimeError'. One that only moved, as lines came and went above it, is
    found and goes on.
  - Qt gives the number of a block that went to the next new one. A block
    held while 'setPlainText' replaces the whole text may so stand for one
    of the new text afterwards, as in C++.
  - Two of them are compared, and one is copied, without a look: Qt reads
    nothing of the text for it.

  What a class does itself is '_findPlace', which asks C++ where the object
  is. It is asked through Qt's public functions alone: the object is
  compared with those the document has, and never read before it is found.
  """

  #  The cute objects this one goes with, each held by it: the document, and
  #  the frame or table where it is of one. Empty where nobody knows any.
  __goes_with__: Tuple[Any, ...] = ()

  #  Where it was found last, and so where it is looked for first: the number
  #  of its block, or row and column of a cell in one number. None where it
  #  is not looked for, as for a block Qt lends a function of Python for a
  #  call.
  __place_found__: Optional[int] = None

  #  For what Qt gives no number of: the address of the document, that of one
  #  or two places in it as Qt's iterators, and the memory they are in.
  __place_ends__: Optional[Tuple[int, int, Any]] = None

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

  def _createEnds(self) -> Tuple[int, int, Any]:
    """
    Gives what '__place_ends__' holds, with memory for two iterators of Qt
    that a ritual is to write. The document is the first this one goes with.
    """
    memory = (ctypes.c_uint64 * 8)()
    document = self.__goes_with__[0].__ugly_side__.getAddress()
    return document, ctypes.addressof(memory), memory

  def _copyPlace(self, other: TextPart) -> None:
    """
    Has this one, made as a copy of another, go with what that one goes with
    and stand where it stands.

    Parameters
    ----------

    other : TextPart
      The one copied, of the same class.
    """
    self.__goes_with__ = other.__goes_with__
    self.__place_found__ = other.__place_found__
    self.__place_ends__ = other.__place_ends__

  def _requireHolders(self) -> None:
    """
    Looks whether all this one goes with is there.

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

  def _getBareSide(self) -> Any:
    """
    Gives the Ugly without a look where the object is, for what reads nothing
    of the text: comparing, copying, and looking itself.
    """
    if self.__ugly_side__ is None:
      self._createUglySide()
    return self.__ugly_side__

  def _findPlace(self, ugly: Any) -> bool:
    """
    Looks for what this one stands for in its document, and notes where it
    was. Each class of which an object can go with a change of the text
    writes its own; nothing is looked for here.

    Parameters
    ----------

    ugly : Any
      The Ugly of this object.

    Returns
    -------

    bool
      Whether it is there.
    """
    return True

  def _notePlace(self, found: int) -> bool:
    """
    Notes where a ritual has found this one, and says whether it has: a place
    below 0 is none.
    """
    if found < 0:
      return False
    self.__place_found__ = found
    return True

  def _isThere(self) -> bool:
    """
    Says whether the document still has what this one stands for.

    Raises
    ------

    RuntimeError
      Qt has removed the document, frame or table itself.
    """
    self._requireHolders()
    return self._findPlace(self._getBareSide())

  def _sayGone(self) -> str:
    """Gives the words for one that was looked for and not found."""
    infoSpec = """The text of the document was changed, and what this '%s'
    stood for went with it."""
    return ' '.join((infoSpec % type(self).__name__).split())

  def _compareBare(self, ritualName: str, other: TextPart) -> bool:
    """
    Runs the ritual of '==' or '!=' on this one and another, without a look
    where they are: Qt compares two numbers and reads nothing of the text.
    So one that went with a change of the text can be taken out of a list.

    Parameters
    ----------

    ritualName : str
      The ritual of Qt's operator.

    other : TextPart
      What it is compared with, of the same class.

    Returns
    -------

    bool
      What Qt says.

    Raises
    ------

    RuntimeError
      Qt has removed the document, frame or table of one of them.
    """
    self._requireHolders()
    other._requireHolders()
    return self._getBareSide().call(
        ritualName, other._getBareSide().getAddress())

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once all this one goes with has been found
    to be there, and it itself.

    Raises
    ------

    RuntimeError
      Qt has removed the document, frame or table, and what this one points
      at with it; or the text was changed, and it went with that.
    """
    self._requireHolders()
    ugly = super()._getUglySide(**kwargs)
    if self._findPlace(ugly):
      return ugly
    raise RuntimeError(self._sayGone())
