"""
TestWhatAMessageHolds reads the values of a message that has come over a
bus of its own one after another, sends open files along, and joins two
programs with no bus between them. By hand: Charon leaves what works on a
bus, and what closes files, to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
from typing import Any
from unittest import SkipTest

from cutienator.cute import qint32, quint16
from cutienator.occult import Rituals

if 'QtDBus' not in Rituals.getInstalledParts():
  raise SkipTest('QtDBus is not installed here')

from cutienator.QtCore import QBuffer, QByteArray, QDebug, QIODevice
from cutienator.QtCore import QMetaType, QObject, QPoint, QVariant
from cutienator.QtDBus import QDBusArgument, QDBusConnection, QDBusError
from cutienator.QtDBus import QDBusMessage, QDBusMetaType, QDBusObjectPath
from cutienator.QtDBus import QDBusServer, QDBusSignature
from cutienator.QtDBus import QDBusUnixFileDescriptor, QDBusVirtualObject

from tests.bus_test import BusTest


class Reader(QDBusVirtualObject):
  """Takes every call at its place, and keeps what it holds."""

  def __init__(self) -> None:
    """Nothing yet."""
    super().__init__()
    self.values, self.places = [], []  # type: Any

  def introspect(self, path: str) -> str:
    """What it can do."""
    self.places.append(path)
    return '<interface name="org.charon.Read"/>'

  def handleMessage(self, message: QDBusMessage,
                    connection: QDBusConnection) -> bool:
    """Keeps the values, and says how many there are."""
    if message.interface() != 'org.charon.Read':
      return False
    self.values = [*message.arguments()]
    return connection.send(
        message.createReply([QVariant(len(self.values))]))


#  What Qt calls to write a type and to read it. It keeps both to the end.
HOW = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
CALLED = []  # type: Any
WRITE = HOW(lambda argument, place: CALLED.append(('write', place)))
READ = HOW(lambda argument, place: CALLED.append(('read', place)))


class BareError(ctypes.Structure):
  """An error as the library under Qt writes it: 'DBusError'."""

  _fields_ = [('name', ctypes.c_char_p), ('message', ctypes.c_char_p),
              ('flags', ctypes.c_uint), ('more', ctypes.c_void_p)]


class TestWhatAMessageHolds(BusTest):
  """QDBusArgument, QDBusUnixFileDescriptor, QDBusMetaType and more."""

  def setUp(self) -> None:
    """Who reads what is sent to '/read' of the second."""
    super().setUp()
    self.reader = Reader()
    self.assertTrue(self.two.registerVirtualObject(
        '/read', self.reader,
        QDBusConnection.VirtualObjectRegisterOption.SubPath))
    self.addCleanup(self.two.unregisterObject, '/read')
    self.addCleanup(self.reader.values.clear)

  def pipe(self) -> tuple:
    """Gives the two ends of a pipe, which are closed at the end."""
    ends = os.pipe()
    for each in ends:
      self.addCleanup(os.close, each)
    return ends

  def send(self, *values: Any) -> list:
    """Sends values, and gives them as they have come."""
    asked = QDBusMessage.createMethodCall(
        self.two.baseService(), '/read/below', 'org.charon.Read', 'Read')
    asked.setArguments([QVariant.fromValue(each) for each in values])
    pending = self.one.asyncCall(asked, 30000)
    self.until(pending.isFinished)
    reply = pending.reply()
    self.assertEqual(reply.type(), QDBusMessage.MessageType.ReplyMessage,
                     reply.errorMessage())
    self.assertEqual(reply.arguments()[0].value(), len(values))
    return self.reader.values

  def test_read_one_after_another(self) -> None:
    """Numbers of two sizes, a signature and an open file, in one piece."""
    back, front = self.pipe()
    held = QDBusUnixFileDescriptor(front)
    made = QDBusArgument()
    made.beginStructure()
    made << quint16(65535) << qint32(-7) << QDBusSignature('a{sv}')
    made << held
    made.endStructure()
    self.assertEqual(made.currentSignature(), '(qigh)')
    found = self.send(made)[0].value(QDBusArgument)
    self.assertIsInstance(found, QDBusArgument)
    self.assertEqual(found.currentSignature(), '(qigh)')
    found.beginStructure()
    self.assertEqual(found >> quint16, 65535)
    self.assertEqual(found >> qint32, -7)
    signature, file = QDBusSignature(), QDBusUnixFileDescriptor()
    self.assertFalse(found.atEnd())
    found >> signature >> file
    self.assertEqual(signature.signature(), 'a{sv}')
    self.assertTrue(file.isValid())
    self.assertNotEqual(file.fileDescriptor(), front)
    os.write(file.fileDescriptor(), b'needle')
    self.assertEqual(os.read(back, 10), b'needle')
    self.assertTrue(found.atEnd())
    found.endStructure()

  def test_described(self) -> None:
    """An object that takes every call says itself what it can do."""
    asked = QDBusMessage.createMethodCall(
        self.two.baseService(), '/read/below',
        'org.freedesktop.DBus.Introspectable', 'Introspect')
    pending = self.one.asyncCall(asked)
    self.until(pending.isFinished)
    self.assertIn('<interface name="org.charon.Read"/>',
                  pending.reply().arguments()[0].value())
    self.assertEqual(self.reader.places, ['/read/below'])

  def test_open_file(self) -> None:
    """It holds a file of its own that leads to the same place."""
    self.assertTrue(QDBusUnixFileDescriptor.isSupported())
    back, front = self.pipe()
    one = QDBusUnixFileDescriptor(front)
    self.assertTrue(one.isValid())
    own = one.fileDescriptor()
    self.assertNotIn(own, (back, front, -1))
    copy = QDBusUnixFileDescriptor(one)
    self.assertEqual(copy.fileDescriptor(), own)
    none = QDBusUnixFileDescriptor()
    self.assertFalse(none.isValid())
    none.swap(one)
    self.assertEqual((none.fileDescriptor(), one.fileDescriptor()),
                     (own, -1))
    os.write(none.fileDescriptor(), b'hay')
    self.assertEqual(os.read(back, 10), b'hay')
    one.setFileDescriptor(front)
    self.assertTrue(one.isValid())
    self.assertNotIn(one.fileDescriptor(), (own, front))
    #  No file is no change.
    before = one.fileDescriptor()
    one.setFileDescriptor(-1)
    self.assertEqual(one.fileDescriptor(), before)

  def test_file_given_and_taken(self) -> None:
    """A file that is given is closed by it, one that is taken is not."""
    _, front = self.pipe()
    number = os.dup(front)
    one = QDBusUnixFileDescriptor()
    one.giveFileDescriptor(number)
    self.assertEqual(one.fileDescriptor(), number)
    self.assertEqual(one.takeFileDescriptor(), number)
    self.assertFalse(one.isValid())
    os.fstat(number)
    one.giveFileDescriptor(number)
    other = os.dup(front)
    one.giveFileDescriptor(other)
    self.assertEqual(one.fileDescriptor(), other)
    with self.assertRaises(OSError):
      os.fstat(number)

  def test_type_of_a_program(self) -> None:
    """What stands for a type on the bus. One nobody has told of how it is
    written has a signature and is not written all the same."""
    kind = QMetaType(QMetaType.Type.QEasingCurve.value)
    self.assertIsNone(QDBusMetaType.typeToSignature(kind))
    QDBusMetaType.registerMarshallOperators(kind, None, None)
    self.assertIsNone(QDBusMetaType.typeToSignature(kind))
    QDBusMetaType.registerCustomType(kind, QByteArray(b'(ii)'))
    self.assertEqual(QDBusMetaType.typeToSignature(kind), '(ii)')
    room = ctypes.create_string_buffer(64)
    where = ctypes.addressof(room)
    self.assertFalse(QDBusMetaType.marshall(QDBusArgument(), kind, where))
    self.assertFalse(QDBusMetaType.demarshall(QDBusArgument(), kind, where))
    #  Qt calls the two functions it is told of, and hands them the place.
    QDBusMetaType.registerMarshallOperators(kind, *[
        ctypes.cast(each, ctypes.c_void_p).value for each in (WRITE, READ)])
    del CALLED[:]
    self.assertTrue(QDBusMetaType.marshall(QDBusArgument(), kind, where))
    self.assertEqual(CALLED, [('write', where)])
    self.assertTrue(QDBusMetaType.demarshall(QDBusArgument(), kind, where))
    self.assertEqual(CALLED, [('write', where), ('read', where)])

  def test_type_of_qt(self) -> None:
    """A point is written by its place in memory, and read into another."""
    kind = QMetaType(QMetaType.Type.QPoint.value)
    made, one, other = QDBusArgument(), QPoint(3, 4), QPoint()
    self.assertTrue(QDBusMetaType.marshall(
        made, kind, one.uglySide.getAddress()))
    self.assertEqual(made.currentSignature(), '(ii)')
    found = self.send(made)[0].value(QDBusArgument)
    self.assertTrue(QDBusMetaType.demarshall(
        found, kind, other.uglySide.getAddress()))
    self.assertEqual(other, one)

  def test_error_of_the_library(self) -> None:
    """An error as the library under Qt has it, taken over."""
    bare = BareError(b'org.charon.No', b'not today')
    one = QDBusError(ctypes.addressof(bare))
    self.assertTrue(one.isValid())
    self.assertEqual((one.name(), one.message(), one.type()),
                     ('org.charon.No', 'not today',
                      QDBusError.ErrorType.Other))
    empty = BareError()
    self.assertFalse(QDBusError(ctypes.addressof(empty)).isValid())

  def test_path_said(self) -> None:
    """How a path is written for who looks for a fault."""
    path, both = QDBusObjectPath('/hay/stack'), []
    for isBySelf in (True, False):
      data = QBuffer()
      data.open(QIODevice.OpenModeFlag.WriteOnly)
      line = QDebug(data)
      if isBySelf:
        path.__rlshift__(line)
      else:
        line << path
      del line
      both.append(bytes(data.data()))
    self.assertIn(b'/hay/stack', both[0])
    self.assertEqual(both[0], both[1])

  def test_with_no_bus(self) -> None:
    """Two that speak with one another, and nobody between them."""
    parent, come = QObject(), []
    server = QDBusServer('unix:path=%s/peer' % self.folder, parent)
    self.assertIs(server.parent(), parent)
    self.assertTrue(server.isConnected(), server.lastError().message())
    self.assertFalse(server.lastError().isValid())
    self.assertFalse(server.isAnonymousAuthenticationAllowed())
    server.setAnonymousAuthenticationAllowed(True)
    self.assertTrue(server.isAnonymousAuthenticationAllowed())

    def take(connection: QDBusConnection) -> None:
      """Keeps the other end."""
      come.append(QDBusConnection(connection))

    server.newConnection.connect(take)
    peer = QDBusConnection.connectToPeer(server.address(), 'charon peer')
    self.addCleanup(QDBusConnection.disconnectFromPeer, 'charon peer')
    self.until(lambda: come)
    self.until(peer.isConnected)
    there = QObject()
    there.setObjectName('needle')
    self.assertTrue(come[0].registerObject(
        '/there', there, QDBusConnection.RegisterOption.ExportAllProperties))
    asked = QDBusMessage.createMethodCall(
        '', '/there', 'org.freedesktop.DBus.Peer', 'Ping')
    pending = peer.asyncCall(asked, 30000)
    self.until(pending.isFinished)
    self.assertEqual(pending.reply().type(),
                     QDBusMessage.MessageType.ReplyMessage)
    del come[1:]
    server.newConnection.emit(self.one)
    self.assertEqual(come[1].name(), self.one.name())
    bad = QDBusServer('unix:path=%s/none/peer' % self.folder)
    self.assertFalse(bad.isConnected())
    self.assertTrue(bad.lastError().isValid())
