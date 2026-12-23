"""
What the classes have in common that stand at a place of a QCborArray,
QCborMap, QJsonArray or QJsonObject of Qt
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-18, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteSpace

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional

#  How many of what a container holds: by the class of Qt it is of.
_WORDS = {
    'QCborArray': 'values',
    'QCborMap': 'pairs',
    'QJsonArray': 'values',
    'QJsonObject': 'pairs',
}


class ContainerPart(CuteMixin):
  """
  The base of the cute classes whose C++ objects stand at a place of a
  QCborArray, QCborMap, QJsonArray or QJsonObject, the containers of Qt's
  CBOR and JSON ('QCborValue.isContainer'), and say nothing of it: the
  iterators of the four, and QCborValueRef, QCborValueConstRef,
  QJsonValueRef and QJsonValueConstRef.

  In C++ such an object is a bare pointer and a number, and Qt reads what
  stands there without looking: past the end, in a container that is gone,
  or in one that was copied and changed since. So a cute one stands on the
  container it was taken from ('CuteMixin._standOn'), and is looked for in
  it before each use that reads or writes what stands at its place:

  - The container lives as long as one of them does, as in
    'QJsonDocument.fromJson(data).array()[0].toInt()'.
  - One stands for a place, its number: it reads what the container holds
    at that place now, as Qt's references of JSON do, also after values
    were taken out or put in before it, or the container was copied and
    changed.
  - Where the container has no value at that place, each such use raises
    'IndexError', and nothing reaches C++: an iterator at the end, one of a
    container that was emptied, one a program made with no container, as
    'QCborArray.Iterator()'.
  - Comparing two iterators, copying one and stepping it by a number read
    nothing of the container, and are taken anywhere, as in C++.
  - Handed to a function of a container, an iterator of another container
    is refused, with 'ValueError'.

  What a class writes is '__find_rituals__': the ritual that looks for one
  of its objects, by the class of Qt of the container. Each takes the
  object, the container, a number of places from it, and 1 where the end
  counts, else 0, and gives the place, or -1 where there is none.
  """

  #  The rituals that look for an object of this class in a container, by
  #  the class of Qt the container is of.
  __find_rituals__: Dict[str, str] = {}

  @staticmethod
  def _valueFor(wanted: type, name: str, value: Any) -> Any:
    """
    Gives the QJsonValue or the QCborValue for what a program writes into one
    of the four containers, as in 'QJsonObject({"a": None})' and 'array[0] =
    5': what C++ makes one of by itself, see '__implicit_from__' of the two
    classes, and for None the value null. Written by hand on 2026-12-22.

    Parameters
    ----------

    wanted : type
      QJsonValue or QCborValue.

    name : str
      The name of the argument, for the words of the error.

    value : Any
      What the program wrote.

    Raises
    ------

    TypeException
      C++ makes no such value of it: JSON and CBOR have no word for it.
    """
    if value is None:
      return wanted(wanted.Type.Null)
    fitting = CuteSpace._fitImplicit(wanted, value, asCarried=False)
    if fitting is None:
      raise TypeException(name, value, wanted)
    return fitting[0]

  @classmethod
  def _cuteIn(cls, address: int, box: Any) -> Any:
    """
    Gives a new cute object around a copy a ritual has just made for Python,
    as '_cuteOwning', standing in the container given.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    box : Any
      The cute container it stands in, which it holds.

    Returns
    -------

    Any
      The cute object.
    """
    cuteSide = cls._cuteOwning(address)
    cuteSide._standOn(box)
    return cuteSide

  @classmethod
  def _cuteBeside(cls, address: int, other: Any) -> Any:
    """
    Gives a new cute object around a copy a ritual has just made for Python,
    as '_cuteOwning', standing in the container another one stands in: for
    'it + 1', 'it[0]' and their like.

    Parameters
    ----------

    address : int
      What the ritual gave back: where the copy is.

    other : Any
      The cute object it was made of.

    Returns
    -------

    Any
      The cute object.
    """
    cuteSide = cls._cuteOwning(address)
    cuteSide._standOn(*(other.__stands_on__ or ()))
    return cuteSide

  def _standOn(self, *others: Any) -> None:
    """
    Holds each of 'others', as 'CuteMixin._standOn' does, from Python alone.
    The C++ object of an iterator or a reference of these containers is two
    numbers and reads nothing of its container as it is removed (each ritual
    of '__find_rituals__' asserts it is trivially destructible), so it need
    not wait for the container, and 'Ugly' is not told: that took more time
    than the use of it.

    Raises
    ------

    TypeException
      One of 'others' is no cute object.
    """
    for other in others:
      if not isinstance(other, CuteMixin):
        raise TypeException('other', other, CuteMixin)
    self.__stands_on__ = (*(self.__stands_on__ or ()), *others)

  def _getBox(self) -> Optional[Any]:
    """
    Gives the container this one stands on, as it was taken from it: the
    first of what it stands on that a ritual of '__find_rituals__' knows.
    None where it stands on none.
    """
    for holder in self.__stands_on__ or ():
      if getattr(holder, '__qt_class__', None) in self.__find_rituals__:
        return holder
    return None

  def _getBareSide(self) -> Any:
    """
    Gives the Ugly without a look where the object stands, for what reads
    nothing of the container: comparing, copying, stepping, and looking
    itself.
    """
    if self.__ugly_side__ is None:
      self._createUglySide()
    return self.__ugly_side__

  def _findIn(self, box: Any, offset: int, extra: int) -> int:
    """
    Asks C++ where this one stands in a container, and has it stand at the
    container as it is now: the ritual of '__find_rituals__'. A class whose
    objects may stand on something else writes its own.

    Parameters
    ----------

    box : Any
      The cute container, which '_getBox' gave.

    offset : int
      How many places from this one the place looked at is.

    extra : int
      1 where the end of the container counts as a place, else 0.

    Returns
    -------

    int
      The place this one stands at, or -1 where the place looked at is
      none of the container.
    """
    ritual = self.__find_rituals__[box.__qt_class__]
    return self._getBareSide().call(
        ritual, box.__ugly_side__.getAddress(), offset, extra)

  def _sayNone(self, box: Any, offset: int, extra: int) -> str:
    """Gives the words for a place the container has not."""
    word = _WORDS.get(box.__qt_class__, 'values')
    if extra:
      infoSpec = """The %s this '%s' stands in holds %d %s, and has no place
      where it stands: past the end, or before the first."""
      info = infoSpec % (
          box.__qt_class__, type(self).__name__, box.size(), word)
    elif offset:
      infoSpec = """The %s this '%s' stands in holds %d %s, and has none %d
      places from it."""
      info = infoSpec % (
          box.__qt_class__, type(self).__name__, box.size(), word, offset)
    else:
      infoSpec = """The %s this '%s' stands in holds %d %s, and has none
      where it stands: at the end, or past it, or before the first."""
      info = infoSpec % (
          box.__qt_class__, type(self).__name__, box.size(), word)
    return ' '.join(info.split())

  def _lookAt(self, offset: int = 0, extra: int = 0) -> int:
    """
    Looks where this one stands in its container, before C++ reads or
    writes at its place, and has it stand at the container as it is now.

    Parameters
    ----------

    offset : int
      How many places from this one the place read is: 'j' of 'it[j]'.

    extra : int
      1 where the end of the container counts as a place, as for 'insert'
      before an iterator, else 0.

    Returns
    -------

    int
      The place this one stands at.

    Raises
    ------

    IndexError
      It stands in no container, or the container has no such place.

    RuntimeError
      Qt has removed the container, which a cute object of another C++
      object held in place.
    """
    box = self._getBox()
    if box is None:
      infoSpec = """This '%s' stands in no container: no function of one
      gave it, and C++ would read where nothing is."""
      raise IndexError(' '.join((infoSpec % type(self).__name__).split()))
    if box.__ugly_side__ is None or box.__ugly_side__.isGone():
      infoSpec = """Qt has removed the '%s' this '%s' stood in, and what it
      stood at with it."""
      info = infoSpec % (box.__qt_class__, type(self).__name__)
      raise RuntimeError(' '.join(info.split()))
    place = self._findIn(box, offset, extra)
    if place < 0:
      raise IndexError(self._sayNone(box, offset, extra))
    return place

  def _placeIn(self, box: Any, extra: int = 0) -> int:
    """
    Looks where this iterator stands in a container it is handed to, as
    '_lookAt', for a function of the container that takes it.

    Parameters
    ----------

    box : Any
      The cute container whose function is called.

    extra : int
      1 where the end counts, as for 'insert', else 0.

    Returns
    -------

    int
      The place it stands at.

    Raises
    ------

    ValueError
      It stands in another container, or in none.

    IndexError
      The container has no such place.
    """
    own = self._getBox()
    address = box.__ugly_side__.getAddress() if box.__ugly_side__ else None
    if own is None or own.__ugly_side__ is None or (
        own.__ugly_side__.getAddress() != address):
      infoSpec = """This '%s' stands in another %s than the one it is handed
      to, or in none; C++ would take its place in that one as a number."""
      info = infoSpec % (type(self).__name__, box.__qt_class__)
      raise ValueError(' '.join(info.split()))
    return self._lookAt(0, extra)

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once this one has been found standing at a
    place of its container, which has a value there.

    Raises
    ------

    IndexError
      It stands in no container, or where the container holds nothing.

    RuntimeError
      Qt has removed the container.
    """
    ugly = super()._getUglySide(**kwargs)
    self._lookAt(0, 0)
    return ugly
