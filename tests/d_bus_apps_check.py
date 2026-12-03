"""
Check: real desktop programs talk over D-Bus with services written in
Python with cutienator. Run under a session bus of its own:

  QT_QPA_PLATFORM=offscreen PYTHONPATH=src taskset -c 7 \
    dbus-run-session -- python -B tests/d_bus_apps_check.py

1. 'notify-send' (libnotify), the command every Linux desktop shows a
   notification with, talks to a notification service of Python
   ('org.freedesktop.Notifications'): the summary, the body, the name
   of the application, the hints (urgency, category, one of its own),
   the time to show, a number to replace; it asks what the service can
   do, waits for the button pressed ('ActionInvoked') and for the
   notification to close ('NotificationClosed').
2. 'playerctl', the command that controls media players, finds a
   player of Python (MPRIS: 'org.mpris.MediaPlayer2' and
   'org.mpris.MediaPlayer2.Player' at one path), reads what is playing,
   pauses it, sets its volume and seeks. Skipped, said so, where
   'playerctl' is not installed.

TestDBusApps runs it; the four-horsemen workflows run it on Linux, with
'notify-send' and 'playerctl' installed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import shutil
import subprocess
import sys
import threading
import time
from typing import Any, Dict, List, Tuple

from cutienator.QtCore import QCoreApplication, QObject, QTimer
from cutienator.cute import Property, Signal, Slot, qint32, qint64, quint32
from cutienator.QtDBus import QDBusConnection, QDBusObjectPath

checks = []


def check(name: str, ok: Any, info: Any = '') -> None:
  """Notes a check and prints it."""
  checks.append(bool(ok))
  print('%-4s %s %s' % ('ok' if ok else 'FAIL', name, info), flush=True)


#  What a slot raised while Qt's loop ran for the other program.
raisedHere = []


def pump() -> None:
  """Lets Qt's loop run once; what a slot raised is noted."""
  try:
    QCoreApplication.processEvents()
  except Exception as exception:
    raisedHere.append('%s: %s' % (type(exception).__name__, exception))


def runOther(*words: str, wait: float = 10) -> Tuple[str, Any]:
  """Runs the other program while Qt's loop runs here, so that Qt can
  answer it; gives what it printed and its exit code."""
  done = {}

  def run() -> None:
    try:
      result = subprocess.run(
          words, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
          universal_newlines=True, timeout=wait)
    except subprocess.TimeoutExpired as expired:
      done['out'], done['code'] = 'timed out: %s' % expired, None
    else:
      done['out'], done['code'] = result.stdout, result.returncode

  thread = threading.Thread(target=run)
  thread.start()
  began = time.time()
  while thread.is_alive() and time.time() - began < wait + 2:
    pump()
    time.sleep(0.01)
  thread.join(1)
  for _ in range(20):
    pump()
    time.sleep(0.01)
  return done.get('out', ''), done.get('code')


app = QCoreApplication([])
bus = QDBusConnection.sessionBus()
check('the session bus is there', bus.isConnected())
ALL = QDBusConnection.RegisterOption.ExportAllContents

#  1. 'notify-send' and a notification service of Python.
NOTIFICATIONS = 'org.freedesktop.Notifications'


class Notifications(QObject, **{'D-Bus Interface': NOTIFICATIONS}):
  """A notification service as freedesktop.org's standard writes it."""
  NotificationClosed = Signal(quint32, quint32)
  ActionInvoked = Signal(quint32, str)

  def __init__(self) -> None:
    QObject.__init__(self)
    self.shown = []
    self.closed = []
    self.answer = None
    self.counter = 0

  @Slot
  def Notify(self, app_name: str, replaces_id: quint32, app_icon: str,
             summary: str, body: str, actions: List[str],
             hints: Dict[str, Any], expire_timeout: qint32) -> quint32:
    if replaces_id:
      number = replaces_id
    else:
      self.counter += 1
      number = self.counter
    self.shown.append(dict(app=app_name, replaces=replaces_id,
                           icon=app_icon, summary=summary, body=body,
                           actions=actions, hints=hints,
                           timeout=expire_timeout, number=number))
    if self.answer is not None:
      signal, value = self.answer
      self.answer = None
      QTimer.singleShot(300, lambda: self._send(signal, number, value))
    return quint32(number)

  def _send(self, signal: str, number: int, value: Any) -> None:
    """Sends the answer the next notification waits for."""
    if signal == 'action':
      self.ActionInvoked.emit(quint32(number), value)
    self.NotificationClosed.emit(quint32(number), quint32(value)
                                 if signal == 'closed' else quint32(2))

  @Slot
  def CloseNotification(self, id: quint32) -> None:
    self.closed.append(id)
    self.NotificationClosed.emit(quint32(id), quint32(3))

  @Slot
  def GetCapabilities(self) -> List[str]:
    return ['actions', 'body', 'body-markup']

  @Slot
  def GetServerInformation(self) -> Tuple[str, str, str, str]:
    return ('cutienator', 'cutienator', '1', '1.2')


notifications = Notifications()
check('1. the notification service name is taken',
      bus.registerService(NOTIFICATIONS))
check('1. the service is on the bus', bus.registerObject(
    '/org/freedesktop/Notifications', notifications, ALL))

#  What the service sends, as programs of the bus itself see it: the
#  types of the answer of 'GetCapabilities' and of the signals.
out, code = runOther(
    'gdbus', 'call', '--session', '--dest', NOTIFICATIONS,
    '--object-path', '/org/freedesktop/Notifications', '--method',
    '%s.GetCapabilities' % NOTIFICATIONS)
check("1. GetCapabilities answers 'as', as gdbus sees it",
      code == 0 and out.strip() == "(['actions', 'body', 'body-markup'],)",
      out.strip()[:300])


def watchSignals(member: str, action: Any) -> str:
  """Runs an action while 'dbus-monitor' watches for the signal; gives
  what it saw."""
  seen = {}

  def monitor() -> None:
    result = subprocess.run(
        ('timeout', '3', 'dbus-monitor', '--session',
         "type='signal',member='%s'" % member),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True)
    seen['out'] = result.stdout

  watcher = threading.Thread(target=monitor)
  watcher.start()
  began = time.time()
  while time.time() - began < 1:
    pump()
    time.sleep(0.01)
  action()
  while watcher.is_alive():
    pump()
    time.sleep(0.01)
  return seen.get('out', '')


out = watchSignals('NotificationClosed',
                   lambda: notifications.CloseNotification(quint32(99)))
check('1. NotificationClosed goes out as two uint32',
      'member=NotificationClosed' in out and 'uint32 99' in out
      and 'uint32 3' in out, out[-500:])

class Recording:
  """Records all the bus carries, as 'dbus-monitor' sees it, from now
  until 'showIf', which prints it where a check failed; so a run of the
  four horsemen shows what went between the programs."""

  def __init__(self) -> None:
    self.process = subprocess.Popen(
        ('dbus-monitor', '--session'), stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, universal_newlines=True)
    began = time.time()
    while time.time() - began < 1:
      pump()
      time.sleep(0.01)

  def showIf(self, results: List[bool]) -> None:
    """Ends the recording; prints it when one of the results failed."""
    self.process.terminate()
    out = self.process.communicate(timeout=5)[0]
    if all(results):
      return
    if 'An AppArmor policy prevents' in out:
      print('AppArmor refused messages between the programs: the system',
            'confines notify-send; take its profile off to test here',
            flush=True)
    print('---- what the bus carried ----', flush=True)
    print(out[-12000:], flush=True)
    print('---- end ----', flush=True)


SEND = shutil.which('notify-send')
if SEND is None:
  check('1. notify-send is installed', False, 'skipping part 1')
else:
  out, code = runOther(
      SEND, '--print-id', '--app-name=Cute Check', '--urgency=critical',
      '--category=email.arrived', '--expire-time=4321',
      '--hint=string:x-cutienator:hello', 'The summary', 'The body')
  shown = notifications.shown[-1] if notifications.shown else {}
  check('1. notify-send called Notify', code == 0 and shown,
        (code, out.strip()[:200]))
  check('1. it got the summary and the body',
        shown.get('summary') == 'The summary'
        and shown.get('body') == 'The body', shown)
  check('1. it got the name of the application',
        shown.get('app') == 'Cute Check', shown.get('app'))
  check('1. it got the time to show', shown.get('timeout') == 4321,
        shown.get('timeout'))
  hints = shown.get('hints', {})
  check('1. the urgency hint, a byte in a variant',
        hints.get('urgency') == 2, hints)
  check('1. the category and a hint of its own',
        hints.get('category') == 'email.arrived'
        and hints.get('x-cutienator') == 'hello', hints)
  check('1. notify-send printed the number given back',
        out.strip() == str(shown.get('number')), repr(out.strip()))

  out, code = runOther(SEND, '--print-id', '--replace-id=7', 'Again', '')
  shown = notifications.shown[-1]
  check('1. a number to replace, a uint32 in',
        code == 0 and shown['replaces'] == 7 and out.strip() == '7',
        (shown['replaces'], out.strip()))

  notifications.answer = ('action', 'yes')
  traffic = Recording()
  out, code = runOther(SEND, '--action=yes=Yes', '--action=no=No',
                       'Pick one', 'Yes or no?')
  shown = notifications.shown[-1]
  check('1. the actions arrive as a list of strings',
        shown['actions'] == ['yes', 'Yes', 'no', 'No'], shown['actions'])
  check('1. notify-send took ActionInvoked from Python',
        code == 0 and out.strip() == 'yes', (code, out.strip()[:200]))
  traffic.showIf(checks[-2:])

  notifications.answer = ('closed', 1)
  traffic = Recording()
  began = time.time()
  out, code = runOther(SEND, '--wait', 'Wait for me', '')
  check('1. notify-send waited for NotificationClosed from Python',
        code == 0 and time.time() - began < 8, (code, out.strip()[:200]))
  traffic.showIf(checks[-1:])
check('1. nothing raised in the service', not raisedHere, raisedHere)

#  2. 'playerctl' and a media player of Python (MPRIS).
MPRIS = 'org.mpris.MediaPlayer2'
PLAYER = 'org.mpris.MediaPlayer2.Player'
TRACK = '/org/cutienator/track/1'


class MediaPlayer(QObject, **{'D-Bus Interface': MPRIS}):
  """What MPRIS asks of every player."""

  @Slot
  def Raise(self) -> None:
    pass

  @Slot
  def Quit(self) -> None:
    pass

  @Property(bool)
  def CanQuit(self) -> bool:
    return False

  @Property(bool)
  def CanRaise(self) -> bool:
    return False

  @Property(bool)
  def HasTrackList(self) -> bool:
    return False

  @Property(str)
  def Identity(self) -> str:
    return 'Cute Player'

  @Property(List[str])
  def SupportedUriSchemes(self) -> List[str]:
    return ['file']

  @Property(List[str])
  def SupportedMimeTypes(self) -> List[str]:
    return ['audio/mpeg']


class Player(QObject, **{'D-Bus Interface': PLAYER}):
  """What MPRIS asks of a player that plays."""
  Seeked = Signal(qint64)

  def __init__(self) -> None:
    QObject.__init__(self)
    self.status = 'Playing'
    self.loudness = 0.5
    self.position = 42000000
    self.called = []

  @Slot
  def PlayPause(self) -> None:
    self.called.append('PlayPause')
    self.status = 'Paused' if self.status == 'Playing' else 'Playing'

  @Slot
  def Play(self) -> None:
    self.called.append('Play')
    self.status = 'Playing'

  @Slot
  def Pause(self) -> None:
    self.called.append('Pause')
    self.status = 'Paused'

  @Slot
  def Stop(self) -> None:
    self.called.append('Stop')
    self.status = 'Stopped'

  @Slot
  def Next(self) -> None:
    self.called.append('Next')

  @Slot
  def Previous(self) -> None:
    self.called.append('Previous')

  @Slot
  def Seek(self, Offset: qint64) -> None:
    self.called.append(('Seek', Offset))
    self.position += Offset
    self.Seeked.emit(qint64(self.position))

  @Slot
  def SetPosition(self, TrackId: QDBusObjectPath, Position: qint64) -> None:
    self.called.append(('SetPosition', TrackId.path(), Position))
    self.position = Position

  @Slot
  def OpenUri(self, Uri: str) -> None:
    self.called.append(('OpenUri', Uri))

  @Property(str)
  def PlaybackStatus(self) -> str:
    return self.status

  @Property(float)
  def Rate(self) -> float:
    return 1.0

  @Property(float)
  def MinimumRate(self) -> float:
    return 1.0

  @Property(float)
  def MaximumRate(self) -> float:
    return 1.0

  @Property(dict)
  def Metadata(self) -> dict:
    return {'mpris:trackid': QDBusObjectPath(TRACK),
            'mpris:length': qint64(180000000),
            'xesam:title': 'A Cute Song',
            'xesam:artist': ['Someone'],
            'xesam:album': 'Bindings'}

  @Property(float)
  def Volume(self) -> float:
    return self.loudness

  @Volume.setter
  def Volume(self, value: float) -> None:
    self.loudness = value

  @Property(qint64)
  def Position(self) -> qint64:
    return qint64(self.position)

  @Property(bool)
  def CanGoNext(self) -> bool:
    return True

  @Property(bool)
  def CanGoPrevious(self) -> bool:
    return True

  @Property(bool)
  def CanPlay(self) -> bool:
    return True

  @Property(bool)
  def CanPause(self) -> bool:
    return True

  @Property(bool)
  def CanSeek(self) -> bool:
    return True

  @Property(bool)
  def CanControl(self) -> bool:
    return True


CTL = shutil.which('playerctl')
if CTL is None:
  print('skip 2. playerctl is not installed here', flush=True)
else:
  mediaPlayer, player = MediaPlayer(), Player()
  check('2. the player name is taken',
        bus.registerService('org.mpris.MediaPlayer2.cutienator'))
  check('2. both interfaces are on the bus at one path',
        bus.registerObject('/org/mpris/MediaPlayer2', mediaPlayer, ALL)
        and bus.registerObject('/org/mpris/MediaPlayer2', player, ALL))
  ctl = (CTL, '--player=cutienator')
  out, code = runOther(CTL, '--list-all')
  check('2. playerctl finds the player', 'cutienator' in out,
        out.strip()[:200])
  out, code = runOther(*ctl, 'status')
  check('2. it reads the status', out.strip() == 'Playing',
        out.strip()[:200])
  out, code = runOther(*ctl, 'metadata', '--format',
                       '{{artist}} - {{title}} ({{album}})')
  check('2. it reads what is playing, a dict of variants',
        out.strip() == 'Someone - A Cute Song (Bindings)',
        out.strip()[:200])
  out, code = runOther(*ctl, 'metadata', 'mpris:length')
  check('2. an int64 inside the dict', out.strip() == '180000000',
        out.strip()[:200])
  out, code = runOther(*ctl, 'metadata', 'mpris:trackid')
  #  playerctl prints a value that is no string as GLib writes it: an
  #  object path in quotes.
  check('2. an object path inside the dict', out.strip() == "'%s'" % TRACK,
        out.strip()[:200])
  out, code = runOther(*ctl, 'play-pause')
  check('2. it calls PlayPause', player.called[-1:] == ['PlayPause'],
        (player.called, out.strip()[:200]))
  out, code = runOther(*ctl, 'status')
  check('2. ... and reads it paused', out.strip() == 'Paused',
        out.strip()[:200])
  out, code = runOther(*ctl, 'volume', '0.25')
  check('2. it sets the volume, a property set from outside',
        abs(player.loudness - 0.25) < 1e-9, (player.loudness, out))
  out, code = runOther(*ctl, 'volume')
  check('2. ... and reads it back', out.strip().startswith('0.25'),
        out.strip()[:200])
  out, code = runOther(*ctl, 'position')
  check('2. it reads the position, an int64 in microseconds',
        out.strip().startswith('42'), out.strip()[:200])
  out, code = runOther(*ctl, 'position', '10+')
  check('2. it seeks, an int64 in', ('Seek', 10000000) in player.called,
        (player.called, out.strip()[:200]))
  out, code = runOther(*ctl, 'next')
  check('2. it calls Next', player.called[-1:] == ['Next'],
        player.called)
  out, code = runOther(*ctl, 'open', 'file:///tmp/song.mp3')
  check('2. it calls OpenUri with a string',
        ('OpenUri', 'file:///tmp/song.mp3') in player.called,
        player.called)
check('2. nothing raised in the player', not raisedHere, raisedHere)

print('%d of %d checks pass' % (sum(checks), len(checks)), flush=True)
sys.exit(0 if all(checks) else 1)
