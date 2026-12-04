"""NowPlayingPublisher has the system show a Python player as playing."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import datetime
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

#  How often the player is read, in milliseconds, for what changes with
#  no property set: its status, its position.
REFRESH = 1000
#  The actions of the buttons of the system, as the methods of MPRIS
#  name them.
ACTIONS = ('Play', 'Pause', 'PlayPause', 'Stop', 'Next', 'Previous')


class NowPlayingPublisher:
  """
  Has the system show a media player of a program of cutienator as
  playing, where no D-Bus runs, as on Windows and macOS, the same
  player that on Linux offers MPRIS on D-Bus:

    bus = QDBusConnection.sessionBus()
    bus.registerService('org.mpris.MediaPlayer2.myplayer')
    bus.registerObject('/org/mpris/MediaPlayer2', Root(), ALL)
    bus.registerObject('/org/mpris/MediaPlayer2', Player(), ALL)

  The object offering 'org.mpris.MediaPlayer2.Player' there is shown:
  its 'Metadata' ('xesam:title', 'xesam:artist', 'xesam:album',
  'mpris:length'), 'PlaybackStatus' and 'Position', read when one of
  its properties is set and every second; the buttons of the system
  call its slots 'Play', 'Pause', 'PlayPause', 'Stop', 'Next',
  'Previous' and 'SetPosition', those it has.

  - Windows: the media controls of Windows, of the volume and the lock
    screen ('SystemMediaTransportControls' of a 'MediaPlayer', through
    PyWinRT's 'winrt-Windows.Media.Playback' and 'winrt-Windows.Media',
    installed by 'cutienator[native]').
  - macOS: Now Playing of Control Center and the keys of media
    ('MPNowPlayingInfoCenter', 'MPRemoteCommandCenter', through
    'pyobjc-framework-MediaPlayer', installed by 'cutienator[native]').
  - Elsewhere, as on Linux with no D-Bus running, nothing shows it.

  One player is shown at a time, the last put there. 'setBackend' puts
  a function in the place of the system's, called with each state
  shown, as tests do; 'press' does what a button of the system does.

  This file is written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The one of the program.
  __shared_publisher__ = None

  #  Private Variables
  #  The player shown; the function showing in the place of the system's;
  #  the state shown last; the timer reading the player; the properties
  #  watched; what keeps the system's means alive.
  __shown_player__ = None
  __show_function__ = None
  __shown_state__ = None
  __refresh_timer__ = None
  __watched_properties__ = None
  __windows_controls__ = None
  __mac_commands__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def shared(cls) -> NowPlayingPublisher:
    """Gives the publisher of the program, made at the first ask."""
    if cls.__shared_publisher__ is None:
      cls.__shared_publisher__ = cls()
    return cls.__shared_publisher__

  def setBackend(self, show: Optional[Callable]) -> None:
    """Puts a function in the place of the system's, called with each
    state shown; None puts the system's back."""
    self.__show_function__ = show

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def player(self) -> Any:
    """Gives the player shown, or None."""
    return self.__shown_player__

  def attach(self, player: Any) -> None:
    """
    Shows the player, in the place of any shown before.

    Raises
    ------

    NotImplementedError
      The library of the system is not installed.
    """
    from ..cute import Property
    from ..QtCore import QTimer
    self.detach()
    self.__shown_player__ = player
    self.__shown_state__ = None
    watched = []
    for prop in Property.findProperties(type(player)).values():
      prop.watch(player, self._onSet)
      watched.append(prop)
    self.__watched_properties__ = watched
    timer = QTimer()
    timer.setInterval(REFRESH)
    timer.timeout.connect(self.refresh)
    timer.start()
    self.__refresh_timer__ = timer
    self.refresh()

  def detach(self) -> None:
    """Stops showing the player, if one is shown."""
    player = self.__shown_player__
    if player is None:
      return
    for prop in self.__watched_properties__ or []:
      prop.unwatch(player, self._onSet)
    if self.__refresh_timer__ is not None:
      self.__refresh_timer__.stop()
    self.__shown_player__ = None
    self.__refresh_timer__ = None
    self.__watched_properties__ = None
    self.__shown_state__ = None
    if self.__show_function__ is not None:
      self.__show_function__(None)
    elif sys.platform == 'win32':
      self._hideWindows()
    elif sys.platform == 'darwin':
      self._hideMac()

  def stateOf(self, player: Any) -> Dict[str, Any]:
    """Gives what is shown of a player: 'title', 'artists', 'album',
    'length' and 'position' in microseconds, 'status', and 'canPlay',
    'canPause', 'canNext', 'canPrevious', 'canSeek'."""
    metadata = dict(getattr(player, 'Metadata', None) or {})
    artists = metadata.get('xesam:artist', [])
    if isinstance(artists, str):
      artists = [artists]
    return dict(
        title=str(metadata.get('xesam:title', '')),
        artists=[str(each) for each in artists],
        album=str(metadata.get('xesam:album', '')),
        length=int(metadata.get('mpris:length', 0) or 0),
        position=int(getattr(player, 'Position', 0) or 0),
        status=str(getattr(player, 'PlaybackStatus', 'Stopped')),
        canPlay=bool(getattr(player, 'CanPlay', True)),
        canPause=bool(getattr(player, 'CanPause', True)),
        canNext=bool(getattr(player, 'CanGoNext', True)),
        canPrevious=bool(getattr(player, 'CanGoPrevious', True)),
        canSeek=bool(getattr(player, 'CanSeek', False)))

  def refresh(self) -> None:
    """Reads the player and shows what changed."""
    player = self.__shown_player__
    if player is None:
      return
    state = self.stateOf(player)
    if state == self.__shown_state__:
      return
    self.__shown_state__ = state
    if self.__show_function__ is not None:
      self.__show_function__(dict(state))
    elif sys.platform == 'win32':
      self._showWindows(state)
    elif sys.platform == 'darwin':
      self._showMac(state)

  def press(self, action: str, *values: Any) -> None:
    """Does what a button of the system does: calls the slot of the
    player of the action, when it has it, then shows what changed.
    'SetPosition' takes the position in microseconds."""
    from . import QDBusObjectPath
    player = self.__shown_player__
    if player is None:
      return
    if action in ACTIONS and hasattr(player, action):
      getattr(player, action)()
    elif action == 'SetPosition' and hasattr(player, 'SetPosition'):
      metadata = dict(getattr(player, 'Metadata', None) or {})
      track = metadata.get('mpris:trackid', QDBusObjectPath('/'))
      if isinstance(track, str):
        track = QDBusObjectPath(track)
      player.SetPosition(track, int(values[0]))
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PRIVATE METHODS  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _onSet(self, name: str, player: Any) -> None:
    """Shows what changed as a property of the player is set."""
    self.refresh()

  @staticmethod
  def _span(microseconds: int) -> datetime.timedelta:
    """Gives microseconds as a span of time, as PyWinRT takes one."""
    return datetime.timedelta(microseconds=max(int(microseconds), 0))

  def _showWindows(self, state: Dict[str, Any]) -> None:
    """
    Shows the player in the media controls of Windows.

    Raises
    ------

    NotImplementedError
      PyWinRT's media namespaces are not installed.
    """
    from ..native import MainThread, NativeLibrary
    purpose = 'showing a player in the media controls of Windows'
    playback = NativeLibrary.load('winrt.windows.media.playback',
                                  'winrt-Windows.Media.Playback', purpose)
    media = NativeLibrary.load('winrt.windows.media', 'winrt-Windows.Media',
                               purpose)
    if self.__windows_controls__ is None:
      player = playback.MediaPlayer()
      player.command_manager.is_enabled = False
      controls = player.system_media_transport_controls
      buttons = media.SystemMediaTransportControlsButton
      actions = {buttons.PLAY: 'Play', buttons.PAUSE: 'Pause',
                 buttons.STOP: 'Stop', buttons.NEXT: 'Next',
                 buttons.PREVIOUS: 'Previous'}

      def pressed(sender: Any, arguments: Any) -> None:
        action = actions.get(arguments.button, None)
        if action is not None:
          MainThread.call(self.press, action)

      token = controls.add_button_pressed(pressed)
      self.__windows_controls__ = (player, controls, token, pressed)
    controls = self.__windows_controls__[1]
    controls.is_enabled = True
    controls.is_play_enabled = state['canPlay']
    controls.is_pause_enabled = state['canPause']
    controls.is_next_enabled = state['canNext']
    controls.is_previous_enabled = state['canPrevious']
    controls.is_stop_enabled = True
    status = media.MediaPlaybackStatus
    controls.playback_status = {'Playing': status.PLAYING,
                                'Paused': status.PAUSED}.get(
                                    state['status'], status.STOPPED)
    updater = controls.display_updater
    updater.type = media.MediaPlaybackType.MUSIC
    music = updater.music_properties
    music.title = state['title']
    music.artist = ', '.join(state['artists'])
    music.album_title = state['album']
    updater.update()
    timeline = media.SystemMediaTransportControlsTimelineProperties()
    timeline.start_time = self._span(0)
    timeline.min_seek_time = self._span(0)
    timeline.end_time = self._span(state['length'])
    timeline.max_seek_time = self._span(state['length'])
    timeline.position = self._span(state['position'])
    controls.update_timeline_properties(timeline)

  def _hideWindows(self) -> None:
    """Takes the player out of the media controls of Windows."""
    held = self.__windows_controls__
    if held is None:
      return
    _, controls, token, _ = held
    controls.remove_button_pressed(token)
    controls.is_enabled = False
    self.__windows_controls__ = None

  def _showMac(self, state: Dict[str, Any]) -> None:
    """
    Shows the player in Now Playing of macOS, its commands taken from
    the keys of media and Control Center.

    Raises
    ------

    NotImplementedError
      PyObjC's MediaPlayer is not installed.
    """
    from ..native import NativeLibrary
    player = NativeLibrary.load(
        'MediaPlayer', 'pyobjc-framework-MediaPlayer',
        'showing a player in Now Playing of macOS')
    if self.__mac_commands__ is None:
      self.__mac_commands__ = self._takeMacCommands(player)
    playing = state['status'] == 'Playing'
    info = {
        player.MPMediaItemPropertyTitle: state['title'],
        player.MPMediaItemPropertyArtist: ', '.join(state['artists']),
        player.MPMediaItemPropertyAlbumTitle: state['album'],
        player.MPMediaItemPropertyPlaybackDuration: state['length'] / 1e6,
        player.MPNowPlayingInfoPropertyElapsedPlaybackTime:
            state['position'] / 1e6,
        player.MPNowPlayingInfoPropertyPlaybackRate: 1.0 if playing else 0.0,
    }
    center = player.MPNowPlayingInfoCenter.defaultCenter()
    center.setNowPlayingInfo_(info)
    center.setPlaybackState_({
        'Playing': player.MPNowPlayingPlaybackStatePlaying,
        'Paused': player.MPNowPlayingPlaybackStatePaused}.get(
            state['status'], player.MPNowPlayingPlaybackStateStopped))

  def _takeMacCommands(self, player: Any) -> List[Any]:
    """Has each command of media of macOS call the player, each queued
    to the thread of Qt's loop; gives what keeps them."""
    from ..native import MainThread
    commands = player.MPRemoteCommandCenter.sharedCommandCenter()
    held = []
    for command, action in (
        (commands.playCommand(), 'Play'),
        (commands.pauseCommand(), 'Pause'),
        (commands.togglePlayPauseCommand(), 'PlayPause'),
        (commands.stopCommand(), 'Stop'),
        (commands.nextTrackCommand(), 'Next'),
        (commands.previousTrackCommand(), 'Previous')):
      def handler(event: Any, action: str = action) -> int:
        MainThread.call(self.press, action)
        return 0

      command.setEnabled_(True)
      held.append((command, command.addTargetWithHandler_(handler),
                   handler))
    seek = commands.changePlaybackPositionCommand()

    def seeking(event: Any) -> int:
      MainThread.call(self.press, 'SetPosition',
                      int(event.positionTime() * 1e6))
      return 0

    seek.setEnabled_(True)
    held.append((seek, seek.addTargetWithHandler_(seeking), seeking))
    return held

  def _hideMac(self) -> None:
    """Takes the player out of Now Playing of macOS."""
    from ..native import NativeLibrary
    held = self.__mac_commands__
    if held is None:
      return
    player = NativeLibrary.load(
        'MediaPlayer', 'pyobjc-framework-MediaPlayer',
        'showing a player in Now Playing of macOS')
    for command, token, _ in held:
      command.removeTarget_(token)
    player.MPNowPlayingInfoCenter.defaultCenter().setNowPlayingInfo_(None)
    self.__mac_commands__ = None
