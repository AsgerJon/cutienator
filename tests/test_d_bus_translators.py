"""
TestDBusTranslators tests the translators of the system's services
where no D-Bus runs, as on Windows and macOS, on a connection never
connected: the events of sleep and of the screen lock, the media
players of the system as MPRIS, the bus listing them, and a player of
Python shown by the system. Each runs here with a backend in the place
of the system's; on Windows and macOS the system's own means are also
started, and must not fail.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

#  The connection never connected, by the process.
BUS = 'cutienator-translator-test-%d' % os.getpid()
LOGIN = 'org.freedesktop.login1'
MANAGER = 'org.freedesktop.login1.Manager'
SCREEN_SAVER = 'org.freedesktop.ScreenSaver'
PLAYER = 'org.mpris.MediaPlayer2.Player'
PROPERTIES = 'org.freedesktop.DBus.Properties'
FAKE = 'org.mpris.MediaPlayer2.fake'


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _pump(seconds: float = 0.3) -> None:
  """Runs Qt's loop for a time."""
  from cutienator.QtCore import QCoreApplication
  began = time.time()
  while time.time() - began < seconds:
    QCoreApplication.processEvents()
    time.sleep(0.005)


def _bus() -> Any:
  """The connection never connected."""
  from cutienator.QtDBus import QDBusConnection
  bus = QDBusConnection(BUS)
  assert not bus.isConnected()
  return bus


class _FakePlayers:
  """One media player, in the place of the system's."""

  def __init__(self) -> None:
    self.done = []  # type: List[tuple]
    self.current = dict(
        identity='Fake', status='Playing', title='A Song',
        artists=['Someone'], album='Bindings', length=180000000,
        position=1000000, volume=0.5, canPlay=True, canPause=True,
        canNext=True, canPrevious=False, canSeek=True)

  def players(self) -> Dict[str, Any]:
    return {FAKE: 'the handle'}

  def state(self, handle: Any) -> Dict[str, Any]:
    assert handle == 'the handle'
    return dict(self.current)

  def control(self, handle: Any, action: str, *values: Any) -> None:
    self.done.append((action, *values))
    if action == 'PlayPause':
      self.current['status'] = {'Playing': 'Paused'}.get(
          self.current['status'], 'Playing')
    elif action == 'Volume':
      self.current['volume'] = values[0]


class TestDBusTranslators(BaseTest):
  """The services of the system, where no D-Bus runs."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application."""
    _makeApp()

  def test_sleep_and_lock(self) -> None:
    """The events of the session as the signals of login1 and of the
    screen saver; 'GetActive' says the screen is locked."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtDBus._session_events import SessionEvents
    bus = _bus()
    heard = []  # type: List[Any]
    self.assertTrue(bus.connect(
        LOGIN, '/org/freedesktop/login1', MANAGER, 'PrepareForSleep',
        lambda going: heard.append(('sleep', going))))
    onLock = lambda locked: heard.append(('lock', locked))
    self.assertTrue(bus.connect(
        SCREEN_SAVER, '/org/freedesktop/ScreenSaver', SCREEN_SAVER,
        'ActiveChanged', onLock))
    events = SessionEvents.shared()
    events.announce('sleep', True)
    events.announce('sleep', False)
    events.announce('lock', True)
    self.assertEqual(heard, [('sleep', True), ('sleep', False),
                             ('lock', True)])
    saver = QDBusInterface(SCREEN_SAVER, '/org/freedesktop/ScreenSaver',
                           SCREEN_SAVER, bus)
    self.assertIs(saver.GetActive(), True)
    events.announce('lock', False)
    self.assertIs(saver.GetActive(), False)
    self.assertTrue(bus.disconnect(
        SCREEN_SAVER, '/org/freedesktop/ScreenSaver', SCREEN_SAVER,
        'ActiveChanged', onLock))
    events.announce('lock', True)
    self.assertEqual(heard[3:], [('lock', False)])
    if sys.platform in ('win32', 'darwin'):
      self.assertTrue(events.isWatching())

  def test_players_of_the_system(self) -> None:
    """A media player of the system as MPRIS: read, controlled, its
    changes sent, and listed by the bus."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtDBus._media_sessions import MediaSessions
    fake = _FakePlayers()
    sessions = MediaSessions.shared()
    sessions.setBackend(fake)
    try:
      bus = _bus()
      names = QDBusInterface('org.freedesktop.DBus', '/org/freedesktop/'
                             'DBus', 'org.freedesktop.DBus', bus)
      self.assertIn(FAKE, names.ListNames())
      self.assertIs(names.NameHasOwner(FAKE), True)
      player = QDBusInterface(FAKE, '/org/mpris/MediaPlayer2', PLAYER, bus)
      self.assertEqual(player.PlaybackStatus, 'Playing')
      metadata = player.Metadata
      self.assertEqual(metadata['xesam:title'], 'A Song')
      self.assertEqual(metadata['xesam:artist'], ['Someone'])
      self.assertEqual(metadata['mpris:length'], 180000000)
      self.assertIs(player.CanGoPrevious, False)
      self.assertEqual(player.Position, 1000000)
      changed = []  # type: List[Any]
      self.assertTrue(bus.connect(
          FAKE, '/org/mpris/MediaPlayer2', PROPERTIES, 'PropertiesChanged',
          lambda interface, values, gone: changed.append(values)))
      player.PlayPause()
      self.assertEqual(fake.done, [('PlayPause',)])
      self.assertEqual(player.PlaybackStatus, 'Paused')
      self.assertEqual(changed[-1]['PlaybackStatus'], 'Paused')
      player.Seek(5000000)
      self.assertEqual(fake.done[-1], ('Seek', 5000000))
      player.Volume = 0.25
      self.assertEqual(fake.done[-1], ('Volume', 0.25))
      root = QDBusInterface(FAKE, '/org/mpris/MediaPlayer2',
                            'org.mpris.MediaPlayer2', bus)
      self.assertEqual(root.Identity, 'Fake')
      with self.assertRaises(Exception):
        player.OpenUri('file:///nothing')
    finally:
      sessions.setBackend(None)
    self.assertNotIn(FAKE, sessions.players())

  def test_player_shown(self) -> None:
    """A player of Python put on the carrier is shown by the system,
    and the buttons of the system call its slots."""
    from cutienator.cute import Property, Slot
    from cutienator.QtCore import QObject
    from cutienator.QtDBus import QDBusConnection
    from cutienator.QtDBus._now_playing_publisher import (
        NowPlayingPublisher)

    class Player(QObject, **{'D-Bus Interface': PLAYER}):
      """A player of the program."""

      def __init__(self) -> None:
        QObject.__init__(self)
        self.status = 'Playing'
        self.pressed = []  # type: List[str]

      @Slot
      def Next(self) -> None:
        self.pressed.append('Next')

      @Slot
      def PlayPause(self) -> None:
        self.pressed.append('PlayPause')
        self.status = 'Paused'

      @Property(str)
      def PlaybackStatus(self) -> str:
        return self.status

      @Property(dict)
      def Metadata(self) -> dict:
        return {'xesam:title': 'Cute Song', 'xesam:artist': ['Me'],
                'mpris:length': 2000000}

    shown = []  # type: List[Any]
    publisher = NowPlayingPublisher.shared()
    publisher.setBackend(shown.append)
    try:
      bus = _bus()
      self.assertTrue(bus.registerService(
          'org.mpris.MediaPlayer2.cute%d' % os.getpid()))
      player = Player()
      self.assertTrue(bus.registerObject(
          '/org/mpris/MediaPlayer2', player,
          QDBusConnection.RegisterOption.ExportAllContents))
      self.assertIs(publisher.player(), player)
      self.assertEqual(shown[-1]['title'], 'Cute Song')
      self.assertEqual(shown[-1]['artists'], ['Me'])
      self.assertEqual(shown[-1]['status'], 'Playing')
      publisher.press('Next')
      publisher.press('PlayPause')
      self.assertEqual(player.pressed, ['Next', 'PlayPause'])
      self.assertEqual(shown[-1]['status'], 'Paused')
      bus.unregisterObject('/org/mpris/MediaPlayer2')
      self.assertIsNone(publisher.player())
      self.assertIsNone(shown[-1])
    finally:
      publisher.setBackend(None)

  def test_inhibit(self) -> None:
    """Keeping the screen saver and sleep away: by the screen saver,
    power management and login1, given back by number and by closing
    the file login1 gives."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtDBus._inhibitions import Inhibitions
    applied = []  # type: List[Any]
    inhibitions = Inhibitions.shared()
    inhibitions.setBackend(applied.append)
    try:
      bus = _bus()
      saver = QDBusInterface(SCREEN_SAVER, '/org/freedesktop/ScreenSaver',
                             SCREEN_SAVER, bus)
      power = QDBusInterface(
          'org.freedesktop.PowerManagement',
          '/org/freedesktop/PowerManagement/Inhibit',
          'org.freedesktop.PowerManagement.Inhibit', bus)
      told = []  # type: List[Any]
      self.assertTrue(bus.connect(
          'org.freedesktop.PowerManagement',
          '/org/freedesktop/PowerManagement/Inhibit',
          'org.freedesktop.PowerManagement.Inhibit', 'HasInhibitChanged',
          told.append))
      self.assertIs(power.HasInhibit(), False)
      film = saver.Inhibit('player', 'a film')
      self.assertEqual(applied[-1], {'idle'})
      upload = power.Inhibit('uploader', 'a long upload')
      self.assertEqual(applied[-1], {'idle', 'sleep'})
      self.assertIs(power.HasInhibit(), True)
      self.assertEqual(told, [True])
      saver.UnInhibit(film)
      power.UnInhibit(upload)
      self.assertEqual(applied[-1], set())
      self.assertEqual(told, [True, False])
      login = QDBusInterface(LOGIN, '/org/freedesktop/login1', MANAGER, bus)
      held = login.Inhibit('sleep', 'backup', 'copying', 'block')
      self.assertEqual(applied[-1], {'sleep'})
      os.close(held)
      began = time.time()
      while applied[-1] and time.time() - began < 5:
        _pump(0.05)
      self.assertEqual(applied[-1], set())
    finally:
      inhibitions.setBackend(None)

  def test_means_of_the_system(self) -> None:
    """On Windows and macOS the system's own means start: the events of
    the session are watched, the players of the system are asked, and a
    player of Python is shown and taken away again."""
    if sys.platform not in ('win32', 'darwin'):
      self.skipTest('Linux has these on D-Bus itself')
    from cutienator.cute import Property
    from cutienator.QtCore import QObject
    from cutienator.QtDBus._media_sessions import MediaSessions
    from cutienator.QtDBus._now_playing_publisher import (
        NowPlayingPublisher)
    from cutienator.QtDBus._session_events import SessionEvents
    events = SessionEvents.shared()
    events.start()
    self.assertTrue(events.isWatching())
    players = MediaSessions.shared().players()
    self.assertIsInstance(players, dict)
    for name in players:
      self.assertTrue(name.startswith('org.mpris.MediaPlayer2.'))
      MediaSessions.shared().state(name)

    class Player(QObject):
      """A player of the program."""

      @Property(str)
      def PlaybackStatus(self) -> str:
        return 'Playing'

      @Property(dict)
      def Metadata(self) -> dict:
        return {'xesam:title': 'Cute Song', 'mpris:length': 2000000}

    publisher = NowPlayingPublisher.shared()
    player = Player()
    publisher.attach(player)
    _pump()
    publisher.detach()
    self.assertIsNone(publisher.player())
    from cutienator.QtDBus._inhibitions import Inhibitions
    inhibitions = Inhibitions.shared()
    for kind in ('idle', 'sleep'):
      number = inhibitions.inhibit(kind, 'cutienator', 'a test')
      self.assertTrue(inhibitions.isHeld(kind))
      self.assertTrue(inhibitions.release(number))
    self.assertEqual(inhibitions.kindsHeld(), set())
