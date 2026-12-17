"""
TestLedgerP142BusArrays tests what a QDBusArgument takes into an array, a map
and a structure of D-Bus. Before 2026-12-17 anything but the very type the
array was begun for ended the program inside the library of D-Bus, a plain 1
into an array of 'int' too (the ledger's P142). No bus is asked: a
QDBusArgument writes into a message of its own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import qint32, quint8, quint32
from cutienator.QtCore import QByteArray, QMetaType, QStringList, QVariant
from cutienator.QtDBus import QDBusArgument, QDBusObjectPath, QDBusVariant

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLedgerP142BusArrays(BaseTest):
  """Tests arrays, maps and structures of D-Bus being written."""

  #@ HELPERS

  @staticmethod
  def _type(kind: Any) -> QMetaType:
    """The type of Qt of a class, or of a name."""
    if isinstance(kind, str):
      return QMetaType.fromName(kind.encode())
    return QMetaType.fromType(kind)

  def _array(self, kind: Any, *values: Any) -> str:
    """The signature of an array with some values in it."""
    out = QDBusArgument()
    out.beginArray(self._type(kind))
    for value in values:
      out << value
    out.endArray()
    return out.currentSignature()

  #@ TESTS

  def test_numbers(self) -> None:
    """A plain number takes the size the array was begun for."""
    for kind, letter in ((int, 'i'), ('uchar', 'y'), ('short', 'n'),
                         ('ushort', 'q'), ('uint', 'u'), ('qlonglong', 'x'),
                         ('qulonglong', 't'), (float, 'd')):
      self.assertEqual(self._array(kind, 1, 2, 3), 'a' + letter)
    out = QDBusArgument()
    out.beginArray(QMetaType.Type.Int.value)
    out << 1
    out.endArray()
    self.assertEqual(out.currentSignature(), 'ai')
    for kind, number in (('uchar', 300), (int, 2 ** 40), ('uint', -1)):
      with self.assertRaises(OverflowError):
        self._array(kind, number)

  def test_others(self) -> None:
    """Each value where it belongs."""
    self.assertEqual(self._array(int, qint32(1)), 'ai')
    self.assertEqual(self._array(bool, True), 'ab')
    self.assertEqual(self._array(str, 'a', 'b'), 'as')
    self.assertEqual(
        self._array(QDBusObjectPath, QDBusObjectPath('/a')), 'ao')
    self.assertEqual(self._array(bytes, QByteArray(b'a')), 'aay')
    self.assertEqual(self._array(QStringList, QStringList(['a'])), 'aas')
    self.assertEqual(
        self._array(QDBusVariant, QDBusVariant(QVariant(1))), 'av')
    self.assertEqual(self._array(int), 'ai')

  def test_wrong(self) -> None:
    """Each value where it does not belong."""
    for kind, value in ((int, 'a'), (int, 2.5), (int, True),
                        (int, quint32(1)), ('qlonglong', qint32(1)),
                        (bool, 1), (str, 5), (str, QDBusObjectPath('/a')),
                        (QDBusObjectPath, '/a'), (bytes, 'a'),
                        (QDBusVariant, 1), (QStringList, 'a')):
      with self.assertRaises(TypeError, msg='%s %r' % (kind, value)):
        self._array(kind, value)

  def test_goes_on(self) -> None:
    """A refused value leaves the argument as it was."""
    out = QDBusArgument()
    out.beginArray(self._type(int))
    out << 1
    with self.assertRaises(TypeError):
      out << 'a'
    out << 2
    out.endArray()
    self.assertEqual(out.currentSignature(), 'ai')

  def test_map(self) -> None:
    """A map and its entries."""
    out = QDBusArgument()
    out.beginMap(self._type(str), self._type(int))
    with self.assertRaises(TypeError):
      out << 'a'
    for key, value in (('a', 1), ('b', 2)):
      out.beginMapEntry()
      with self.assertRaises(TypeError):
        out << 5
      out << key
      with self.assertRaises(TypeError):
        out.endMapEntry()
      out << value
      with self.assertRaises(TypeError):
        out << value
      out.endMapEntry()
    out.endMap()
    self.assertEqual(out.currentSignature(), 'a{si}')

  def test_inside(self) -> None:
    """Something begun inside of something else."""
    out = QDBusArgument()
    out.beginArray(self._type(QStringList))
    with self.assertRaises(TypeError):
      out.beginStructure()
    with self.assertRaises(TypeError):
      out.beginArray(self._type(int))
    out.beginArray(self._type(str))
    out << 'a'
    out.endArray()
    out.endArray()
    self.assertEqual(out.currentSignature(), 'aas')

  def test_structure(self) -> None:
    """A structure nothing names the types of takes all."""
    out = QDBusArgument()
    out.beginStructure()
    out << 5 << 'a' << True << 2.5 << quint8(3)
    out.beginArray(self._type(int))
    out << 1
    out.endArray()
    copied = QDBusArgument(out)
    del copied
    out << 'last'
    out.endStructure()
    self.assertEqual(out.currentSignature(), '(xsbdyais)')

  def test_variant(self) -> None:
    """'appendVariant' is held to it too."""
    out = QDBusArgument()
    out.beginArray(self._type(int))
    out.appendVariant(QVariant(5))
    with self.assertRaises(TypeError):
      out.appendVariant(QVariant('a'))
    out.endArray()
    self.assertEqual(out.currentSignature(), 'ai')
