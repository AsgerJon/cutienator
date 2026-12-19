"""
TestLedgerP186MetaMemory tests the functions taking memory of Python that
Qt reads or writes as an object of a type it knows, as a container or as an
iterator, without a look. On his word of 2026-12-19 ("trusting only
addresses from Qt"), memory of Python is taken there only for a type of
plain values, of at least 'sizeOf()' bytes; for a type Qt copies, moves and
removes by code of its own, a container and an iterator, only an address
Qt gave is taken, as an int. An index past a container and a value removed
from an empty one are refused too. Cured by hand on 2026-12-19 (the
ledger's P186). What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
from typing import Tuple

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAssociativeIterable, QByteArray
from cutienator.QtCore import QDataStream, QGenericArgument, QIODevice
from cutienator.QtCore import QList, QMap, QMetaAssociation, QMetaObject
from cutienator.QtCore import QMetaSequence, QMetaType
from cutienator.QtCore import QSequentialIterable, QVariant
from cutienator.QtDBus import QDBusArgument, QDBusMetaType
from cutienator.QtGui import QPointingDeviceUniqueId
from cutienator.QtPositioning import QGeoCoordinate
from cutienator.QtQml import QJSPrimitiveValue

#  The numbers Qt gives the types: 'int', 'qlonglong' and 'QString'.
INT, LONG, TEXT = 2, 4, 10
#  Bytes no QString is made of.
WRONG = b'\xff' * 32


def number(value: int, size: int = 8) -> bytes:
  """The bytes of a whole number as C has it here."""
  return value.to_bytes(size, 'little', signed=True)


class TestLedgerP186MetaMemory(BaseTest):
  """Tests of memory handed to Qt as an object of a type it knows."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _list(values: list) -> Tuple[QMetaSequence, QVariant, int]:
    """What Qt knows of a QList<int> as a sequence, a QVariant holding
    one, and the address of the list Qt holds there."""
    box = QVariant(QList[int](values))
    return QMetaSequence.fromContainer(QList[int]), box, box.data()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TYPES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_plain_size(self) -> None:
    """Memory of a plain type holds 'sizeOf()' bytes of it."""
    kind = QMetaType(LONG)
    with self.assertRaises(ValueError):
      kind.create(memoryview(number(1))[:1])
    with self.assertRaises(ValueError):
      QMetaType.create(LONG, b'\x01')
    with self.assertRaises(ValueError):
      kind.equals(b'\x01', number(1))
    made = kind.create(number(-7))
    self.assertEqual(ctypes.c_longlong.from_address(made).value, -7)
    kind.destroy(made)

  def test_text_memory_refused(self) -> None:
    """Memory of Python is no QString, whatever its bytes."""
    kind = QMetaType(TEXT)
    with self.assertRaises(TypeError):
      kind.create(WRONG)
    with self.assertRaises(TypeError):
      kind.create(bytes(24))
    with self.assertRaises(TypeError):
      QVariant(kind, WRONG)
    with self.assertRaises(TypeError):
      kind.construct(bytearray(24), None)
    with self.assertRaises(TypeError):
      kind.destruct(bytearray(WRONG))

  def test_text_by_address(self) -> None:
    """A QString Qt made is handed on by its address."""
    kind = QMetaType(TEXT)
    made = kind.create(None)
    other = kind.create(made)
    self.assertEqual(QVariant(kind, made).toString(), '')
    self.assertIs(kind.equals(made, other), True)
    kind.destroy(made)
    kind.destroy(other)

  def test_destroy_python_refused(self) -> None:
    """Qt removes only what 'create' made: memory of Python is refused."""
    with self.assertRaises(TypeError):
      QMetaType(LONG).destroy(bytearray(8))
    QMetaType(LONG).destroy(None)

  def test_save_load(self) -> None:
    """A stream reads and writes as many bytes as the type has."""
    data = QByteArray()
    stream = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    with self.assertRaises(ValueError):
      QMetaType(LONG).save(stream, b'\x01')
    self.assertIs(QMetaType(LONG).save(stream, number(5)), True)
    reader = QDataStream(data, QIODevice.OpenModeFlag.ReadOnly)
    with self.assertRaises(ValueError):
      QMetaType(LONG).load(reader, bytearray(1))
    place = bytearray(8)
    self.assertIs(QMetaType(LONG).load(reader, place), True)
    self.assertEqual(int.from_bytes(place, 'little'), 5)

  def test_convert(self) -> None:
    """Qt converts into memory of a plain type, of its size."""
    five = number(5, 4)
    with self.assertRaises(TypeError):
      QMetaType.convert(QMetaType(INT), five, QMetaType(TEXT),
                        bytearray(24))
    with self.assertRaises(ValueError):
      QMetaType.convert(QMetaType(INT), five, QMetaType(LONG),
                        bytearray(4))
    with self.assertRaises(ValueError):
      QMetaType.convert(QMetaType(INT), five, QMetaType(LONG), None)
    place = bytearray(8)
    self.assertIs(
        QMetaType.convert(QMetaType(INT), five, QMetaType(LONG), place),
        True)
    self.assertEqual(int.from_bytes(place, 'little'), 5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONTAINERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_container_memory_refused(self) -> None:
    """A container is the address of one Qt made, never memory of
    Python, nor None."""
    sequence, box, where = self._list([1, 2, 3])
    with self.assertRaises(TypeError):
      sequence.size(WRONG)
    with self.assertRaises(TypeError):
      sequence.addValue(bytearray(WRONG), number(1, 4))
    with self.assertRaises(TypeError):
      sequence.clear(bytearray(WRONG))
    with self.assertRaises(ValueError):
      sequence.size(None)
    self.assertEqual(sequence.size(where), 3)

  def test_container_by_address(self) -> None:
    """A list Qt holds is read and grown through its address."""
    sequence, box, where = self._list([1, 2, 3])
    result = bytearray(4)
    sequence.valueAtIndex(where, 2, result)
    self.assertEqual(int.from_bytes(result, 'little'), 3)
    sequence.addValue(where, number(7, 4))
    self.assertEqual(sequence.size(where), 4)
    with self.assertRaises(ValueError):
      sequence.addValue(where, b'\x07')
    with self.assertRaises(ValueError):
      sequence.valueAtIndex(where, 0, bytearray(1))

  def test_index_far(self) -> None:
    """An index past the list, or below 0, is refused."""
    sequence, box, where = self._list([1, 2, 3])
    for index in (3, -1, 1 << 40):
      with self.assertRaises(IndexError):
        sequence.valueAtIndex(where, index, bytearray(4))
      with self.assertRaises(IndexError):
        sequence.setValueAtIndex(where, index, number(9, 4))
    sequence.setValueAtIndex(where, 0, number(9, 4))
    result = bytearray(4)
    sequence.valueAtIndex(where, 0, result)
    self.assertEqual(int.from_bytes(result, 'little'), 9)

  def test_remove_empty(self) -> None:
    """Nothing is removed from an empty list."""
    sequence, box, where = self._list([])
    for name in ('removeValueAtEnd', 'removeValueAtBegin', 'removeValue'):
      with self.assertRaises(IndexError):
        getattr(sequence, name)(where)
    sequence.addValue(where, number(4, 4))
    sequence.removeValueAtEnd(where)
    self.assertEqual(sequence.size(where), 0)

  def test_iterators_refused(self) -> None:
    """An iterator is the address of one Qt made."""
    sequence, box, where = self._list([1, 2, 3])
    first = sequence.begin(where)
    with self.assertRaises(TypeError):
      sequence.advanceIterator(bytearray(8), 1)
    with self.assertRaises(TypeError):
      sequence.compareIterator(first, bytearray(8))
    with self.assertRaises(ValueError):
      sequence.advanceIterator(None, 1)
    result = bytearray(4)
    sequence.valueAtIterator(first, result)
    self.assertEqual(int.from_bytes(result, 'little'), 1)
    sequence.destroyIterator(first)

  def test_association(self) -> None:
    """A map and its keys of QString are addresses Qt gave."""
    mapped = QMetaAssociation.fromContainer(QMap[str, str])
    box, key = QVariant(QMap[str, str]({'a': 'b'})), QVariant('a')
    with self.assertRaises(TypeError):
      mapped.containsKey(WRONG, key.constData())
    with self.assertRaises(TypeError):
      mapped.containsKey(box.constData(), WRONG)
    self.assertIs(mapped.containsKey(box.constData(), key.constData()),
                  True)

  def test_iterables(self) -> None:
    """An iterable of Qt stands on a container Qt made."""
    sequence = QMetaSequence.fromContainer(QList[int])
    with self.assertRaises(TypeError):
      QSequentialIterable(
          sequence, QMetaType.fromType(QList[int]), bytearray(WRONG))
    mapped = QMetaAssociation.fromContainer(QMap[str, str])
    with self.assertRaises(TypeError):
      QAssociativeIterable(
          mapped, QMetaType.fromType(QMap[str, str]), bytearray(WRONG))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GADGETS AND ARGUMENTS  # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_gadget_plain(self) -> None:
    """A gadget of plain values is read from memory of its size."""
    found = QMetaType.fromType(QPointingDeviceUniqueId).metaObject()
    prop = found.property(found.indexOfProperty('numericId'))
    with self.assertRaises(ValueError):
      prop.readOnGadget(b'\x01')
    self.assertEqual(prop.readOnGadget(number(42)).toLongLong()[0], 42)

  def test_gadget_with_addresses(self) -> None:
    """A gadget Qt copies by code of its own is no memory of Python."""
    meta = QMetaObject.staticMetaObject(QGeoCoordinate)
    prop = meta.property(meta.indexOfProperty('latitude'))
    with self.assertRaises(TypeError):
      prop.readOnGadget(WRONG)
    far = meta.method(meta.indexOfMethod('distanceTo(QGeoCoordinate)'))
    with self.assertRaises(TypeError):
      far.invokeOnGadget(bytearray(WRONG), QGeoCoordinate(56.0, 12.0))

  def test_generic_argument(self) -> None:
    """An argument by name holds an object of the type it names."""
    with self.assertRaises(ValueError):
      QGenericArgument('qlonglong', b'\x01')
    with self.assertRaises(TypeError):
      QGenericArgument('QString', WRONG)
    with self.assertRaises(TypeError):
      QGenericArgument('nonesuch', b'abc')
    with self.assertRaises(ValueError):
      QGenericArgument('int', None)
    QGenericArgument('QObject*', (ctypes.c_void_p * 1)())
    QGenericArgument('int', number(5, 4))

  def test_js_primitive(self) -> None:
    """A primitive value of QML reads its type from memory of its size."""
    with self.assertRaises(TypeError):
      QJSPrimitiveValue(QMetaType(TEXT), WRONG)
    with self.assertRaises(ValueError):
      QJSPrimitiveValue(QMetaType(INT), b'\x05')
    self.assertEqual(
        QJSPrimitiveValue(QMetaType(INT), number(5, 4)).toInteger(), 5)

  def test_dbus(self) -> None:
    """D-Bus writes a value of a type Qt copies from its address alone."""
    with self.assertRaises(TypeError):
      QDBusMetaType.marshall(QDBusArgument(), QMetaType(TEXT), WRONG)
