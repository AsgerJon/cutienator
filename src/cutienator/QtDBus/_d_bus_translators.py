"""DBusTranslators speak for the system's services where no D-Bus runs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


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
  - 'org.freedesktop.login1' (on the system bus): going to sleep,
    waking and shutting down; see 'LoginTranslator'.
  - 'org.freedesktop.ScreenSaver': the screen locking, and keeping the
    screen saver away; see 'ScreenSaverTranslator'.
  - 'org.freedesktop.PowerManagement': keeping the computer from
    sleeping; see 'PowerManagementTranslator' and 'Inhibitions'.
  - 'org.mpris.MediaPlayer2.*': each media player of the system; see
    'MprisTranslator'. Only a player there is spoken for: a name no
    player of the system has is left to the carrier, for a player
    another program of cutienator runs.
  - 'org.freedesktop.DBus': the bus itself, listing the names here; see
    'BusTranslator'.

  A player a program of cutienator puts on the carrier, at
  '/org/mpris/MediaPlayer2', is shown by the system as playing, through
  'NowPlayingPublisher'; see 'publish'.

  A program speaks for another service by a translator of its own, a
  'DBusTranslator' registered by the name of the service; on Linux the
  real service answers, and the code of the program is the same:

    from cutienator.QtDBus import DBusTranslator, DBusTranslators

    UPOWER = 'org.freedesktop.UPower.Device'

    class BatteryTranslator(DBusTranslator):
      __offered_properties__ = {'Percentage': (UPOWER, 'd', False)}
      __offered_signals__ = {}
      __offered_methods__ = {}

      def readProperty(self, name):
        return 87.0  # asked of the system, as through ctypes

    DBusTranslators.register('org.freedesktop.UPower',
                             BatteryTranslator())

  - '__offered_methods__', '__offered_signals__' and
    '__offered_properties__' say what the service offers, each member
    with its interface and signatures, as 'DBusTranslator' tells.
  - 'callMethod' answers the methods, 'readProperty' and
    'writeProperty' the properties; 'emitSignal' and 'emitChanged'
    send signals to the functions 'QDBusConnection.connect' listened
    with; 'listenersChanged' says when to start watching the system.
  - The system's own libraries are brought in by 'NativeLibrary', and
    what they tell in threads of their own is brought to Qt's thread by
    'MainThread' ('cutienator.native').
  - Registering is by the exact name of the service.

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
      'org.freedesktop.login1': (
          '._login_translator', 'LoginTranslator'),
      'org.freedesktop.ScreenSaver': (
          '._screen_saver_translator', 'ScreenSaverTranslator'),
      'org.freedesktop.DBus': ('._bus_translator', 'BusTranslator'),
      'org.freedesktop.PowerManagement': (
          '._power_management_translator', 'PowerManagementTranslator'),
  }  # type: Dict[str, Tuple[str, str]]
  #  The start of the names of the media players, each spoken for by a
  #  translator of its own while the player is there.
  __mpris_start__ = 'org.mpris.MediaPlayer2.'
  #  The services of the system spoken for on Windows and macOS, as the
  #  bus lists them.
  __system_services__ = ('org.freedesktop.Notifications',
                         'org.freedesktop.login1',
                         'org.freedesktop.ScreenSaver',
                         'org.freedesktop.PowerManagement')
  __made_translators__ = dict()  # type: Dict[str, Any]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASS METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def find(cls, service: str) -> Optional[Any]:
    """Gives the translator of a service, made at the first ask; None
    for a service none speaks for."""
    if service.startswith(cls.__mpris_start__):
      return cls._findPlayer(service)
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
  def _findPlayer(cls, service: str) -> Optional[Any]:
    """Gives the translator of a media player of the system, while it
    is there; None else, as for a player on the carrier."""
    from ._mpris_translator import MprisTranslator
    made = cls.__made_translators__.get(service, None)
    if made is not None and not isinstance(made, MprisTranslator):
      return made
    if not MprisTranslator.speaksFor(service):
      return None
    if made is None:
      made = cls.__made_translators__[service] = MprisTranslator(service)
    return made

  @classmethod
  def namesHere(cls) -> List[str]:
    """Gives the names the translators speak for on this system: its
    services, on Windows and macOS, and each media player there."""
    import sys
    from ._media_sessions import MediaSessions
    names = []  # type: List[str]
    if sys.platform in ('win32', 'darwin'):
      names.extend(cls.__system_services__)
    names.extend(sorted(MediaSessions.shared().players()))
    return names

  @classmethod
  def publish(cls, path: str, interface: str, offer: Dict[str, Any],
              ) -> None:
    """Has the system show a player a program of cutienator put on the
    carrier: the object offering 'org.mpris.MediaPlayer2.Player' at
    '/org/mpris/MediaPlayer2'; see 'NowPlayingPublisher'."""
    if path != '/org/mpris/MediaPlayer2' or interface != (
        'org.mpris.MediaPlayer2.Player'):
      return
    from ._now_playing_publisher import NowPlayingPublisher
    NowPlayingPublisher.shared().attach(offer['target'])

  @classmethod
  def unpublish(cls, path: str) -> None:
    """Stops showing the player at the path, if any."""
    if path != '/org/mpris/MediaPlayer2':
      return
    from ._now_playing_publisher import NowPlayingPublisher
    NowPlayingPublisher.shared().detach()

  @classmethod
  def register(cls, service: str, translator: Any) -> None:
    """Has a translator speak for a service, in the place of the one
    cutienator has, if any."""
    cls.__made_translators__[service] = translator
