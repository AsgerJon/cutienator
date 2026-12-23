"""
EndMark is a moment, from which on the ends of objects are remembered.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23 (the ledger's P227); see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import itertools
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional


class EndMark:
  """
  Some things of Qt hold the bare address of an object that is no QObject:
  the list 'scene.items()' gives, the arguments of a signal on their way from
  one slot to the next, a QVariant 'itemChange' is handed. The object may end
  meanwhile, and C++ may make another one at the very address, so the address
  does not tell. Who takes such addresses makes a mark at that moment and
  holds it, and asks it later:

    mark = EndMark()
    ...
    mark.isGone(address)    #  Whether one ended there since.

  'Ugly.noteEnd' tells of each end. What is remembered of them is let go of
  with the last mark. An object that does not tell of its end is not known to
  have ended; see 'Ugly.haveTell'.

  Written by hand on 2026-12-23 (the ledger's P227).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The numbers of the marks and of the ends, in one row.
  __next_numbers__ = itertools.count(1)
  #  The marks that are held, by their numbers, and the number of the last
  #  end at each address since the first of them.
  __held_marks__ = dict()  # type: Dict[int, None]
  __last_ends__ = dict()  # type: Dict[int, int]
  #  The number of the last end of all.
  __newest_end__ = 0  # type: int

  #  Private Variables
  __own_number__ = 0  # type: int

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Makes a mark of now."""
    self.__own_number__ = next(EndMark.__next_numbers__)
    EndMark.__held_marks__[self.__own_number__] = None

  def __del__(self) -> None:
    """Forgets every end where this was the last mark."""
    held = EndMark.__held_marks__
    held.pop(self.__own_number__, None)
    if not held:
      EndMark.__last_ends__.clear()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def noteEnd(cls, address: int) -> None:
    """Notes that the object at an address has ended."""
    if cls.__held_marks__:
      number = next(cls.__next_numbers__)
      cls.__last_ends__[address] = number
      cls.__newest_end__ = number

  def isGone(self, address: Optional[int]) -> bool:
    """Says whether the object that was at an address as this mark was made
    has ended since."""
    return EndMark.__last_ends__.get(address, 0) > self.__own_number__

  def isAnyGone(self) -> bool:
    """Says whether any object at all has ended since."""
    return EndMark.__newest_end__ > self.__own_number__
