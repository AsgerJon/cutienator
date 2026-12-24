"""
AccessibleUgly is the Ugly of what stands for an object to a screen reader:
Qt is asked by its number whether it is there before each use.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
#  P269); see bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from typing import TYPE_CHECKING

from . import Rituals, SoughtUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class AccessibleUgly(SoughtUgly):
  """
  Stands for one C++ QAccessibleInterface, as
  'QAccessible.queryAccessibleInterface(button)' gives one. Qt makes it,
  gives it a number and removes it as the button goes, and tells nobody: the
  next question to it read freed memory.

  So the number is noted, and before each use Qt is asked whether it has the
  same object under it still ('QAccessible::accessibleInterface'). Where not,
  every use raises 'RuntimeError'. One a class of the program made tells of
  its end itself.

  Written by hand on 2026-12-24 (the ledger's P269).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The rituals giving the number of one, and the one of a number.
  __number_ritual__ = (
      'ritual_ZN11QAccessible8uniqueIdEP20QAccessibleInterface')
  __find_ritual__ = 'ritual_ZN11QAccessible19accessibleInterfaceEj'

  #  Private Variables
  #  The number Qt has it under. None for one of the program.
  __accessible_number__ = None  # type: Optional[int]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getAddress(self) -> int:
    """Gives where the C++ object is, as 'Ugly.getAddress' does, after a look
    whether it is there."""
    if self.__accessible_number__ is not None and self.isGone():
      self._refuseEmptied()
    return SoughtUgly.getAddress(self)

  def isGone(self) -> bool:
    """Says whether Qt has the C++ object no more. The use of one that is
    gone is ended here."""
    number = self.__accessible_number__
    if number is None or self.isEmptied():
      return SoughtUgly.isGone(self)
    if Rituals.callFrom(
        'QtGui', self.__find_ritual__, number) == self.__cpp_address__:
      return False
    self._endSide('Qt has removed it with the object it speaks for')
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def noteNumber(self) -> None:
    """Notes the number Qt has the C++ object under, once, as Qt hands it
    out: not for one of a class of the program."""
    if self.__accessible_number__ is None and not (
        self.isOurs() or self.__tells_end__ or self.isEmptied()):
      self.__accessible_number__ = Rituals.callFrom(
          'QtGui', self.__number_ritual__, self.__cpp_address__) or None
