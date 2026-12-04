"""
Check: what a Python service does in Qt's own ways over a real D-Bus,
with 'gdbus' as the other program. Run under a session bus of its own:

  QT_QPA_PLATFORM=offscreen PYTHONPATH=src taskset -c 7 \
    dbus-run-session -- python -B tests/d_bus_serving_check.py

1. QDBusContext: a slot asks who called, answers with an error, and
   answers later; outside a call, asking raises and does not crash.
2. Adaptors: QDBusAbstractAdaptor of a plain QObject and of an object
   of the program, put on the bus with 'ExportAdaptors', the default;
   the signals of the object relayed through its adaptor.
3. Qt's 'call' and 'asyncCall' with plain values, through a
   QDBusPendingCallWatcher.
4. A property with 'notify' sends 'PropertiesChanged' as its signal is
   emitted, with no setter called.
5. Qt's 'callWithCallback': a method named as text, with no '@Slot', a
   function, and the error method.

TestDBusServing runs it; the four-horsemen workflows run it on Linux.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import subprocess
import sys
import threading
import time
from typing import Any, List, Tuple

from cutienator.cute import Property, Signal, Slot
from cutienator.QtCore import QCoreApplication, QList, QObject, QTimer
from cutienator.QtCore import QVariant
from cutienator.QtDBus import (QDBus, QDBusAbstractAdaptor, QDBusConnection,
                               QDBusContext, QDBusInterface, QDBusMessage,
                               QDBusPendingCallWatcher)

checks = []
SERVICE = 'org.cutienator.Serving'


def check(name: str, ok: Any, info: Any = '') -> None:
  """Notes a check and prints it."""
  checks.append(bool(ok))
  print('%-4s %s %s' % ('ok' if ok else 'FAIL', name, info), flush=True)


#  What a slot raised while Qt's loop ran for the other program.
raisedHere = []


def pump(seconds: float) -> None:
  """Lets Qt's loop run for a time; what a slot raised is noted."""
  began = time.time()
  while time.time() - began < seconds:
    try:
      QCoreApplication.processEvents()
    except Exception as exception:
      raisedHere.append('%s: %s' % (type(exception).__name__, exception))
    time.sleep(0.01)


def runOther(*words: str) -> Tuple[Any, str]:
  """Runs the other program while Qt's loop runs here; gives its exit
  code and what it printed."""
  done = {}

  def run() -> None:
    result = subprocess.run(
        words, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=10)
    done['code'], done['out'] = result.returncode, result.stdout.strip()

  thread = threading.Thread(target=run)
  thread.start()
  while thread.is_alive():
    pump(0.02)
  pump(0.1)
  return done.get('code'), done.get('out', '')


def gdbus(path: str, method: str, *args: str) -> Tuple[Any, str]:
  """Calls a method of this program with 'gdbus'."""
  return runOther('gdbus', 'call', '--session', '--dest', SERVICE,
                  '--object-path', path, '--method', method, *args)


app = QCoreApplication([])
bus = QDBusConnection.sessionBus()
check('the session bus is there', bus.isConnected())
check('the service name is taken', bus.registerService(SERVICE))

#  1. QDBusContext.


class Context(QObject, QDBusContext,
              **{'D-Bus Interface': 'org.cutienator.Context'}):
  """Asks QDBusContext about the call it answers."""

  @Slot
  def Who(self) -> str:
    return '%s %s' % (self.calledFromDBus(), self.message().service())

  @Slot
  def Fail(self) -> str:
    self.sendErrorReply('org.cutienator.Error.Nope', 'not today')
    return 'not sent'

  @Slot
  def Later(self, number: int) -> int:
    self.setDelayedReply(True)
    connection, message = self.connection(), self.message()
    QTimer.singleShot(200, lambda: connection.send(message.createReply(
        QList[QVariant]([QVariant(number + 1)]))))
    return 0


context = Context()
check('1. outside a call, calledFromDBus is False',
      context.calledFromDBus() is False)
try:
  context.message()
  check('1. outside a call, message() raises RuntimeError', False)
except RuntimeError:
  check('1. outside a call, message() raises RuntimeError', True)
check('1. the object is on the bus', bus.registerObject(
    '/context', context, QDBusConnection.RegisterOption.ExportAllSlots))
code, out = gdbus('/context', 'org.cutienator.Context.Who')
check('1. the slot knows it was called over D-Bus, and by whom',
      code == 0 and "'True :1." in out, out)
code, out = gdbus('/context', 'org.cutienator.Context.Fail')
check('1. sendErrorReply reaches the caller',
      code != 0 and 'org.cutienator.Error.Nope' in out
      and 'not today' in out, out)
began = time.time()
code, out = gdbus('/context', 'org.cutienator.Context.Later', '41')
check('1. a reply sent later reaches the caller',
      code == 0 and '(42,)' in out and time.time() - began >= 0.2, out)

#  2. Adaptors.


class Host(QObject):
  """An object of the program, whose signal its adaptor relays."""
  pinged = Signal(str)


class Adaptor(QDBusAbstractAdaptor,
              **{'D-Bus Interface': 'org.cutienator.Adapted'}):
  """The adaptor, offering a method and the signal of its object."""
  pinged = Signal(str)

  @Slot
  def Hello(self, name: str) -> str:
    return 'hi %s from %s' % (name, type(self.parent()).__name__)


plain = QObject()
Adaptor(plain)
check('2. a plain QObject with an adaptor is on the bus',
      bus.registerObject('/plain', plain))
code, out = gdbus('/plain', 'org.cutienator.Adapted.Hello', 'x')
check('2. the adaptor of a plain QObject answers',
      code == 0 and 'hi x from QObject' in out, out)
host = Host()
adaptor = Adaptor(host)
adaptor.setAutoRelaySignals(True)
check('2. an object of the program with an adaptor is on the bus',
      bus.registerObject('/host', host))
code, out = gdbus('/host', 'org.cutienator.Adapted.Hello', 'y')
check('2. its adaptor answers', code == 0 and 'hi y from Host' in out, out)
code, out = runOther('gdbus', 'introspect', '--session', '--dest', SERVICE,
                     '--object-path', '/host')
check('2. the adaptor is described',
      'interface org.cutienator.Adapted' in out and 'Hello' in out
      and 'pinged' in out, out[:300])
seen = {}


def monitor() -> None:
  result = subprocess.run(
      ('timeout', '3', 'dbus-monitor', '--session',
       "type='signal',interface='org.cutienator.Adapted'"),
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
      universal_newlines=True)
  seen['out'] = result.stdout


watcher = threading.Thread(target=monitor)
watcher.start()
pump(1)
host.pinged.emit('relayed!')
while watcher.is_alive():
  pump(0.02)
check('2. a signal of the object goes out through its adaptor, once',
      seen.get('out', '').count('relayed!') == 1, seen.get('out', '')[-300:])

#  3. Qt's 'call' and 'asyncCall' with plain values.
dbus = QDBusInterface('org.freedesktop.DBus', '/org/freedesktop/DBus',
                      'org.freedesktop.DBus', bus)
reply = dbus.call('GetNameOwner', SERVICE)
check("3. call with a value", reply.type() == (
    QDBusMessage.MessageType.ReplyMessage)
      and reply.arguments()[0].toString().startswith(':'))
reply = dbus.call(QDBus.CallMode.Block, 'RequestName', 'org.cutienator.Two',
                  0)
check("3. call with a mode, an int made the 'uint' it takes",
      reply.type() == QDBusMessage.MessageType.ReplyMessage
      and reply.arguments()[0].toUInt()[0] == 1)
reply = dbus.call('GetNameOwner', QVariant(SERVICE))
check('3. call with a QVariant, as Qt takes it',
      reply.arguments()[0].toString().startswith(':'))
reply = dbus.call('NoSuchMethod', 1)
check('3. an unknown method is answered with an error',
      reply.type() == QDBusMessage.MessageType.ErrorMessage
      and reply.errorName().endswith('UnknownMethod'), reply.errorName())
try:
  dbus.call('GetNameOwner', 5)
  check('3. a value of the wrong type raises TypeError', False)
except TypeError:
  check('3. a value of the wrong type raises TypeError', True)
got = []  # type: List[Any]
pending = QDBusPendingCallWatcher(dbus.asyncCall('GetNameOwner', SERVICE))
pending.finished.connect(lambda done: got.append(
    done.reply().arguments()[0].toString()))
began = time.time()
while not got and time.time() - began < 5:
  pump(0.02)
check('3. asyncCall answers through a QDBusPendingCallWatcher',
      got and got[0].startswith(':'), got)

#  4. A property with 'notify'.


class Status(QObject, **{'D-Bus Interface': 'org.cutienator.Status'}):
  """A status that changes with no setter called."""
  statusChanged = Signal()

  def __init__(self) -> None:
    QObject.__init__(self)
    self.status = 'Stopped'

  @Property(str, notify=statusChanged)
  def PlaybackStatus(self) -> str:
    return self.status


status = Status()
check('4. an object with a notified property is on the bus',
      bus.registerObject('/status', status,
                         QDBusConnection.RegisterOption.ExportAllContents))
seen = {}


def watchChanged() -> None:
  result = subprocess.run(
      ('timeout', '3', 'dbus-monitor', '--session',
       "type='signal',member='PropertiesChanged',path='/status'"),
      stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
      universal_newlines=True)
  seen['out'] = result.stdout


watcher = threading.Thread(target=watchChanged)
watcher.start()
pump(1)
status.status = 'Playing'
status.statusChanged.emit()
while watcher.is_alive():
  pump(0.02)
out = seen.get('out', '')
check('4. PropertiesChanged goes out as the notify signal is emitted',
      'PlaybackStatus' in out and '"Playing"' in out, out[-400:])

#  5. 'callWithCallback'.
answered = []  # type: List[Any]


class Answers(QObject):
  """Takes the answers."""

  def onOwner(self, owner: str) -> None:
    answered.append(('method', owner))

  def onError(self, error: Any, message: Any) -> None:
    answered.append(('error', error.name()))


answers = Answers()
check('5. callWithCallback to a method named as text', dbus.callWithCallback(
    'GetNameOwner', QList[QVariant]([QVariant(SERVICE)]), answers,
    '1onOwner(QString)'))
check('5. ... to a function', dbus.callWithCallback(
    'GetNameOwner', [SERVICE], lambda owner: answered.append(
        ('function', owner))))
check('5. ... with an error method', dbus.callWithCallback(
    'GetNameOwner', ['org.nobody.here'], answers, '1onOwner(QString)',
    '1onError(QDBusError,QDBusMessage)'))
began = time.time()
while len(answered) < 3 and time.time() - began < 5:
  pump(0.02)
kinds = sorted(each[0] for each in answered)
check('5. each answer reached its callback',
      kinds == ['error', 'function', 'method'], answered)

check('nothing raised', not raisedHere, raisedHere)
print('%d of %d checks pass' % (sum(checks), len(checks)), flush=True)
sys.exit(0 if all(checks) else 1)
