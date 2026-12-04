"""BusTranslator speaks for the bus itself, 'org.freedesktop.DBus'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault
from ._d_bus_translator import DBusTranslator

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The service and interface of the bus, and the error of a name no
#  program has.
SERVICE = 'org.freedesktop.DBus'
PATH = '/org/freedesktop/DBus'
NO_OWNER = 'org.freedesktop.DBus.Error.NameHasNoOwner'


class BusTranslator(DBusTranslator):
  """
  Speaks for the bus itself, 'org.freedesktop.DBus', where no D-Bus
  runs, as on Windows and macOS, for what a program asks it to find the
  services there are: 'ListNames', 'NameHasOwner', 'GetNameOwner', and
  the signal 'NameOwnerChanged' as names come and go, while a function
  listens. The names are those 'DBusNames' finds: the services of the
  system the translators speak for, as 'org.freedesktop.ScreenSaver'
  and each media player, and those the programs of cutienator of this
  user run on the carrier. The owner of a name is the name itself.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __offered_signals__ = {
      'NameOwnerChanged': (SERVICE, ['s', 's', 's']),
  }
  __offered_methods__ = {
      'ListNames': [(SERVICE, [], ['as'])],
      'ListActivatableNames': [(SERVICE, [], ['as'])],
      'NameHasOwner': [(SERVICE, ['s'], ['b'])],
      'GetNameOwner': [(SERVICE, ['s'], ['s'])],
  }

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """
    Answers what the bus is asked.

    Raises
    ------

    DBusFault
      'GetNameOwner' of a name not here.
    """
    from ._d_bus_names import DBusNames
    names = [SERVICE, *DBusNames.shared().names()]
    if member == 'ListNames':
      return [names]
    if member == 'ListActivatableNames':
      return [[]]
    if member == 'NameHasOwner':
      return [values[0] in names]
    if values[0] not in names:
      raise DBusFault(NO_OWNER, 'No program has the name %r here.' % (
          values[0],))
    return [values[0]]

  def listenersChanged(self) -> None:
    """Listens to the names coming and going while a function listens
    for 'NameOwnerChanged'."""
    from ._d_bus_names import DBusNames
    if self.hasListeners():
      DBusNames.shared().listen(self._onName)
    else:
      DBusNames.shared().unlisten(self._onName)

  def _onName(self, name: str, before: str, now: str) -> None:
    """Sends 'NameOwnerChanged' of a name that came or went."""
    self.emitSignal(PATH, SERVICE, 'NameOwnerChanged', [name, before, now])
