"""PowerManagementTranslator speaks for keeping the computer awake."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._d_bus_translator import DBusTranslator
from ._inhibitions import Inhibitions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Set

#  The service, its object and interface.
SERVICE = 'org.freedesktop.PowerManagement'
PATH = '/org/freedesktop/PowerManagement/Inhibit'
INHIBIT = 'org.freedesktop.PowerManagement.Inhibit'


class PowerManagementTranslator(DBusTranslator):
  """
  Speaks for 'org.freedesktop.PowerManagement', keeping the computer
  from going to sleep on Linux, where no D-Bus runs, as on Windows and
  macOS; see 'Inhibitions':

    power = QDBusInterface('org.freedesktop.PowerManagement',
                           '/org/freedesktop/PowerManagement/Inhibit',
                           'org.freedesktop.PowerManagement.Inhibit')
    number = power.Inhibit('myplayer', 'Playing a film')
    ...
    power.UnInhibit(number)

  - 'Inhibit(s application, s reason) u', 'UnInhibit(u)'.
  - 'HasInhibit() b': whether anything keeps it awake.
  - 'HasInhibitChanged(b)' as that changes, while a function listens.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __offered_methods__ = {
      'Inhibit': [(INHIBIT, ['s', 's'], ['u'])],
      'UnInhibit': [(INHIBIT, ['u'], [])],
      'HasInhibit': [(INHIBIT, [], ['b'])],
  }
  __offered_signals__ = {
      'HasInhibitChanged': (INHIBIT, ['b']),
  }

  #  Private Variables
  #  Whether it listens to what is held, and whether anything was held
  #  as last told.
  __listening_held__ = False
  __was_held__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """Keeps the computer awake, gives it back, or says whether it is
    kept."""
    inhibitions = Inhibitions.shared()
    if member == 'Inhibit':
      return [inhibitions.inhibit('sleep', values[0], values[1])]
    if member == 'UnInhibit':
      inhibitions.release(int(values[0]))
      return []
    if member == 'HasInhibit':
      return [bool(inhibitions.kindsHeld())]
    return DBusTranslator.callMethod(self, member, values)

  def listenersChanged(self) -> None:
    """Listens to what is held once a function listens."""
    if self.hasListeners() and not self.__listening_held__:
      self.__was_held__ = bool(Inhibitions.shared().kindsHeld())
      Inhibitions.shared().listen(self._onHeld)
      self.__listening_held__ = True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _onHeld(self, kinds: Set[str]) -> None:
    """Sends 'HasInhibitChanged' as anything comes to be held, or
    nothing more."""
    held = bool(kinds)
    if held != self.__was_held__:
      self.__was_held__ = held
      self.emitSignal(PATH, INHIBIT, 'HasInhibitChanged', [held])
