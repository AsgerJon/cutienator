"""
TestPairsAndErrors walks the pairs of a map as the serializers of Qt do, and
puts one in; asks what went wrong by the class all serializers are built on;
and has a serializer of a program answer the same. By hand: Charon has no
iterator that stands on anything, and no object of a class that leaves
something open.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import tempfile
from typing import Any, Dict
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QByteArrayView
from cutienator.QtCore import QCoreApplication
from cutienator.QtCore import QHash, QLibraryInfo, QVariant
from cutienator.occult import Rituals

from tests.asked_through_qt import AskedThroughQt
from tests.charon_test import CharonTest
from tests.compiled_cpp import compiled

if 'QtProtobuf' not in Rituals.getInstalledParts():
  raise SkipTest('QtProtobuf is not installed here')

from cutienator.QtProtobuf import QAbstractProtobufSerializer
from cutienator.QtProtobuf import QProtobufJsonSerializer, QProtobufMessage
from cutienator.QtProtobuf import QProtobufMessageDeleter
from cutienator.QtProtobuf import QProtobufRepeatedIterator
from cutienator.QtProtobuf import QProtobufSerializer

ERROR = QAbstractProtobufSerializer.Error
#  Makes a message and takes it from the pointer Qt gives it in.
BARE = """
#include <QtProtobuf/qprotobufmessage.h>
extern "C" Q_DECL_EXPORT void *make_message() {
  return QProtobufMessage::constructByName(
      QStringLiteral("google.protobuf.BytesValue")).release();
}
"""


class TestPairsAndErrors(AskedThroughQt, CharonTest):
  """QProtobufRepeatedIterator, QAbstractProtobufSerializer and
  QProtobufMessageDeleter."""

  @classmethod
  def setUpClass(cls) -> None:
    """The types of Qt need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  @staticmethod
  def pairs(walker: QProtobufRepeatedIterator) -> Dict[Any, Any]:
    """Walks to the end, and gives all that came."""
    found = {}  # type: Dict[Any, Any]
    while walker.hasNext():
      pair = walker.next()
      found[pair.property('key').value()] = pair.property('value').value()
    return found

  def test_walked(self) -> None:
    """Each pair of the map comes once, as a message with a key and a
    value."""
    for table, wanted in (
        (QHash[int, int]({1: 10, 2: 20, 3: 30}), {1: 10, 2: 20, 3: 30}),
        (QHash[int, str]({4: 'hay', 5: 'needle'}), {4: 'hay', 5: 'needle'}),
        (QHash[int, int](), {})):
      with self.subTest(wanted=wanted):
        walker = QProtobufRepeatedIterator.fromHash(table)
        self.assertTrue(walker.isValid())
        self.assertIs(walker.hasNext(), bool(wanted))
        self.assertEqual(self.pairs(walker), wanted)
        self.assertFalse(walker.hasNext())

  def test_put_in(self) -> None:
    """A new pair is empty, is filled, and lies in the map once it is
    pushed there, not before."""
    table = QHash[int, str]({1: 'hay'})
    walker = QProtobufRepeatedIterator.fromHash(table)
    for key, value in ((2, 'needle'), (3, 'pin')):
      pair = walker.addNext()
      self.assertIsInstance(pair, QProtobufMessage)
      self.assertTrue(pair.setProperty('key', QVariant(key)))
      self.assertTrue(pair.setProperty('value', QVariant(value)))
      self.assertNotIn(key, dict(table))
      walker.push()
      self.assertEqual(dict(table)[key], value)
    self.assertEqual(dict(table), {1: 'hay', 2: 'needle', 3: 'pin'})

  def test_nothing_to_walk(self) -> None:
    """One that stands on no map says so, where C++ ends the program, and
    so does one that is at the end."""
    plain = QProtobufRepeatedIterator()
    self.assertFalse(plain.isValid())
    for name in ('next', 'push', 'addNext'):
      with self.subTest(name=name):
        with self.assertRaises(RuntimeError):
          getattr(plain, name)()
    walker = QProtobufRepeatedIterator.fromHash(QHash[int, int]({1: 2}))
    walker.next()
    with self.assertRaises(RuntimeError):
      walker.next()

  def message(self, kind: str = 'Timestamp') -> QProtobufMessage:
    """Gives one of the messages everybody knows, or a moment in time."""
    place = QLibraryInfo.path(QLibraryInfo.LibraryPath.LibrariesPath)
    for name in ('libQt6ProtobufWellKnownTypes.so.6',
                 'libQt6ProtobufWellKnownTypes.6.dylib'):
      whole = os.path.join(place, name)
      if os.path.exists(whole):
        self.library = ctypes.CDLL(whole)
        return QProtobufMessage.constructByName('google.protobuf.' + kind)
    raise SkipTest('the library of known messages is not there')

  def test_what_went_wrong(self) -> None:
    """The same by the class both are built on as by their own: which error
    it was, and in words; and none after one that went well."""
    base = QAbstractProtobufSerializer
    #  Whatever is no JSON at all Qt takes for a text that is not whole.
    for kind, bad, wanted, good in (
        (QProtobufSerializer, b'\x7a\x03h', ERROR.UnexpectedEndOfStream,
         b'\x08\x05'),
        (QProtobufJsonSerializer, b'{"seconds"',
         ERROR.UnexpectedEndOfStream, b'{"seconds": "5"}'),
        (QProtobufJsonSerializer, b'[1]', ERROR.InvalidFormat,
         b'{"seconds": "5"}')):
      with self.subTest(kind=kind.__name__, bad=bad):
        one, message = kind(), self.message()
        self.takeForQts(one)
        self.assertFalse(one.deserialize(message, QByteArrayView(bad)))
        self.assertEqual(base.lastError(one), wanted)
        self.assertEqual(one.lastError(), wanted)
        self.assertNotEqual(base.lastErrorString(one), '')
        self.assertEqual(base.lastErrorString(one), one.lastErrorString())
        self.assertTrue(one.deserialize(message, QByteArrayView(good)))
        self.assertEqual(message.property('seconds').value(int), 5)
        self.assertEqual(base.lastError(one), ERROR.NULL)
        self.assertEqual(base.lastErrorString(one), '')

  def test_serializer_of_a_program(self) -> None:
    """What a program's own says went wrong comes back through Qt."""
    self.assertAsked(
        QAbstractProtobufSerializer,
        ('lastError', (), ERROR.InvalidHeader),
        ('lastError', (), ERROR.NULL),
        ('lastErrorString', (), 'no head'), ('lastErrorString', (), ''))

  def test_let_go_of(self) -> None:
    """A message that is handed to the deleter is there no more; none at
    all is no fault, as in C++. The bytes a message was given it shares with
    whom it has them of, for as long as it is there."""
    self.assertGoes(self.message('BytesValue'))

  def test_let_go_of_a_bare_one(self) -> None:
    """The same with one that hangs on no pointer of Qt's: C++ made it, and
    left it to whoever has it."""
    self.message()
    folder = tempfile.TemporaryDirectory()
    self.addCleanup(folder.cleanup)
    library = compiled(BARE, folder.name, 'QtProtobuf')
    library.make_message.restype = ctypes.c_void_p
    self.assertGoes(QProtobufMessage._cuteAt(library.make_message()))

  def assertGoes(self, one: QProtobufMessage) -> None:
    """Asserts that a message with bytes in it is there until the deleter is
    handed it, and is not there from then on."""
    held, let = QByteArray(b'needle'), QProtobufMessageDeleter()
    self.assertTrue(one.setProperty('value', QVariant(held)))
    self.assertFalse(held.isDetached())
    self.assertIsNone(let(None))
    self.assertFalse(held.isDetached())
    self.assertEqual(bytes(one.property('value').value()), b'needle')
    let(one)
    self.assertTrue(held.isDetached())
    with self.assertRaises(RuntimeError):
      one.property('value')
