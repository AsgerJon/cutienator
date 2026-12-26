"""
TestMessagesThatAreThere takes a message of the library of messages everybody
knows, which Qt brings along, and writes, reads and compares it. By hand:
Charon has no message to hand over, as Python makes no class of one.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import subprocess
import sys
from unittest import SkipTest

from cutienator.QtCore import QByteArray, QByteArrayView, QCoreApplication
from cutienator.QtCore import QLibraryInfo, QVariant
from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

if 'QtProtobuf' not in Rituals.getInstalledParts():
  raise SkipTest('QtProtobuf is not installed here')

from cutienator.QtProtobuf import ProtoTypeRegistrar
from cutienator.QtProtobuf import QAbstractProtobufSerializer
from cutienator.QtProtobuf import QProtobufMessage, QProtobufSerializer

NAME = 'google.protobuf.Timestamp'
#  Field 1, 'seconds', is 5; field 2, 'nanos', is 7.
WORDS = b'\x08\x05\x10\x07'
#  Field 15 is none of the message: three bytes, 'hay'.
MORE = b'\x7a\x03hay'
#  A program that has Qt remove a message, and then lets go of it.
LET_GO = '''
import ctypes, gc, sys
from cutienator.QtCore import QCoreApplication
from cutienator.QtProtobuf import QProtobufMessage, QProtobufMessageDeleter
app = QCoreApplication([])
library = ctypes.CDLL(sys.argv[1])
one = QProtobufMessage.constructByName('%s')
QProtobufMessageDeleter()(one)
try:
  one.property('seconds')
except RuntimeError:
  print('gone')
del one
gc.collect()
''' % NAME


class TestMessagesThatAreThere(BaseTest):
  """QProtobufMessage, its serializer, its deleter and the registrar."""

  @classmethod
  def setUpClass(cls) -> None:
    """The library lies beside those of Qt."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    place = QLibraryInfo.path(QLibraryInfo.LibraryPath.LibrariesPath)
    for name in ('libQt6ProtobufWellKnownTypes.so.6',
                 'libQt6ProtobufWellKnownTypes.6.dylib'):
      whole = os.path.join(place, name)
      if os.path.exists(whole):
        cls.library = ctypes.CDLL(whole)
        return
    raise SkipTest('the library of known messages is not there')

  def message(self, seconds: int = 0) -> QProtobufMessage:
    """Gives a new message, a moment in time."""
    out = QProtobufMessage.constructByName(NAME)
    self.assertIsNotNone(out)
    self.assertTrue(out.setProperty('seconds', QVariant(seconds)))
    return out

  def test_written_and_read(self) -> None:
    """By the message, and by the serializer: the bytes are the same."""
    one, two = self.message(5), self.message()
    self.assertTrue(one.setProperty('nanos', QVariant(7)))
    writer = QProtobufSerializer()
    self.assertEqual(bytes(one.serialize(writer)), WORDS)
    self.assertEqual(bytes(writer.serialize(one)), WORDS)
    self.assertTrue(two.deserialize(writer, QByteArrayView(WORDS)))
    self.assertEqual(
        (two.property('seconds').value(int),
         two.property('nanos').value(int)),
        (5, 7))
    third = self.message(9)
    self.assertTrue(writer.deserialize(third, QByteArrayView(WORDS)))
    self.assertEqual(third.property('seconds').value(int), 5)

  def test_same(self) -> None:
    """All that Qt compares, where the class of a message is not known, is
    what it has no field for."""
    one, two, three = [self.message(5) for _ in range(3)]
    writer = QProtobufSerializer()
    self.assertTrue(one == two)
    for each, data in ((one, MORE), (two, MORE), (three, b'\x7a\x01x')):
      self.assertTrue(each.deserialize(writer, QByteArrayView(data)))
    self.assertTrue(one == two)
    self.assertFalse(one != two)
    self.assertFalse(one == three)
    self.assertTrue(one != three)

  def test_not_known(self) -> None:
    """What a message has no field for is kept all the same."""
    one, writer = self.message(), QProtobufSerializer()
    self.assertEqual([*one.unknownFieldNumbers()], [])
    self.assertTrue(one.deserialize(writer, QByteArrayView(WORDS + MORE)))
    self.assertEqual([*one.unknownFieldNumbers()], [15])
    self.assertEqual(
        [bytes(each) for each in one.unknownFieldData(15)], [MORE])
    self.assertEqual([*one.unknownFieldData(14)], [])

  def test_wrong_bytes(self) -> None:
    """The serializer says what was wrong, until the next goes well."""
    one, writer = self.message(), QProtobufSerializer()
    errors = QAbstractProtobufSerializer.Error
    #  Before the first one Qt says this.
    self.assertEqual(writer.lastError(), errors.UnknownType)
    #  Three bytes are to follow, and there is one.
    self.assertFalse(
        writer.deserialize(one, QByteArrayView(b'\x7a\x03h')))
    self.assertEqual(writer.lastError(), errors.UnexpectedEndOfStream)
    self.assertNotEqual(writer.lastErrorString(), '')
    self.assertTrue(writer.deserialize(one, QByteArrayView(WORDS)))
    self.assertEqual(writer.lastError(), errors.NULL)

  def test_let_go_of(self) -> None:
    """A message goes by the deleter Qt has for all of them, once."""
    done = subprocess.run(
        [sys.executable, '-B', '-c', LET_GO, self.library._name],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
    self.assertEqual(
        (done.returncode, done.stdout.decode(errors='replace').split()),
        (0, ['gone']))

  def test_made_known(self) -> None:
    """What makes messages known is called once, when one is looked for."""
    called = []
    note = ctypes.CFUNCTYPE(None)(lambda: called.append(1))
    self.note = note
    one = ProtoTypeRegistrar(ctypes.cast(note, ctypes.c_void_p).value)
    self.assertIsNone(QProtobufMessage.constructByName('charon.None'))
    self.assertEqual(called, [1])
    copy = ProtoTypeRegistrar(one)
    self.assertIsNone(QProtobufMessage.constructByName('charon.None'))
    self.assertIsNotNone(copy)
    self.assertEqual(called, [1])
    #  Nothing at all would be called too (the ledger's P375).
    for nothing in (None, 0):
      with self.subTest(nothing=nothing):
        with self.assertRaises((TypeError, ValueError)):
          ProtoTypeRegistrar(nothing)
