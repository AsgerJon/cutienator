"""LoginTranslator speaks for 'org.freedesktop.login1': sleep, power."""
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
SERVICE = 'org.freedesktop.login1'
PATH = '/org/freedesktop/login1'
MANAGER = 'org.freedesktop.login1.Manager'


class LoginTranslator(DBusTranslator):
  """
  Speaks for 'org.freedesktop.login1', the manager of the sessions of
  systemd on Linux, on the system bus, where no D-Bus runs, as on
  Windows and macOS: its signals of sleep and power off come of the
  system's own events; see 'SessionEvents'.

    bus = QDBusConnection.systemBus()
    bus.connect('org.freedesktop.login1', '/org/freedesktop/login1',
                'org.freedesktop.login1.Manager', 'PrepareForSleep',
                lambda going: print('sleeping' if going else 'awake'))

  - 'PrepareForSleep(b)': True as the computer goes to sleep, False as
    it wakes.
  - 'PrepareForShutdown(b)': True as it shuts down.
  - 'LockSessions()': locks the screen.
  - 'Inhibit(s what, s who, s why, s mode) h': keeps the computer from
    sleeping ('sleep' in 'what', its kinds parted by ':'), and its
    screen from going dark ('idle'), until the file whose number it
    gives is closed ('os.close'): where no D-Bus runs, the number of a
    file of this program, as no other program holds it. 'shutdown' and
    the other kinds keep nothing here; see 'Inhibitions'.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __offered_methods__ = {
      'LockSessions': [(MANAGER, [], [])],
      'Inhibit': [(MANAGER, ['s', 's', 's', 's'], ['h'])],
  }
  __offered_signals__ = {
      'PrepareForSleep': (MANAGER, ['b']),
      'PrepareForShutdown': (MANAGER, ['b']),
  }

  #  Private Variables
  #  Whether it listens to the events of the system.
  __listening_events__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """Locks the screen, for 'LockSessions'."""
    if member == 'LockSessions':
      SessionEvents.lockScreen()
      return []
    if member == 'Inhibit':
      kinds = values[0].split(':')
      kind = 'idle' if 'idle' in kinds else 'sleep'
      return [Inhibitions.shared().releaseOnClose(kind, values[1],
                                                  values[2])]
    return DBusTranslator.callMethod(self, member, values)

  def listenersChanged(self) -> None:
    """Listens to the events of the system once a function listens."""
    if self.hasListeners() and not self.__listening_events__:
      SessionEvents.shared().listen(self._onEvent)
      self.__listening_events__ = True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _onEvent(self, kind: str, value: bool) -> None:
    """Sends the signal of an event of the system."""
    if kind == 'sleep':
      self.emitSignal(PATH, MANAGER, 'PrepareForSleep', [value])
    elif kind == 'shutdown':
      self.emitSignal(PATH, MANAGER, 'PrepareForShutdown', [value])
