"""
TestServedByQt has an object written in C++ answer calls over D-Bus, as Qt
serves it itself, and asks its QDBusContext who calls while it does; and it
asks by hand what Qt asks of an interface and of an object that answers for
a whole tree. By hand: Charon leaves what works on a bus to it, and nothing
of Qt's own is a QDBusContext that a program could be handed.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
import tempfile
from typing import Any, List
from unittest import SkipTest

from cutienator.cute import Signal
from cutienator.occult import Rituals

for part in ('QtDBus', 'QtGui'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtCore import QEvent, QObject, QVariant
from cutienator.QtDBus import QDBusAbstractInterface, QDBusConnection
from cutienator.QtDBus import QDBusContext, QDBusError, QDBusMessage
from cutienator.QtDBus import QDBusVirtualObject
from cutienator.QtGui import QAction, QGuiApplication

from tests.asked_through_qt import AskedThroughQt
from tests.bus_test import BusTest
from tests.charon_test import CharonTest
from tests.compiled_cpp import compiled
from tests.noted_test import plain

BUS, BUS_PATH = 'org.freedesktop.DBus', '/org/freedesktop/DBus'
KIND = QDBusMessage.MessageType
#  An action that can be called over D-Bus: 'trigger' is a slot of it, which
#  says 'triggered' while the call is served. 'qt_metacast' is what moc
#  writes for a class that is a QDBusContext as well.
STACK = """
#include <QtGui/qaction.h>
#include <QtDBus/qdbuscontext.h>
#include <cstring>
class Stack : public QAction, public QDBusContext {
public:
  Stack() : QAction(nullptr) {}
  void *qt_metacast(const char *name) override {
    if (!std::strcmp(name, "QDBusContext"))
      return static_cast<QDBusContext *>(this);
    return QAction::qt_metacast(name);
  }
};
extern "C" Q_DECL_EXPORT void *make_stack(void **context) {
  Stack *one = new Stack;
  *context = static_cast<QDBusContext *>(one);
  return static_cast<QAction *>(one);
}
extern "C" Q_DECL_EXPORT void remove_stack(void *one) {
  delete static_cast<Stack *>(static_cast<QAction *>(one));
}
"""
#  A server that is told no place of its own, and somebody who comes to it.
SERVER = """
import os, time
from cutienator.QtCore import QCoreApplication, QObject
from cutienator.QtDBus import QDBusConnection, QDBusServer
app, above, came = QCoreApplication([]), QObject(), []
one = QDBusServer(above)
print(one.parent() is above, one.isConnected())
one.newConnection.connect(came.append)
peer = QDBusConnection.connectToPeer(one.address(), 'peer')
end = time.monotonic() + 30
while not came and time.monotonic() < end:
  app.processEvents()
print(peer.isConnected(), len(came))
place = dict(each.split('=') for each in
             one.address().partition(':')[2].split(','))
print(place.get('path', place.get('abstract')))
"""


def seen(one: Any) -> Any:
  """Gives what is compared of a thing that is handed over."""
  if isinstance(one, QDBusMessage):
    return one.path(), one.interface(), one.member()
  if isinstance(one, QDBusConnection):
    return one.name()
  return plain(one)


class Bus(QDBusAbstractInterface):
  """The bus itself, with one of its signals."""

  NameOwnerChanged = Signal(str, str, str)


class TestServedByQt(BusTest, AskedThroughQt, CharonTest):
  """QDBusContext, QDBusAbstractInterface and QDBusVirtualObject."""

  __needed_application__ = QGuiApplication

  @classmethod
  def begin(cls) -> None:
    """Starts the bus, and compiles the object where a compiler is."""
    super().begin()
    cls.library = None  # type: Any
    try:
      cls.library = compiled(STACK, cls.folder, 'QtDBus', 'QtGui')
    except SkipTest:
      return
    cls.library.make_stack.restype = ctypes.c_void_p
    cls.library.remove_stack.argtypes = [ctypes.c_void_p]

  def served(self, path: str = '/stack') -> Any:
    """Gives the object at a place of the second, and what stands for the
    QDBusContext it is."""
    if self.library is None:
      self.skipTest('no C++ is compiled here')
    place = ctypes.c_void_p()
    address = self.library.make_stack(ctypes.byref(place))
    self.addCleanup(self.library.remove_stack, address)
    one = QAction._cuteAt(address)
    self.assertTrue(self.two.registerObject(
        path, one, QDBusConnection.RegisterOption.ExportAllSlots))
    self.addCleanup(self.two.unregisterObject, path)
    return one, QDBusContext._cuteAt(place.value)

  def ask(self, path: str = '/stack') -> Any:
    """Calls 'trigger' of it from the first."""
    return self.one.asyncCall(QDBusMessage.createMethodCall(
        self.two.baseService(), path, '', 'trigger'), 30000)

  def test_who_calls(self) -> None:
    """While it answers it knows by which connection it was called, and by
    what message; before and after nobody does."""
    one, context = self.served()
    found = []  # type: List[Any]

    def look() -> None:
      """Asks all there is to ask."""
      message = context.message()
      found.append((
          context.calledFromDBus(), context.connection().name(),
          message.member(), message.path(), message.service(),
          message.type(), context.isDelayedReply()))

    one.triggered.connect(look)
    self.assertFalse(context.calledFromDBus())
    pending = self.ask()
    self.until(pending.isFinished)
    self.assertEqual(found, [(
        True, self.two.name(), 'trigger', '/stack', self.one.baseService(),
        KIND.MethodCallMessage, False)])
    self.assertEqual(pending.reply().type(), KIND.ReplyMessage)
    self.assertFalse(context.calledFromDBus())
    for name in ('connection', 'message', 'isDelayedReply'):
      with self.assertRaises(RuntimeError):
        getattr(context, name)()

  def test_refused(self) -> None:
    """It answers with an error, one Qt has a name for or one of its
    own."""
    denied = QDBusError.ErrorType.AccessDenied
    for path, given, wanted in (
        ('/own', ('org.charon.No', 'not today'),
         ('org.charon.No', 'not today')),
        ('/known', (denied, 'not you'),
         ('org.freedesktop.DBus.Error.AccessDenied', 'not you'))):
      with self.subTest(wanted=wanted[0]):
        one, context = self.served(path)
        one.triggered.connect(lambda: context.sendErrorReply(*given))
        pending = self.ask(path)
        self.until(pending.isFinished)
        reply = pending.reply()
        self.assertEqual(reply.type(), KIND.ErrorMessage)
        self.assertEqual(
            (reply.errorName(), reply.errorMessage()), wanted)

  def test_answered_later(self) -> None:
    """It says that it will answer later, and nobody hears of it until it
    does."""
    one, context = self.served()
    kept = []  # type: List[Any]

    def later() -> None:
      """Keeps what it needs for that."""
      context.setDelayedReply(True)
      kept.extend((context.isDelayedReply(), context.connection(),
                   QDBusMessage(context.message())))

    one.triggered.connect(later)
    pending = self.ask()
    self.until(lambda: kept)
    for _ in range(5):
      self.app.processEvents()
    self.assertFalse(pending.isFinished())
    isLater, connection, message = kept
    self.assertIs(isLater, True)
    self.assertTrue(
        connection.send(message.createReply([QVariant('at last')])))
    self.until(pending.isFinished)
    self.assertEqual(
        [each.value() for each in pending.reply().arguments()], ['at last'])

  def test_signals_of_the_bus(self) -> None:
    """An interface joins a signal of the bus as somebody begins to listen,
    and leaves it as he is done. Told both by hand, with nobody there, it
    is brought what the bus says just in between."""

    class Watch(QObject):
      """Counts what is brought to an object to be called."""

      count = 0

      def eventFilter(self, _: QObject, event: QEvent) -> bool:
        """Counts one."""
        self.count += event.type() == QEvent.Type.MetaCall
        return False

    one, other = [Bus(BUS, BUS_PATH, BUS, self.one, None) for _ in 'ab']
    self.takeForQts(one)
    base, watch, known = QDBusAbstractInterface, Watch(), []
    one.installEventFilter(watch)
    other.NameOwnerChanged.connect(lambda name, *_: known.append(name))
    meta = one.metaObject()
    signal = meta.method(
        meta.indexOfSignal('NameOwnerChanged(QString,QString,QString)'))
    self.assertTrue(signal.isValid())

    def come(*names: str) -> None:
      """Has names come to the bus, and waits until the other knows."""
      for name in names:
        self.assertTrue(self.two.registerService(name))
        self.addCleanup(self.two.unregisterService, name)
        self.until(lambda: name in known)

    come('org.charon.A', 'org.charon.B')
    self.assertEqual(watch.count, 0)
    #  Told so twice it is brought each once.
    base.connectNotify(one, signal)
    base.connectNotify(one, signal)
    come('org.charon.C', 'org.charon.D')
    self.until(lambda: watch.count >= 2)
    self.assertEqual(watch.count, 2)
    base.disconnectNotify(one, signal)
    #  It leaves a moment later, by a call of its own.
    self.until(lambda: watch.count == 3)
    come('org.charon.E', 'org.charon.F')
    self.assertEqual(watch.count, 3)

  def test_server_without_a_place(self) -> None:
    """Told no place it takes one in '/tmp', and whoever has its address
    comes to it. The program that asks has a folder of this test there, so
    that nothing is written in the one of the machine."""
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    within = ['unshare', '-Urm', 'sh', '-c',
              'mount --bind "$0" /tmp && exec "$@"', folder.name]
    try:
      subprocess.run(within + ['true'], check=True,
                     stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except (OSError, subprocess.CalledProcessError):
      self.skipTest('no program has a folder of its own for /tmp here')
    needed = [sys.executable, *(each for each in sys.path if each)]
    if any(os.path.realpath(each).startswith('/tmp/') for each in needed):
      self.skipTest('what the program needs is in the /tmp it does not see')
    #  Nor is any other place there that lies in '/tmp'.
    env = {name: word for name, word in os.environ.items()
           if '/tmp' not in word}
    env['PYTHONPATH'] = os.pathsep.join(needed[1:])
    done = subprocess.run(
        within + [sys.executable, '-B', '-c', SERVER], env=env, timeout=100,
        cwd=os.sep, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    self.assertEqual(done.returncode, 0, done.stderr[-2000:])
    *said, place = done.stdout.decode().split('\n')[:3]
    self.assertEqual(said, ['True True', 'True 1'])
    self.assertEqual(os.path.dirname(place), '/tmp')

  def test_tree_of_a_program(self) -> None:
    """An object that answers for all below a place is handed the message
    and the connection it came by, and is asked what is there."""
    message = QDBusMessage.createMethodCall(
        'org.charon.Hay', '/hay/stack', 'org.charon.Straw', 'Find')
    self.assertAsked(
        QDBusVirtualObject, ('introspect', ('/hay/stack',), '<node/>'),
        ('introspect', ('/',), ''),
        ('handleMessage', (message, self.one), True),
        ('handleMessage', (message, self.two), False), look=seen)
