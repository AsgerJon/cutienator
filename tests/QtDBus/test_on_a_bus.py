"""
TestOnABus joins a bus that this test runs itself, calls objects of this
program over it, hears their signals, and has them answer later or with an
error. By hand: Charon leaves what works on a bus to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import threading
from typing import Any
from unittest import SkipTest

from cutienator.cute import ClassInfo, Signal, Slot
from cutienator.occult import Rituals

if 'QtDBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtDBus is not installed here')

from cutienator.QtCore import QMetaMethod, QMetaType, QObject, QStringList
from cutienator.QtCore import QVariant
from cutienator.QtDBus import QDBus, QDBusAbstractInterface, QDBusConnection
from cutienator.QtDBus import QDBusContext, QDBusError, QDBusMessage
from cutienator.QtDBus import QDBusPendingCall, QDBusPendingCallWatcher
from cutienator.QtDBus import QDBusPendingReplyBase, QDBusServiceWatcher

from tests.bus_test import BusTest

HAY = 'org.charon.Hay'
BUS, BUS_PATH = 'org.freedesktop.DBus', '/org/freedesktop/DBus'
EXPORT = QDBusConnection.RegisterOption
WRONG = QDBusError.ErrorType


@ClassInfo({'D-Bus Interface': HAY})
class Stack(QObject, QDBusContext):
  """An object others call."""

  told = Signal(str)

  @Slot
  def Double(self, word: str) -> str:
    """Gives a word twice, and notes how it was called."""
    self.seen = (self.connection().name(), self.message().member(),
                 self.isDelayedReply(), self.calledFromDBus())
    return word * 2

  @Slot
  def Refuse(self, isKnown: bool) -> str:
    """Answers with an error, one Qt has a name for or one of its own."""
    if isKnown:
      self.sendErrorReply(WRONG.AccessDenied, 'not you')
    else:
      self.sendErrorReply('org.charon.No', 'not today')
    return 'never sent'

  @Slot
  def Later(self, word: str) -> str:
    """Keeps the call, to answer it later."""
    self.setDelayedReply(True)
    self.isLater = self.isDelayedReply()
    self.kept = self.connection(), QDBusMessage(self.message())
    return 'never sent'


class Ear(QObject):
  """Hears what comes."""

  def __init__(self) -> None:
    """Nothing yet."""
    super().__init__()
    self.heard, self.wrong = [], []  # type: Any

  @Slot(str)
  def hear(self, word: str) -> None:
    """Notes a word."""
    self.heard.append(word)

  @Slot(QDBusError)
  def refuse(self, error: QDBusError) -> None:
    """Notes an error."""
    self.wrong.append((error.name(), error.message()))


class TestOnABus(BusTest):
  """QDBusConnection, its interface, QDBusContext and calls."""

  __stands_for_machine__ = True

  def setUp(self) -> None:
    """An object that can be called at '/stack' of the second."""
    super().setUp()
    self.stack = Stack()
    options = EXPORT.ExportAllSlots | EXPORT.ExportAllSignals
    self.assertTrue(
        self.two.registerObject('/stack', self.stack, options))
    self.addCleanup(self.two.unregisterObject, '/stack')

  def call(self, name: str, *args: Any) -> QDBusMessage:
    """Gives a call of the object at the other end."""
    out = QDBusMessage.createMethodCall(
        self.two.baseService(), '/stack', HAY, name)
    out.setArguments([QVariant(each) for each in args])
    return out

  def answer(self, name: str, *args: Any) -> QDBusMessage:
    """Calls it, and gives the answer."""
    pending = self.one.asyncCall(self.call(name, *args), 30000)
    self.until(pending.isFinished)
    return pending.reply()

  def test_joined(self) -> None:
    """Who is on the bus, and who is not."""
    one, two = self.one, self.two
    self.assertTrue(one.isConnected() and two.isConnected())
    self.assertFalse(one.lastError().isValid())
    self.assertNotEqual(one.baseService(), two.baseService())
    self.assertIsInstance(one.internalPointer(), int)
    self.assertNotEqual(one.internalPointer(), two.internalPointer())
    none = QDBusConnection('charon none')
    self.assertIsNone(none.internalPointer())
    bad = QDBusConnection.connectToBus(
        'unix:path=%s/none' % self.folder, 'charon bad')
    self.assertFalse(bad.isConnected())
    self.assertTrue(bad.lastError().isValid())
    copy = QDBusConnection(one)
    copy.swap(none)
    #  A connection nobody has made has no name either.
    self.assertEqual((copy.name(), none.name()), ('', one.name()))
    self.assertFalse(copy.isConnected())
    self.assertTrue(none.isConnected())

  def test_left(self) -> None:
    """Who leaves the bus is not there for the others any more."""
    three = QDBusConnection.connectToBus(self.address, 'charon three')
    name, known = three.baseService(), self.one.interface()
    self.assertTrue(known.isServiceRegistered(name).value())
    three = None
    QDBusConnection.disconnectFromBus('charon three')
    self.assertFalse(QDBusConnection('charon three').isConnected())
    self.until(lambda: not known.isServiceRegistered(name).value())

  def test_buses_of_the_machine(self) -> None:
    """The two buses of a machine: here both are the one of this test."""
    self.assertTrue(self.one.registerService('org.charon.Machine'))
    self.addCleanup(self.one.unregisterService, 'org.charon.Machine')
    kind = QDBusConnection.BusType
    found = [QDBusConnection.systemBus()]
    for each in (kind.SessionBus, kind.SystemBus):
      name = 'charon by type %d' % each.value
      found.append(QDBusConnection.connectToBus(each, name))
      self.addCleanup(QDBusConnection.disconnectFromBus, name)
      self.assertEqual(found[-1].name(), name)
    for each in found:
      self.assertTrue(each.isConnected(), each.lastError().message())
      self.assertTrue(each.interface().isServiceRegistered(
          'org.charon.Machine').value())
    self.assertEqual(len({each.baseService() for each in found}), 3)
    known = '/etc/machine-id'
    if os.path.exists(known):
      with open(known) as file:
        self.assertEqual(bytes(QDBusConnection.localMachineId()).decode(),
                         file.read().strip())

  def test_objects(self) -> None:
    """One object at a place, with a name for what it can do or without."""
    one, first, second = self.one, QObject(), Stack()
    self.assertIsNone(one.objectRegisteredAt('/a'))
    self.assertTrue(one.registerObject('/a', first))
    self.assertIs(one.objectRegisteredAt('/a'), first)
    self.assertFalse(one.registerObject('/a', second))
    self.assertTrue(one.registerObject(
        '/a/b', 'org.charon.Other', second, EXPORT.ExportAllSlots))
    asked = QDBusMessage.createMethodCall(
        one.baseService(), '/a/b', 'org.charon.Other', 'Double')
    asked.setArguments([QVariant('x')])
    pending = self.two.asyncCall(asked)
    self.until(pending.isFinished)
    self.assertEqual(
        [each.value() for each in pending.reply().arguments()], ['xx'])
    third = QObject()
    self.assertTrue(one.registerObject('/a/c', 'org.charon.Third', third))
    self.assertIs(one.objectRegisteredAt('/a/c'), third)
    for path in ('/a/c', '/a/b', '/a'):
      one.unregisterObject(path)
      self.assertIsNone(one.objectRegisteredAt(path))

  def test_object_of_a_program_at_a_place(self) -> None:
    """What lies at a place is what was put there."""
    self.assertIs(self.two.objectRegisteredAt('/stack'), self.stack)

  def test_answered(self) -> None:
    """The one called knows who calls, and by which connection."""
    reply = self.answer('Double', 'hay')
    self.assertEqual(
        [each.value() for each in reply.arguments()], ['hayhay'])
    self.assertEqual(
        self.stack.seen, (self.two.name(), 'Double', False, True))
    self.assertFalse(self.stack.calledFromDBus())

  def test_refused(self) -> None:
    """An error comes to the caller in the place of an answer."""
    for isKnown, name, words in (
        (True, 'org.freedesktop.DBus.Error.AccessDenied', 'not you'),
        (False, 'org.charon.No', 'not today')):
      with self.subTest(isKnown=isKnown):
        reply = self.answer('Refuse', isKnown)
        self.assertEqual(reply.type(), QDBusMessage.MessageType.ErrorMessage)
        self.assertEqual((reply.errorName(), reply.errorMessage()),
                         (name, words))

  def test_answered_later(self) -> None:
    """The one called says that it will answer, and does so itself."""
    pending = self.one.asyncCall(self.call('Later', 'hay'), 30000)
    self.until(lambda: hasattr(self.stack, 'kept'))
    self.assertTrue(self.stack.isLater)
    self.assertFalse(pending.isFinished())
    connection, message = self.stack.kept
    self.assertTrue(
        connection.send(message.createReply([QVariant('at last')])))
    self.until(pending.isFinished)
    self.assertEqual(pending.reply().arguments()[0].value(), 'at last')

  def test_told_where_it_is_wanted(self) -> None:
    """An answer comes to a slot, and an error to another one."""
    ear = Ear()
    for args in (('Double', 'hay'), ('Refuse', False)):
      self.assertTrue(self.one.callWithCallback(
          self.call(*args), ear, '1hear(QString)', '1refuse(QDBusError)'))
      self.until(lambda: ear.heard or ear.wrong)
      if args[0] == 'Double':
        self.assertEqual((ear.heard, ear.wrong), (['hayhay'], []))
        del ear.heard[:]
    self.assertEqual(
        (ear.heard, ear.wrong), ([], [('org.charon.No', 'not today')]))

  def test_watched(self) -> None:
    """Who watches a call hears of its end, or waits for it."""
    asked = QDBusMessage.createMethodCall(BUS, BUS_PATH, BUS, 'GetId')
    one, told = QDBusPendingCallWatcher(self.one.asyncCall(asked)), []
    one.finished.connect(told.append)
    one.waitForFinished()
    self.assertTrue(one.isFinished())
    self.assertFalse(one.isError())
    self.until(lambda: told)
    self.assertEqual(told, [one])
    self.assertTold(one, 'finished', one)
    copy = QDBusPendingCall(one)
    self.assertEqual(copy.reply().arguments()[0].value(),
                     one.reply().arguments()[0].value())
    base = QDBusPendingReplyBase()
    base.assign(copy)
    base.setMetaTypes(1, QMetaType(QMetaType.Type.QString.value))
    self.assertEqual(base.argumentAt(0).value(),
                     one.reply().arguments()[0].value())
    self.assertTrue(base.isValid())
    #  A number was wanted, and it is a text: that is an error.
    other = QDBusPendingReplyBase()
    other.assign(self.one.asyncCall(asked))
    other.setMetaTypes(1, QMetaType(QMetaType.Type.Int.value))
    other.waitForFinished()
    self.assertTrue(other.isError())

  def test_waited_for(self) -> None:
    """Who waits for a call goes on as soon as it is answered: here from
    beside the program, a moment later."""
    one = QDBusPendingCallWatcher(
        self.one.asyncCall(self.call('Later', 'hay'), 30000))
    self.until(lambda: hasattr(self.stack, 'kept'))
    connection, message = self.stack.kept
    reply = message.createReply([QVariant('at last')])
    late = threading.Timer(.2, connection.send, (reply,))
    self.assertFalse(one.isFinished())
    late.start()
    one.waitForFinished()
    self.assertTrue(one.isFinished())
    late.join(30)
    self.assertEqual(one.reply().arguments()[0].value(), 'at last')

  def test_signals_heard(self) -> None:
    """All of a kind, or only those that begin with a word."""
    one, all_, some = self.one, Ear(), Ear()
    place = (self.two.baseService(), '/stack', HAY, 'told')
    match = QStringList(['needle'])
    self.assertTrue(one.connect(*place, 's', all_, '1hear(QString)'))
    self.assertTrue(
        one.connect(*place, match, 's', some, '1hear(QString)'))
    with self.assertRaises(TypeError):
      one.connect(*place, 's', all_, '1none(QString)')
    for word in ('hay', 'needle'):
      self.stack.told.emit(word)
    self.until(lambda: len(all_.heard) == 2 and some.heard)
    self.assertEqual((all_.heard, some.heard),
                     (['hay', 'needle'], ['needle']))
    self.assertTrue(
        one.disconnect(*place, match, 's', some, '1hear(QString)'))
    self.assertFalse(
        one.disconnect(*place, match, 's', some, '1hear(QString)'))
    self.stack.told.emit('needle')
    self.until(lambda: len(all_.heard) == 3)
    self.assertEqual(some.heard, ['needle'])
    self.assertTrue(one.disconnect(*place, 's', all_, '1hear(QString)'))
    self.assertFalse(one.disconnect(*place, 's', all_, '1hear(QString)'))
    last = Ear()
    self.assertTrue(one.connect(*place, 's', last, '1hear(QString)'))
    self.stack.told.emit('needle')
    self.until(lambda: last.heard)
    self.assertEqual((len(all_.heard), len(some.heard)), (3, 1))
    self.assertTrue(one.disconnect(*place, 's', last, '1hear(QString)'))

  def test_interface_of_a_program(self) -> None:
    """A class of a program that stands for the bus itself."""

    class Bus(self.noting(QDBusAbstractInterface, 'connectNotify',
                          'disconnectNotify')):
      """Has one of its signals."""

      NameOwnerChanged = Signal(str, str, str)

    one, heard = Bus(BUS, BUS_PATH, BUS, self.one, None), []
    #  Qt finds no owner of the bus itself, and one of any other name.
    self.assertFalse(one.isValid())
    self.assertTrue(Bus(self.two.baseService(), '/stack', HAY, self.one,
                        None).isValid())
    self.assertEqual(one.timeout(), -1)
    one.setTimeout(9000)
    self.assertEqual(one.timeout(), 9000)
    self.assertFalse(one.isInteractiveAuthorizationAllowed())
    one.setInteractiveAuthorizationAllowed(True)
    self.assertTrue(one.isInteractiveAuthorizationAllowed())
    one.internalPropSet('hay', QVariant('stack'))
    self.assertEqual(one.internalPropGet('hay').value(), 'stack')
    self.assertFalse(one.internalPropGet('none').isValid())
    mode = QDBus.CallMode.Block
    for name, wanted in ((BUS, True), ('org.charon.None', False)):
      reply = one.internalConstCall(
          mode, 'NameHasOwner', [QVariant(name)])
      self.assertIs(reply.arguments()[0].value(), wanted)

    def hear(name: str, old: str, new: str) -> None:
      """Notes whose name it is."""
      heard.append((name, bool(old), bool(new)))

    one.NameOwnerChanged.connect(hear)
    self.assertNoted(one, 'connectNotify', 'QMetaMethod')
    self.assertTrue(self.two.registerService('org.charon.Come'))
    self.until(lambda: heard)
    self.assertEqual(heard, [('org.charon.Come', False, True)])
    one.NameOwnerChanged.disconnect(hear)
    self.assertNoted(one, 'disconnectNotify', 'QMetaMethod')
    self.assertTrue(self.two.unregisterService('org.charon.Come'))
    self.assertFalse(self.two.unregisterService('org.charon.Come'))

  def test_interface_of_the_bus(self) -> None:
    """The bus tells who has got a name, and who has lost it."""
    names = self.one.interface()
    came, gone, owned = [], [], []

    def change(name: str, old: str, new: str) -> None:
      """Notes a change of a name that is not a number."""
      if not name.startswith(':'):
        owned.append((name, old, new))

    calls = ((names.serviceRegistered, came.append),
             (names.NameLost, gone.append),
             (names.serviceUnregistered, gone.append),
             (names.serviceOwnerChanged, change))
    for signal, hear in calls:
      signal.connect(hear)
    #  Asked once more by hand: what is heard is heard once all the same.
    meta = names.metaObject()
    method = meta.method(meta.indexOfSignal('serviceRegistered(QString)'))
    self.assertEqual(bytes(method.name()), b'serviceRegistered')
    names.connectNotify(method)
    base = self.one.baseService()
    self.assertTrue(self.one.registerService('org.charon.Mine'))
    self.until(lambda: came and owned)
    self.assertEqual(came, ['org.charon.Mine'])
    self.assertEqual(owned, [('org.charon.Mine', '', base)])
    self.assertTrue(self.one.unregisterService('org.charon.Mine'))
    self.until(lambda: len(gone) == 2 and len(owned) == 2)
    self.assertEqual(gone, ['org.charon.Mine'] * 2)
    self.assertEqual(owned[1], ('org.charon.Mine', base, ''))
    #  Told that one has gone it looks, and finds that others still listen.
    names.disconnectNotify(method)
    self.assertTrue(self.one.registerService('org.charon.Mine'))
    self.addCleanup(self.one.unregisterService, 'org.charon.Mine')
    self.until(lambda: len(owned) == 3 and len(came) == 2)
    for signal, hear in calls:
      signal.disconnect(hear)
    for name, args in (
        ('serviceRegistered', ('a',)), ('serviceUnregistered', ('b',)),
        ('serviceOwnerChanged', ('a', 'b', 'c')), ('NameAcquired', ('d',)),
        ('NameLost', ('e',)), ('NameOwnerChanged', ('c', 'b', 'a'))):
      self.assertTold(names, name, *args)

  def test_call_that_failed(self) -> None:
    """The interface of the bus tells of a call that has gone wrong."""
    names, told = self.one.interface(), []

    def hear(error: QDBusError, message: QDBusMessage) -> None:
      """Notes both."""
      told.append((error.name(), error.message(), message.member()))

    names.callWithCallbackFailed.connect(hear)
    self.addCleanup(names.callWithCallbackFailed.disconnect, hear)
    names.callWithCallbackFailed.emit(
        QDBusError(WRONG.AccessDenied, 'not you'), self.call('Double'))
    self.until(lambda: told)
    self.assertEqual(told, [(
        'org.freedesktop.DBus.Error.AccessDenied', 'not you', 'Double')])

  def test_method_of_a_signal(self) -> None:
    """A signal of the interface of the bus, as Qt describes it."""
    method = QMetaMethod.fromSignal(self.one.interface().serviceRegistered)
    self.assertEqual(
        bytes(method.methodSignature()), b'serviceRegistered(QString)')

  def test_names_watched(self) -> None:
    """Of a name that is not watched any more nothing is heard."""
    one, heard = QDBusServiceWatcher(), []
    one.setConnection(self.one)
    for name in ('org.charon.A', 'org.charon.B'):
      one.addWatchedService(name)
    one.serviceRegistered.connect(heard.append)
    self.assertTrue(one.removeWatchedService('org.charon.A'))
    self.assertFalse(one.removeWatchedService('org.charon.A'))
    self.assertEqual([*one.watchedServices()], ['org.charon.B'])
    for name in ('org.charon.A', 'org.charon.B'):
      self.assertTrue(self.two.registerService(name))
      self.addCleanup(self.two.unregisterService, name)
    self.until(lambda: heard)
    self.assertEqual(heard, ['org.charon.B'])
