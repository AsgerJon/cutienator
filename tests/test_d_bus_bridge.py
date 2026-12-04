"""
TestDBusBridge tests D-Bus where no D-Bus runs, as on Windows and
macOS: a second program serves over the carrier and this one calls it,
reads and sets its properties and hears its signals, on a connection
never connected; and the translator of the desktop's notifications.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import subprocess
import sys
import threading
import time
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

#  The connection never connected, and the service of the second
#  program, by the process, so runs side by side do not meet.
BUS = 'cutienator-bridge-test-%d' % os.getpid()
SERVICE = 'org.cutienator.BridgeTest%d' % os.getpid()
NOTIFICATIONS = 'org.freedesktop.Notifications'


def _makeApp() -> Any:
  """Gives the QCoreApplication of the tests, made once."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    found = QCoreApplication(sys.argv[:1])
  return found


def _pumpUntil(done: Any, seconds: float = 5.0) -> None:
  """Runs Qt's loop until 'done()' or the seconds are gone."""
  from cutienator.QtCore import QCoreApplication
  began = time.time()
  while not done() and time.time() - began < seconds:
    QCoreApplication.processEvents()
    time.sleep(0.005)


class TestDBusBridge(BaseTest):
  """The carrier between two programs, and the translators."""

  @classmethod
  def setUpClass(cls) -> None:
    """The second program, serving, once it says it is ready."""
    _makeApp()
    here = os.path.dirname(os.path.abspath(__file__))
    cls.service = subprocess.Popen(
        (sys.executable, '-B', os.path.join(here, 'carrier_service.py'),
         BUS, SERVICE), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True)
    cls.lines = []  # type: List[str]
    reader = threading.Thread(target=cls._readService, daemon=True)
    reader.start()
    began = time.time()
    while 'READY' not in cls.lines and time.time() - began < 60:
      if cls.service.poll() is not None:
        break
      time.sleep(0.05)
    if 'READY' not in cls.lines:
      raise RuntimeError('The service did not start: %s' % cls.lines)

  @classmethod
  def _readService(cls) -> None:
    """Keeps each line the second program prints."""
    for line in cls.service.stdout:
      cls.lines.append(line.strip())

  @classmethod
  def tearDownClass(cls) -> None:
    """Has the second program end."""
    try:
      cls._notes().Quit()
    except Exception:
      pass
    try:
      cls.service.wait(10)
    except subprocess.TimeoutExpired:
      cls.service.kill()

  @staticmethod
  def _bus() -> Any:
    """The connection never connected."""
    from cutienator.QtDBus import QDBusConnection
    bus = QDBusConnection(BUS)
    assert not bus.isConnected()
    return bus

  @classmethod
  def _notes(cls) -> Any:
    """The object of the second program, as a QDBusInterface."""
    from cutienator.QtDBus import QDBusInterface
    return QDBusInterface(SERVICE, '/notes', 'org.cutienator.Notes',
                          cls._bus())

  def test_methods(self) -> None:
    """Every method of the other program, in exact types."""
    notes = self._notes()
    self.assertEqual(notes.Icons(), [(2, 1, b'\x01\x02'), (1, 1, b'\x03')])
    self.assertEqual(notes.GetServerInformation(),
                     ('cutienator', 'cutienator', '1', '1.2'))
    self.assertEqual(notes.Track().path(), '/org/cutienator/track/1')
    self.assertEqual(notes.TakeStruct(('hi', 3)), 'hi:3')
    self.assertEqual(notes.Notify('app', 0), 7)
    with self.assertRaises(TypeError):
      notes.TakeStruct(('hi', 300))
    with self.assertRaises(AttributeError):
      notes.NoSuchMethod()

  def test_context(self) -> None:
    """A slot asks QDBusContext about the call, answers with an error,
    and answers later, over the carrier."""
    from cutienator.QtDBus import QDBusInterface
    context = QDBusInterface(SERVICE, '/context', 'org.cutienator.Context',
                             self._bus())
    called, sender = context.Who().split(' ')
    self.assertEqual(called, 'True')
    self.assertTrue(sender.startswith(':carrier.'))
    with self.assertRaises(Exception) as caught:
      context.Fail()
    self.assertIn('not today', str(caught.exception))
    self.assertEqual(context.Later(41), 42)

  def test_adaptor(self) -> None:
    """The adaptor of a plain QObject, over the carrier."""
    from cutienator.QtDBus import QDBusInterface
    plain = QDBusInterface(SERVICE, '/plain', 'org.cutienator.Adapted',
                           self._bus())
    self.assertEqual(plain.Hello('x'), 'hi x from QObject')

  def test_call_and_async_call(self) -> None:
    """Qt's 'call' and 'asyncCall' with plain values, over the carrier:
    a reply, an error, and a pending call already complete."""
    from cutienator.QtDBus import QDBusMessage, QDBusPendingCallWatcher
    notes = self._notes()
    reply = notes.call('TakeStruct', ('hi', 3))
    self.assertEqual(reply.type(), QDBusMessage.MessageType.ReplyMessage)
    self.assertEqual(reply.arguments()[0].toString(), 'hi:3')
    failed = notes.call('NoSuchMethod')
    self.assertEqual(failed.type(), QDBusMessage.MessageType.ErrorMessage)
    got = []  # type: List[Any]
    watcher = QDBusPendingCallWatcher(notes.asyncCall('Notify', 'app', 0))
    watcher.finished.connect(lambda done: got.append(
        done.reply().arguments()[0].toUInt()))
    _pumpUntil(lambda: got)
    self.assertEqual(got[0][0], 7)

  def test_names(self) -> None:
    """The services there are, over the carrier: the other program's,
    by 'interface()' and by the bus; a watcher of services hears one
    come and go."""
    from cutienator.QtDBus import (QDBusConnection, QDBusInterface,
                                   QDBusServiceWatcher)
    bus = self._bus()
    names = bus.interface()
    self.assertIn(SERVICE, names.registeredServiceNames().value())
    self.assertIs(names.isServiceRegistered(SERVICE).value(), True)
    self.assertEqual(names.serviceOwner(SERVICE).value(), SERVICE)
    self.assertTrue(names.serviceOwner('org.nobody').error().isValid())
    dbus = QDBusInterface('org.freedesktop.DBus', '/org/freedesktop/DBus',
                          'org.freedesktop.DBus', bus)
    self.assertIn(SERVICE, dbus.ListNames())
    heard = []  # type: List[Any]
    watched = SERVICE + '.watched'
    watcher = QDBusServiceWatcher(
        watched, bus, QDBusServiceWatcher.WatchModeFlag.WatchForOwnerChange)
    watcher.serviceRegistered.connect(lambda name: heard.append(('+', name)))
    watcher.serviceUnregistered.connect(
        lambda name: heard.append(('-', name)))
    other = QDBusConnection(BUS + '-other')
    self.assertTrue(other.registerService(watched))
    self.assertTrue(other.unregisterService(watched))
    _pumpUntil(lambda: len(heard) >= 2)
    self.assertEqual(heard, [('+', watched), ('-', watched)])

  def test_call_with_callback(self) -> None:
    """Qt's 'callWithCallback' over the carrier: a method named as text,
    and the error method."""
    from cutienator.QtCore import QObject
    got = []  # type: List[Any]

    class Answers(QObject):
      """Takes the answers."""

      def onReply(self, text: str) -> None:
        got.append(text)

      def onError(self, error: Any) -> None:
        got.append(error.name())

    answers = Answers()
    notes = self._notes()
    self.assertTrue(notes.callWithCallback(
        'TakeStruct', [('hi', 3)], answers, '1onReply(QString)'))
    self.assertTrue(notes.callWithCallback(
        'NoSuchMethod', [], answers, '1onReply(QString)',
        '1onError(QDBusError)'))
    _pumpUntil(lambda: len(got) >= 2)
    self.assertEqual(got[0], 'hi:3')
    self.assertTrue(got[1].endswith('UnknownMethod'))

  def test_errors(self) -> None:
    """A method of the other program that fails, and no program."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtDBus._d_bus_fault import DBusFault
    with self.assertRaises(DBusFault) as caught:
      self._notes().Broken()
    self.assertIn('Failed', str(caught.exception))
    nobody = QDBusInterface('org.cutienator.Nobody', '/x', 'org.x.Y',
                            self._bus())
    with self.assertRaises(AttributeError):
      nobody.Anything()

  def test_properties(self) -> None:
    """Properties read and set; each set is announced."""
    notes = self._notes()
    changed = []  # type: List[Any]
    bus = self._bus()
    self.assertTrue(bus.connect(
        SERVICE, '/notes', 'org.freedesktop.DBus.Properties',
        'PropertiesChanged',
        lambda name, values, gone: changed.append((name, values))))
    self.assertEqual(notes.Volume, 0.5)
    notes.Volume = 0.25
    self.assertEqual(notes.Volume, 0.25)
    metadata = notes.Metadata
    self.assertEqual(metadata['mpris:length'], 180000000)
    self.assertEqual(metadata['mpris:trackid'].path(),
                     '/org/cutienator/track/1')
    self.assertEqual(metadata['xesam:artist'], ['Someone'])
    _pumpUntil(lambda: changed)
    self.assertEqual(changed[0], ('org.cutienator.Notes',
                                  {'Volume': 0.25}))

  def test_signals_and_later(self) -> None:
    """A signal of the other program heard; a call not waited for."""
    notes = self._notes()
    heard, answers = [], []  # type: List[Any], List[Any]
    self.assertTrue(self._bus().connect(
        SERVICE, '/notes', 'org.cutienator.Notes', 'noted',
        lambda number, app: heard.append((number, app))))
    notes.GetServerInformation.later(
        lambda *values: answers.append(values))
    self.assertEqual(answers, [])
    notes.Notify('from the test', 0)
    _pumpUntil(lambda: heard and answers)
    self.assertEqual(heard, [(7, 'from the test')])
    self.assertEqual(answers, [('cutienator', 'cutienator', '1', '1.2')])

  def test_notifications_translated(self) -> None:
    """The desktop's notifications where no D-Bus runs, with a backend
    put in the place of the system's."""
    from cutienator.QtDBus import QDBusInterface
    from cutienator.QtDBus._d_bus_translators import DBusTranslators
    translator = DBusTranslators.find(NOTIFICATIONS)
    shown = []  # type: List[Any]
    translator.setBackend(lambda *values: shown.append(values),
                          lambda number: shown.append(('closed', number)))
    try:
      notes = QDBusInterface(NOTIFICATIONS, '/org/freedesktop/'
                             'Notifications', NOTIFICATIONS, self._bus())
      number = notes.Notify('app', 0, '', 'Hello', 'Body', [], {}, 5000)
      self.assertIsInstance(number, int)
      self.assertEqual(shown, [(number, 'app', 'Hello', 'Body', 5000)])
      notes.CloseNotification(number)
      self.assertEqual(shown[-1], ('closed', number))
      self.assertEqual(notes.GetCapabilities(), ['body'])
      self.assertEqual(notes.GetServerInformation()[3], '1.2')
    finally:
      type(translator).__init__(translator)

  def test_notifications_of_the_system(self) -> None:
    """On Windows a toast, on macOS a notification of Notification
    Center, shown for real where no D-Bus runs."""
    if sys.platform not in ('win32', 'darwin'):
      self.skipTest('Linux shows notifications through D-Bus itself')
    from cutienator.QtDBus import QDBusConnection, QDBusInterface
    bus = QDBusConnection.sessionBus()
    if bus.isConnected():
      self.skipTest('D-Bus runs here: the real service answers')
    notes = QDBusInterface(NOTIFICATIONS, '/org/freedesktop/Notifications',
                           NOTIFICATIONS, bus)
    number = notes.Notify('cutienator', 0, '', 'cutienator',
                          'A test of the translator', [], {}, 3000)
    self.assertIsInstance(number, int)
    notes.CloseNotification(number)
