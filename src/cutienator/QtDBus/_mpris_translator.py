"""MprisTranslator speaks for a media player of the system, as MPRIS."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault
from ._d_bus_translator import DBusTranslator
from ._media_sessions import MediaSessions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

#  The object of every player, its two interfaces, and the path naming
#  the track playing.
PATH = '/org/mpris/MediaPlayer2'
ROOT = 'org.mpris.MediaPlayer2'
PLAYER = 'org.mpris.MediaPlayer2.Player'
TRACK = '/org/cutienator/mpris/track'
NOT_SUPPORTED = 'org.freedesktop.DBus.Error.NotSupported'
#  The properties of the player sent as changed when it changes.
CHANGING = ['PlaybackStatus', 'Metadata', 'Volume', 'CanPlay', 'CanPause',
            'CanGoNext', 'CanGoPrevious', 'CanSeek']


class MprisTranslator(DBusTranslator):
  """
  Speaks for a media player of the system as MPRIS, the standard of
  freedesktop.org every player on Linux offers on D-Bus, where no D-Bus
  runs, as on Windows and macOS: what plays, and play, pause, skip and
  seek. One speaks for each player 'MediaSessions' finds there, by its
  name, as 'org.mpris.MediaPlayer2.Spotify':

    bus = QDBusConnection.sessionBus()
    names = QDBusInterface('org.freedesktop.DBus', '/org/freedesktop/DBus',
                           'org.freedesktop.DBus', bus).ListNames()
    for name in names:
      if name.startswith('org.mpris.MediaPlayer2.'):
        player = QDBusInterface(name, '/org/mpris/MediaPlayer2',
                                'org.mpris.MediaPlayer2.Player', bus)
        print(player.Metadata.get('xesam:title'), player.PlaybackStatus)
        player.PlayPause()

  - 'org.mpris.MediaPlayer2': 'Identity', the program; it cannot be
    raised or quit from here ('CanRaise', 'CanQuit' False).
  - 'org.mpris.MediaPlayer2.Player': 'Play', 'Pause', 'PlayPause',
    'Stop', 'Next', 'Previous', 'Seek', 'SetPosition'; 'Metadata'
    ('xesam:title', 'xesam:artist', 'xesam:album', 'mpris:length',
    'mpris:trackid'), 'PlaybackStatus', 'Position', 'Volume' (set only
    on macOS: Windows lets no program set another's), and what it can
    do. 'OpenUri' raises NotSupported.
  - 'PropertiesChanged' is sent each time the player tells it changed,
    while a function listens.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  __offered_methods__ = {
      'Raise': [(ROOT, [], [])],
      'Quit': [(ROOT, [], [])],
      'Play': [(PLAYER, [], [])],
      'Pause': [(PLAYER, [], [])],
      'PlayPause': [(PLAYER, [], [])],
      'Stop': [(PLAYER, [], [])],
      'Next': [(PLAYER, [], [])],
      'Previous': [(PLAYER, [], [])],
      'Seek': [(PLAYER, ['x'], [])],
      'SetPosition': [(PLAYER, ['o', 'x'], [])],
      'OpenUri': [(PLAYER, ['s'], [])],
  }
  __offered_signals__ = {
      'Seeked': (PLAYER, ['x']),
  }
  __offered_properties__ = {
      'Identity': (ROOT, 's', False),
      'CanQuit': (ROOT, 'b', False),
      'CanRaise': (ROOT, 'b', False),
      'HasTrackList': (ROOT, 'b', False),
      'SupportedUriSchemes': (ROOT, 'as', False),
      'SupportedMimeTypes': (ROOT, 'as', False),
      'PlaybackStatus': (PLAYER, 's', False),
      'Rate': (PLAYER, 'd', False),
      'MinimumRate': (PLAYER, 'd', False),
      'MaximumRate': (PLAYER, 'd', False),
      'Metadata': (PLAYER, 'a{sv}', False),
      'Volume': (PLAYER, 'd', True),
      'Position': (PLAYER, 'x', False),
      'CanGoNext': (PLAYER, 'b', False),
      'CanGoPrevious': (PLAYER, 'b', False),
      'CanPlay': (PLAYER, 'b', False),
      'CanPause': (PLAYER, 'b', False),
      'CanSeek': (PLAYER, 'b', False),
      'CanControl': (PLAYER, 'b', False),
  }

  #  Private Variables
  #  The name of the player; whether its changes are watched.
  __player_name__ = None
  __watching_player__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, name: str) -> None:
    """Speaks for the player of the name on D-Bus."""
    self.__player_name__ = name

  @staticmethod
  def speaksFor(name: str) -> bool:
    """Says whether a player of the name is there to speak for."""
    return MediaSessions.shared().hasPlayer(name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def callMethod(self, member: str, values: List[Any]) -> List[Any]:
    """
    Has the player do what the method of MPRIS asks.

    Raises
    ------

    DBusFault
      The player cannot do it here.
    """
    sessions = MediaSessions.shared()
    if member in ('Play', 'Pause', 'PlayPause', 'Stop', 'Next',
                  'Previous'):
      sessions.control(self.__player_name__, member)
    elif member == 'Seek':
      sessions.control(self.__player_name__, 'Seek', int(values[0]))
    elif member == 'SetPosition':
      sessions.control(self.__player_name__, 'SetPosition',
                       int(values[1]))
    else:
      raise DBusFault(NOT_SUPPORTED, '%r of MPRIS cannot be done for a '
                      'player of this system.' % (member,))
    return []

  def readProperty(self, name: str) -> Any:
    """Gives a property of MPRIS of the player, as the system says it
    now."""
    if name in ('CanQuit', 'CanRaise', 'HasTrackList'):
      return False
    if name in ('SupportedUriSchemes', 'SupportedMimeTypes'):
      return []
    if name in ('Rate', 'MinimumRate', 'MaximumRate'):
      return 1.0
    state = MediaSessions.shared().state(self.__player_name__)
    if name == 'Identity':
      return state['identity']
    if name == 'PlaybackStatus':
      return state['status']
    if name == 'Metadata':
      return self._metadataOf(state)
    if name == 'Volume':
      return 1.0 if state['volume'] is None else float(state['volume'])
    if name == 'Position':
      return int(state['position'])
    if name == 'CanControl':
      return True
    return bool(state[{'CanGoNext': 'canNext',
                       'CanGoPrevious': 'canPrevious',
                       'CanPlay': 'canPlay', 'CanPause': 'canPause',
                       'CanSeek': 'canSeek'}[name]])

  def writeProperty(self, name: str, value: Any) -> None:
    """Sets the volume of the player, where the system lets it."""
    MediaSessions.shared().control(self.__player_name__, 'Volume',
                                   float(value))

  def listenersChanged(self) -> None:
    """Watches the player while a function listens."""
    sessions = MediaSessions.shared()
    if self.hasListeners() and not self.__watching_player__:
      sessions.watch(self.__player_name__, self._onChanged)
      self.__watching_player__ = True
    elif not self.hasListeners() and self.__watching_player__:
      sessions.unwatch(self.__player_name__, self._onChanged)
      self.__watching_player__ = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _metadataOf(state: Dict[str, Any]) -> Dict[str, Any]:
    """Gives the 'Metadata' of MPRIS of the state of a player."""
    from . import QDBusObjectPath
    from ..cute import qint64
    return {'mpris:trackid': QDBusObjectPath(TRACK),
            'mpris:length': qint64(int(state['length'])),
            'xesam:title': state['title'],
            'xesam:artist': [*state['artists']],
            'xesam:album': state['album']}

  def _onChanged(self) -> None:
    """Sends 'PropertiesChanged' as the player tells it changed."""
    try:
      self.emitChanged(PATH, PLAYER, CHANGING)
    except DBusFault:
      #  The player went between telling and being asked: on D-Bus it
      #  would leave the bus, and send nothing either.
      return
