"""DBusTranslators speak for the system's services where no D-Bus runs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple


class DBusTranslators:
  """
  Speak for the services of the desktop that D-Bus offers on Linux,
  where no D-Bus runs, as on Windows and macOS: a QDBusInterface of
  such a service, on a connection that is not connected, calls the
  translator of the service, which does what the service does with the
  system's own means. The code of the program is the same on every
  system:

    notes = QDBusInterface('org.freedesktop.Notifications',
                           '/org/freedesktop/Notifications',
                           'org.freedesktop.Notifications')
    notes.Notify('app', 0, '', 'Hello', 'From cutienator', [], {}, 5000)

  A translator gives what the service offers, as 'describe', and does
  its calls, as 'call'; see 'NotificationsTranslator'.

  The services spoken for:

  - 'org.freedesktop.Notifications': a notification of the system, a
    toast on Windows, a notification of Notification Center on macOS.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The translator of each service: the module and class it is made
  #  of, made at the first use; and those made.
  __known_translators__ = {
      'org.freedesktop.Notifications': (
          '._notifications_translator', 'NotificationsTranslator'),
  }  # type: Dict[str, Tuple[str, str]]
  __made_translators__ = dict()  # type: Dict[str, Any]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def find(cls, service: str) -> Optional[Any]:
    """Gives the translator of a service, made at the first ask; None
    for a service none speaks for."""
    made = cls.__made_translators__.get(service, None)
    if made is not None:
      return made
    known = cls.__known_translators__.get(service, None)
    if known is None:
      return None
    module = importlib.import_module(known[0], __package__)
    made = cls.__made_translators__[service] = getattr(module, known[1])()
    return made

  @classmethod
  def register(cls, service: str, translator: Any) -> None:
    """Has a translator speak for a service, in the place of the one
    cutienator has, if any."""
    cls.__made_translators__[service] = translator
