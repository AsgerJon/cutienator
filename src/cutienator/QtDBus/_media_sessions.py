"""MediaSessions reads and controls the media players of the system."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import subprocess
import sys
import time
from typing import TYPE_CHECKING

from ._d_bus_fault import DBusFault

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

#  The start of the name of an MPRIS player on D-Bus.
MPRIS = 'org.mpris.MediaPlayer2.'
#  The errors of D-Bus it answers with.
NOT_SUPPORTED = 'org.freedesktop.DBus.Error.NotSupported'
FAILED = 'org.freedesktop.DBus.Error.Failed'
#  How long the list of players is kept before it is asked again, in
#  seconds, and how often a watched player of macOS is asked, in
#  milliseconds.
PLAYERS_KEPT = 1.0
MAC_POLL = 2000
#  The players of macOS: the application, its name on D-Bus, and the
#  seconds of one unit of its 'duration' (Spotify counts milliseconds).
MAC_APPS = (('Music', 'Music', 1.0), ('Spotify', 'spotify', 0.001))
#  The methods of a media session of Windows doing each action.
WINDOWS_ACTIONS = {
    'Play': 'try_play_async', 'Pause': 'try_pause_async',
    'PlayPause': 'try_toggle_play_pause_async', 'Stop': 'try_stop_async',
    'Next': 'try_skip_next_async', 'Previous': 'try_skip_previous_async',
}
#  What AppleScript tells each player to do for each action.
MAC_ACTIONS = {
    'Play': 'play', 'Pause': 'pause', 'PlayPause': 'playpause',
    'Stop': 'stop', 'Next': 'next track', 'Previous': 'previous track',
}


class MediaSessions:
  """
  The media players of the system, where no D-Bus runs, as MPRIS shows
  them on Linux; 'MprisTranslator' speaks for each through it. A player
  is named as on D-Bus, 'org.mpris.MediaPlayer2.' and its own name.

  - Windows: the media sessions Windows shows in its own controls, of
    every program playing ('GlobalSystemMediaTransportControlsSession',
    through PyWinRT's 'winrt-Windows.Media.Control', installed by
    'cutienator[native]'). Its name is that of the program, as
    'org.mpris.MediaPlayer2.Spotify'.
  - macOS: Music and Spotify, while running, through AppleScript
    ('osascript'), as macOS lets no program read what another plays by
    any public means. macOS asks the user once to let the program
    control each.
  - Elsewhere, as on Linux with no D-Bus running: no player.

  The state of a player is a dict: 'identity', 'status' ('Playing',
  'Paused' or 'Stopped'), 'title', 'artists', 'album', 'length' and
  'position' in microseconds, 'volume' (0 to 1, or None where the
  system does not say it), and 'canPlay', 'canPause', 'canNext',
  'canPrevious', 'canSeek'. 'control' does an action: 'Play', 'Pause',
  'PlayPause', 'Stop', 'Next', 'Previous', 'Seek' by microseconds,
  'SetPosition' to microseconds, 'Volume' to 0 to 1.

  'setBackend' puts an object with 'players', 'state' and 'control' in
  the place of the system, as tests do; 'announceChanged' tells those
  watching a player that it changed.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The one of the program.
  __shared_sessions__ = None

  #  Private Variables
  #  The backend in the place of the system's, or None; the players, by
  #  name, and when they were asked; the functions watching each player,
  #  by name; what keeps the watching alive; the manager of the sessions
  #  of Windows.
  __sessions_backend__ = None
  __known_players__ = None
  __players_asked__ = 0.0
  __player_watchers__ = None
  __watch_tokens__ = None
  __windows_manager__ = None
  __poll_timer__ = None
  __polled_states__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """The players of the system, none asked yet; see 'shared'."""
    self.__known_players__ = {}
    self.__player_watchers__ = {}
    self.__watch_tokens__ = {}
    self.__polled_states__ = {}

  @classmethod
  def shared(cls) -> MediaSessions:
    """Gives the players of the program, made at the first ask."""
    if cls.__shared_sessions__ is None:
      cls.__shared_sessions__ = cls()
    return cls.__shared_sessions__

  def setBackend(self, backend: Any) -> None:
    """Puts an object with 'players()', 'state(handle)' and
    'control(handle, action, *values)' in the place of the system's;
    None puts the system's back."""
    self.__sessions_backend__ = backend
    self.__known_players__ = {}
    self.__players_asked__ = 0.0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def busNameOf(program: str) -> str:
    """Gives the name on D-Bus of the player of a program, as
    'org.mpris.MediaPlayer2.Spotify' of 'Spotify.exe': what D-Bus
    allows of its name, before '!' or '.exe'."""
    name = re.split(r'!|\.exe$', program, flags=re.I)[0]
    name = re.sub(r'[^A-Za-z0-9_]', '_', name) or 'player'
    if name[0].isdigit():
      name = '_' + name
    return MPRIS + name

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def players(self) -> Dict[str, Any]:
    """Gives the players there are, each by its name on D-Bus, with what
    stands for it; asked again after a second."""
    if time.monotonic() - self.__players_asked__ > PLAYERS_KEPT:
      backend = self.__sessions_backend__
      if backend is not None:
        found = dict(backend.players())
      elif sys.platform == 'win32':
        found = self._playersWindows()
      elif sys.platform == 'darwin':
        found = self._playersMac()
      else:
        found = {}
      self.__known_players__ = found
      self.__players_asked__ = time.monotonic()
    return dict(self.__known_players__)

  def hasPlayer(self, name: str) -> bool:
    """Says whether a player of the name is there."""
    return name in self.players()

  def state(self, name: str) -> Dict[str, Any]:
    """
    Gives the state of a player; see the class.

    Raises
    ------

    DBusFault
      No player of the name is there.
    """
    handle = self._handleOf(name)
    backend = self.__sessions_backend__
    if backend is not None:
      return dict(backend.state(handle))
    if sys.platform == 'win32':
      return self._stateWindows(handle)
    return self._stateMac(handle)

  def control(self, name: str, action: str, *values: Any) -> None:
    """
    Has a player do an action; see the class.

    Raises
    ------

    DBusFault
      No player of the name is there, or it cannot do that.
    """
    handle = self._handleOf(name)
    backend = self.__sessions_backend__
    if backend is not None:
      backend.control(handle, action, *values)
    elif sys.platform == 'win32':
      self._controlWindows(handle, action, *values)
    else:
      self._controlMac(handle, action, *values)
    self.announceChanged(name)

  def watch(self, name: str, watcher: Callable) -> None:
    """Calls the function, in the thread of Qt's loop, each time the
    player changes: on Windows as it tells, on macOS as asked every two
    seconds."""
    watchers = self.__player_watchers__.setdefault(name, [])
    if watcher in watchers:
      return
    watchers.append(watcher)
    if len(watchers) == 1 and self.__sessions_backend__ is None:
      if sys.platform == 'win32':
        self._watchWindows(name)
      elif sys.platform == 'darwin':
        self._watchMac()

  def unwatch(self, name: str, watcher: Callable) -> None:
    """Stops calling the function for the player."""
    watchers = self.__player_watchers__.get(name, [])
    if watcher in watchers:
      watchers.remove(watcher)
    if not watchers:
      self.__player_watchers__.pop(name, None)
      tokens = self.__watch_tokens__.pop(name, None)
      if tokens is not None:
        session, held = tokens
        for remove, token in held:
          getattr(session, remove)(token)

  def announceChanged(self, name: str) -> None:
    """Tells each function watching a player that it changed."""
    for watcher in [*self.__player_watchers__.get(name, [])]:
      watcher()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _handleOf(self, name: str) -> Any:
    """
    Gives what stands for a player.

    Raises
    ------

    DBusFault
      No player of the name is there.
    """
    players = self.players()
    if name not in players:
      self.__players_asked__ = 0.0
      players = self.players()
    if name not in players:
      raise DBusFault('org.freedesktop.DBus.Error.ServiceUnknown',
                      'No player %r is there.' % (name,))
    return players[name]

  @staticmethod
  def _microseconds(span: Any) -> int:
    """Gives a span of time of Windows, a timedelta, in microseconds."""
    if span is None:
      return 0
    if hasattr(span, 'total_seconds'):
      return int(round(span.total_seconds() * 1000000))
    return int(span) // 10

  def _windowsManager(self) -> Any:
    """Gives the manager of the media sessions of Windows, asked at the
    first use."""
    from ..native import NativeLibrary, NativeTasks
    if self.__windows_manager__ is None:
      control = NativeLibrary.load(
          'winrt.windows.media.control', 'winrt-Windows.Media.Control',
          'the media players of Windows')
      manager = control.GlobalSystemMediaTransportControlsSessionManager
      self.__windows_manager__ = NativeTasks.wait(manager.request_async(),
                                                  10)
    return self.__windows_manager__

  def _playersWindows(self) -> Dict[str, Any]:
    """Gives the media sessions of Windows, by name."""
    found = {}
    for session in self._windowsManager().get_sessions():
      found[self.busNameOf(session.source_app_user_model_id)] = session
    return found

  def _stateWindows(self, session: Any) -> Dict[str, Any]:
    """Gives the state of a media session of Windows."""
    from ..native import NativeTasks
    media = NativeTasks.wait(session.try_get_media_properties_async(), 10)
    info = session.get_playback_info()
    timeline = session.get_timeline_properties()
    status = int(getattr(info.playback_status, 'value',
                         info.playback_status))
    controls = info.controls
    length = self._microseconds(timeline.end_time) - self._microseconds(
        timeline.start_time)
    return dict(
        identity=session.source_app_user_model_id,
        status={4: 'Playing', 5: 'Paused'}.get(status, 'Stopped'),
        title=media.title or '', album=media.album_title or '',
        artists=[media.artist] if media.artist else [],
        length=max(length, 0),
        position=self._microseconds(timeline.position), volume=None,
        canPlay=bool(controls.is_play_enabled),
        canPause=bool(controls.is_pause_enabled),
        canNext=bool(controls.is_next_enabled),
        canPrevious=bool(controls.is_previous_enabled),
        canSeek=bool(controls.is_playback_position_enabled))

  def _controlWindows(self, session: Any, action: str,
                      *values: Any) -> None:
    """
    Has a media session of Windows do an action.

    Raises
    ------

    DBusFault
      Windows lets no program set the volume of another, or the session
      refused.
    """
    from ..native import NativeTasks
    if action in WINDOWS_ACTIONS:
      done = NativeTasks.wait(getattr(session, WINDOWS_ACTIONS[action])(),
                              10)
    elif action in ('Seek', 'SetPosition'):
      position = values[0]
      if action == 'Seek':
        position += self._stateWindows(session)['position']
      done = NativeTasks.wait(
          session.try_change_playback_position_async(max(position, 0) * 10),
          10)
    else:
      raise DBusFault(NOT_SUPPORTED, 'A media session of Windows cannot '
                      'do %r.' % (action,))
    if not done:
      raise DBusFault(FAILED, 'The media session refused %r.' % (action,))

  def _watchWindows(self, name: str) -> None:
    """Watches a media session of Windows: each event it tells is
    queued to the thread of Qt's loop."""
    from ..native import MainThread
    session = self._handleOf(name)

    def changed(*_: Any) -> None:
      MainThread.call(self.announceChanged, name)

    held = []
    for event in ('media_properties_changed', 'playback_info_changed',
                  'timeline_properties_changed'):
      token = getattr(session, 'add_' + event)(changed)
      held.append(('remove_' + event, token))
    self.__watch_tokens__[name] = (session, held)

  @staticmethod
  def _osascript(script: str) -> str:
    """
    Runs AppleScript and gives what it gave.

    Raises
    ------

    DBusFault
      The script failed, as when the user did not let the program
      control the player.
    """
    done = subprocess.run(('osascript', '-e', script),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          universal_newlines=True, timeout=10)
    if done.returncode:
      raise DBusFault(FAILED, 'osascript: %s' % done.stderr.strip())
    return done.stdout.strip()

  def _playersMac(self) -> Dict[str, Any]:
    """Gives the players of macOS running, by name."""
    found = {}
    for app, bus, unit in MAC_APPS:
      if self._osascript('application "%s" is running' % app) == 'true':
        found[MPRIS + bus] = (app, unit)
    return found

  def _stateMac(self, handle: Any) -> Dict[str, Any]:
    """Gives the state of a player of macOS."""
    app, unit = handle
    script = '''tell application "%s"
      set s to player state as string
      set v to sound volume
      if s is "stopped" then return s & tab & v
      set t to current track
      return s & tab & v & tab & (name of t) & tab & (artist of t) & tab ¬
        & (album of t) & tab & (duration of t) & tab & player position
    end tell''' % app
    parts = self._osascript(script).split('\t')

    def number(text: str) -> float:
      try:
        return float(text.replace(',', '.'))
      except ValueError:
        return 0.0

    status = {'playing': 'Playing', 'paused': 'Paused'}.get(parts[0],
                                                            'Stopped')
    state = dict(identity=app, status=status, title='', artists=[],
                 album='', length=0, position=0,
                 volume=number(parts[1]) / 100 if len(parts) > 1 else None,
                 canPlay=True, canPause=True, canNext=True,
                 canPrevious=True, canSeek=True)
    if len(parts) >= 7:
      state.update(title=parts[2], album=parts[4],
                   artists=[parts[3]] if parts[3] else [],
                   length=int(number(parts[5]) * unit * 1000000),
                   position=int(number(parts[6]) * 1000000))
    return state

  def _controlMac(self, handle: Any, action: str, *values: Any) -> None:
    """
    Has a player of macOS do an action.

    Raises
    ------

    DBusFault
      The player cannot do it, or AppleScript failed.
    """
    app, _ = handle
    if action == 'Stop' and app == 'Spotify':
      action = 'Pause'
    if action in MAC_ACTIONS:
      command = MAC_ACTIONS[action]
    elif action in ('Seek', 'SetPosition'):
      position = values[0]
      if action == 'Seek':
        position += self._stateMac(handle)['position']
      command = 'set player position to %s' % (max(position, 0) / 1e6)
    elif action == 'Volume':
      command = 'set sound volume to %d' % round(
          min(max(values[0], 0.0), 1.0) * 100)
    else:
      raise DBusFault(NOT_SUPPORTED, '%s cannot do %r.' % (app, action))
    self._osascript('tell application "%s" to %s' % (app, command))

  def _watchMac(self) -> None:
    """Asks the watched players of macOS every two seconds, and tells
    those watching one that changed."""
    from ..QtCore import QTimer
    if self.__poll_timer__ is not None:
      return
    timer = QTimer()
    timer.setInterval(MAC_POLL)
    timer.timeout.connect(self._pollMac)
    timer.start()
    self.__poll_timer__ = timer

  def _pollMac(self) -> None:
    """Asks each watched player of macOS, and tells of each change."""
    for name in [*self.__player_watchers__]:
      try:
        state = self.state(name)
      except DBusFault:
        continue
      state.pop('position', None)
      if self.__polled_states__.get(name) != state:
        self.__polled_states__[name] = state
        self.announceChanged(name)
