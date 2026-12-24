"""
SoughtUgly is the Ugly of a C++ object Qt removes with nobody told: it looks
for the object where the program found it before each use.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from . import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple, Union

  Way = Union[str, Tuple[str, str]]


class SoughtUgly(Ugly):
  """
  Stands for one C++ object that is no QObject and that Qt removes when it
  sees fit, as a row of the data of a graph, or a node of the scene graph;
  see 'SceneUgly', which is built on this.

  Qt tells nobody that such an object went. It has a place in another one,
  though, which Qt can be asked for: the row among those of its proxy, the
  geometry in its node. So the cute object notes the one it was found by, by
  'reachThrough', and before each use C++ looks whether the object is still
  there, by its address alone. Where it is not, its use ends: every use
  raises 'RuntimeError' from then on, and so does every use of what was found
  by it in turn. The object may be there still, in another place: the program
  asks for it anew.

  Until 'reachThrough' is called it is as any 'Ugly'.

  Where Qt has put another object of the class at the very address of one it
  removed, and in the same place, the cute object stands for that one: no
  memory is read that is not of such an object. A new one Python makes there
  ends the one before; see 'setAddress'.

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'.

  Written by hand on 2026-12-22 (the ledger's P215).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isThere(found: int, address: int, way: Way) -> bool:
    """
    Says whether an object is where it was found.

    Parameters
    ----------

    found : int
      The address of the object it was found by, which is there.

    address : int
      The address of the object looked for, which may be gone.

    way : Union[str, Tuple[str, str]]
      Where it is from there, a key of '__ways__'. Or the part and the ritual
      of the function that gave it, which is asked again, as 'settings' of a
      QWebEnginePage: it is there where that gives the same one (by hand on
      2026-12-24, the ledger's P269).
    """
    if isinstance(way, tuple):
      return Rituals.callFrom(way[0], way[1], found) == address
    partName, ritualName, number = SoughtUgly.__ways__[way]
    return Rituals.callFrom(partName, ritualName, found, address, number)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Each way from the object one is found by: the part of Qt and the ritual,
  #  written by hand, that looks there, and the number it knows the way by.
  #  In the scene graph: a node above another, the nearest or further up, one
  #  among its children, its geometry, one of its materials, and a vertex
  #  inside of a geometry. In a graph: a row among those of a proxy. An item
  #  in its layout or in its scene, of a class of Qt that does not tell of
  #  its end.
  __ways__ = {
      'above': ('QtQuick', 'ritual_cute_scene_is_there', 0),
      'child': ('QtQuick', 'ritual_cute_scene_is_there', 1),
      'geometry': ('QtQuick', 'ritual_cute_scene_is_there', 2),
      'material': ('QtQuick', 'ritual_cute_scene_is_there', 3),
      'vertex': ('QtQuick', 'ritual_cute_scene_is_there', 4),
      'bar row': ('QtDataVisualization', 'ritual_cute_data_row_is_there', 0),
      'surface row': (
          'QtDataVisualization', 'ritual_cute_data_row_is_there', 1),
      'layout item': ('QtWidgets', 'ritual_cute_layout_item_is_there', 0),
      'scene item': ('QtWidgets', 'ritual_cute_scene_item_is_there', 0),
  }

  #  Fallback Variables

  #  Private Variables
  #  The cute object this one was found by, and the way from there; see
  #  'reachThrough'. None for one that is not looked for.
  __reached_through__ = None  # type: Optional[Any]
  __reached_way__ = None  # type: Optional[Way]
  #  The way one was looked for until it was handed to the caller; see
  #  'stopSeeking'.
  __reached_before__ = None  # type: Optional[str]
  #  The cute objects found by this one, weakly, by their addresses.
  __reached_here__ = None  # type: Optional[Any]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getAddress(self) -> int:
    """Gives where the C++ object is, as 'Ugly.getAddress' does. Where the
    look for it says that it is gone, the error says what was looked for."""
    if self.__reached_through__ is not None and self.isGone():
      self._refuseEmptied()
    return Ugly.getAddress(self)

  def isGone(self) -> bool:
    """Says whether the C++ object is gone, by a look for it from the one it
    was found by. The use of one that is gone is ended here."""
    through = self.__reached_through__
    if through is None or self.isEmptied():
      return Ugly.isGone(self)
    other = through.uglySide
    if not other.isGone() and not other.isEmptied():
      if SoughtUgly.isThere(
          other.__cpp_address__, self.__cpp_address__,
          self.__reached_way__):
        return False
    self._endSide(
        'it is no more where the program found it, and Qt does not tell '
        'whether it is still there. Ask for it anew')
    return True

  def isSought(self) -> bool:
    """Says whether the C++ object is looked for before each use."""
    return self.__reached_through__ is not None

  def getThrough(self) -> Optional[Any]:
    """Gives the cute object this one was found by, or None where it is not
    looked for; see 'reachThrough'."""
    return self.__reached_through__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setAddress(self, address: int) -> None:
    """Tells where the C++ object is, as 'Ugly.setAddress' does. One that is
    looked for at the same address stood for an object Qt has removed: its
    use ends."""
    before = Ugly.__by_address__.get(address, None)
    Ugly.setAddress(self, address)
    if isinstance(before, SoughtUgly) and before.isSought():
      if not before.isEmptied():
        before._endSide('Qt has removed it, and another object is there now')

  def reachThrough(self, through: Any, way: Way) -> None:
    """
    Notes the cute object this one was found by, from which it is looked for
    before each use from here on. Does nothing where one was noted before.

    Parameters
    ----------

    through : Any
      The cute object, which is held.

    way : Union[str, Tuple[str, str]]
      Where this one is from there; see 'isThere'.
    """
    if self.isSought():
      return
    #  One found by this one cannot be what this one is looked for from.
    before = through
    while before is not None:
      ugly = before.uglySide
      if ugly is self:
        return
      before = ugly.getThrough() if isinstance(ugly, SoughtUgly) else None
    self.__reached_through__, self.__reached_way__ = through, way
    other = through.uglySide
    if isinstance(other, SoughtUgly):
      if other.__reached_here__ is None:
        other.__reached_here__ = weakref.WeakValueDictionary()
      other.__reached_here__[self.__cpp_address__] = self._liveSide()

  def reachFrom(self, through: Any, way: Way) -> None:
    """Notes the cute object this one was found by, as 'reachThrough' does,
    where nothing else tells of its end: not for one Qt watches, nor for one
    whose destructor tells; see 'Ugly.noteEnd' and 'Ugly.haveTell'."""
    if not (self.isWatched() or self.isOurs() or self.__tells_end__):
      self.reachThrough(through, way)

  def stopSeeking(self, way: str) -> None:
    """Looks for the C++ object no more: Qt has taken it out of where it was
    that way, and handed it to the caller."""
    self.__reached_before__ = way
    self.__reached_through__ = self.__reached_way__ = None

  def settleIn(self, holder: Ugly) -> None:
    """Looks for one that was handed to the caller again, once it was handed
    to another object of Qt, as an item to another layout."""
    side, way = holder._liveSide(), self.__reached_before__
    if side is not None and way is not None:
      self.reachFrom(side, way)

  def endLoan(self, reason: str) -> None:
    """Ends the use of the C++ object, as 'Ugly.endLoan' does, and then that
    of each object that was found by it. This one is ended first: should one
    of the others raise, the rest are found gone at their next use."""
    reached, self.__reached_here__ = self.__reached_here__, None
    Ugly.endLoan(self, reason)
    for side in list((reached or {}).values()):
      if not side.uglySide.isEmptied():
        side._endLoan(
            'the object the program found it by is gone, or was lent for a '
            'call that has ended')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _endSide(self, reason: str) -> None:
    """Ends the use of the cute object, where there is one still, and so of
    this Ugly; see 'CuteMixin._endLoan'."""
    side = self._liveSide()
    if side is None:
      self.endLoan(reason)
    else:
      side._endLoan(reason)
