"""ScreenSaverTranslator speaks for 'org.freedesktop.ScreenSaver'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._d_bus_translator import DBusTranslator
from ._inhibitions import Inhibitions
from ._session_events import SessionEvents

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The service, its object and interface.
SERVICE = 'org.freedesktop.ScreenSaver'
PATH = '/org/freedesktop/ScreenSaver'


class ScreenSaverTranslator(DBusTranslator):
  """
  Speaks for 'org.freedesktop.ScreenSaver', the screen lock of the
  desktop on Linux, on the session bus, where no D-Bus runs, as on
  Windows and macOS: its signal comes of the system's own events; see
  'SessionEvents'.

    bus = QDBusConnection.sessionBus()
    bus.connect('org.freedesktop.ScreenSaver',
                '/org/freedesktop/ScreenSaver',
                'org.freedesktop.ScreenSaver', 'ActiveChanged',
                lambda locked: print('locked' if locked else 'unlocked'))

  - 'ActiveChanged(b)': True as the screen locks, False as it unlocks.
  - 'GetActive() b': whether it is locked, as last told; False until the
    first lock while the program runs, as the systems do not say it
    before.
  - 'Lock()': locks the screen.
  - 'Inhibit(s application, s reason) u': keeps the screen saver, the
    screen going dark and the computer going to sleep away, as a player
    of video asks, until 'UnInhibit(u)' with the number given; see
    'Inhibitions'.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __offered_methods__ = {
      'GetActive': [(SERVICE, [], ['b'])],
      'Lock': [(SERVICE, [], [])],
      'Inhibit': [(SERVICE, ['s', 's'], ['u'])],
      'UnInhibit': [(SERVICE, ['u'], [])],
  }
  __offered_signals__ = {
      'ActiveChanged': (SERVICE, ['b']),
  }

  #  Private Variables
  #  Whether it listens to the events of the system.
  __listening_events__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """Says whether the screen is locked, or locks it."""
    if member == 'GetActive':
      self._listenEvents()
      return [SessionEvents.shared().isLocked()]
    if member == 'Lock':
      SessionEvents.lockScreen()
      return []
    if member == 'Inhibit':
      return [Inhibitions.shared().inhibit('idle', values[0], values[1])]
    if member == 'UnInhibit':
      Inhibitions.shared().release(int(values[0]))
      return []
    return DBusTranslator.callMethod(self, member, values)

  def listenersChanged(self) -> None:
    """Listens to the events of the system once a function listens."""
    if self.hasListeners():
      self._listenEvents()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _listenEvents(self) -> None:
    """Listens to the events of the system, once."""
    if not self.__listening_events__:
      SessionEvents.shared().listen(self._onEvent)
      self.__listening_events__ = True

  def _onEvent(self, kind: str, value: bool) -> None:
    """Sends 'ActiveChanged' as the screen locks or unlocks."""
    if kind == 'lock':
      self.emitSignal(PATH, SERVICE, 'ActiveChanged', [value])
