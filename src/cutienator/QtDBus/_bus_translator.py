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
NO_OWNER = 'org.freedesktop.DBus.Error.NameHasNoOwner'


class BusTranslator(DBusTranslator):
  """
  Speaks for the bus itself, 'org.freedesktop.DBus', where no D-Bus
  runs, as on Windows and macOS, for what a program asks it to find the
  services there are: 'ListNames', 'NameHasOwner', 'GetNameOwner'. The
  names are those the translators speak for here: the services of the
  system cutienator knows, as 'org.freedesktop.ScreenSaver', and each
  media player, as 'org.mpris.MediaPlayer2.Spotify'; see
  'DBusTranslators.namesHere'. The services other programs of
  cutienator run on the carrier are not listed: the carrier has no bus
  that knows them all.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    from ._d_bus_translators import DBusTranslators
    names = [SERVICE, *DBusTranslators.namesHere()]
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
