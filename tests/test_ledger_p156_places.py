"""
TestLedgerP156Places tests the iterators and the references of QCborArray,
QCborMap, QJsonArray and QJsonObject, and the places their functions take
as numbers: a place the container has not is refused in Python, where C++
reads and writes without a look, and a reference or an iterator held while
its container changes or goes reads what stands at its place now. Cured by
hand on 2026-12-18 (the ledger's P156).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCborArray, QCborMap, QCborValue
from cutienator.QtCore import QCborValueConstRef, QJsonArray, QJsonDocument
from cutienator.QtCore import QJsonObject, QJsonValue, QJsonValueConstRef
from cutienator.QtCore import QJsonValueRef

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List


class TestLedgerP156Places(BaseTest):
  """Tests of places in the containers of CBOR and JSON."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cborArray(count: int = 4) -> QCborArray:
    """A QCborArray of 10, 11, and on."""
    out = QCborArray()
    for i in range(count):
      out.append(QCborValue(10 + i))
    return out

  @staticmethod
  def _cborMap(count: int = 4) -> QCborMap:
    """A QCborMap of 'k0': 10, 'k1': 11, and on."""
    out = QCborMap()
    for i in range(count):
      out.insert('k%d' % i, QCborValue(10 + i))
    return out

  @staticmethod
  def _jsonArray(count: int = 4) -> QJsonArray:
    """A QJsonArray of 10, 11, and on."""
    out = QJsonArray()
    for i in range(count):
      out.append(QJsonValue(10 + i))
    return out

  @staticmethod
  def _jsonObject(count: int = 4) -> QJsonObject:
    """A QJsonObject of 'k0': 10, 'k1': 11, and on."""
    out = QJsonObject()
    for i in range(count):
      out.insert('k%d' % i, QJsonValue(10 + i))
    return out

  def _all(self) -> List[Any]:
    """One container of each of the four classes."""
    return [self._cborArray(), self._cborMap(), self._jsonArray(),
            self._jsonObject()]

  @staticmethod
  def _read(it: Any) -> Any:
    """What an iterator stands at, as its class reads it."""
    if hasattr(type(it), 'value'):
      return it.value()
    return it[0]

  @staticmethod
  def _numbers(box: Any) -> List[int]:
    """The values of an array, as numbers."""
    return [box.at(i).toInteger() for i in range(box.size())]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE END AND PAST IT  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_end_reads_nothing(self) -> None:
    """At the end of each container an iterator reads nothing."""
    for box in self._all():
      for end in (box.end(), box.constEnd()):
        with self.assertRaises(IndexError):
          self._read(end)

  def test_end_is_compared_and_stepped(self) -> None:
    """The end is compared, copied and stepped as in C++."""
    for box in self._all():
      end = box.end()
      self.assertTrue(end == box.end())
      self.assertEqual(end - box.begin(), 4)
      self.assertEqual(self._read(end - 1).toInteger(), 13)
      far = box.begin() + 99
      self.assertEqual((far - 96 - 3) - box.begin(), 0)

  def test_extract_at_the_end(self) -> None:
    """'extract(end)' of a CBOR container is refused; C++ ended there."""
    for box in (self._cborArray(), self._cborMap()):
      for end in (box.end(), box.constEnd()):
        with self.assertRaises(IndexError):
          box.extract(end)
      self.assertEqual(box.size(), 4)

  def test_erase_at_the_end(self) -> None:
    """'erase(end)' is refused, and nothing is taken out."""
    for box in self._all():
      with self.assertRaises(IndexError):
        box.erase(box.end())
      self.assertEqual(box.size(), 4)

  def test_reading_past_the_end(self) -> None:
    """'it[j]' past the end or before the first is refused."""
    for box in (self._cborArray(), self._jsonArray(), self._jsonObject()):
      it = box.begin()
      self.assertEqual(it[3].toInteger(), 13)
      for j in (4, 99, -1, 2 ** 62):
        with self.assertRaises(IndexError):
          it[j]

  def test_insert_at_the_end(self) -> None:
    """'insert' before the end puts a value last; past it is refused."""
    for box, value in ((self._cborArray(), QCborValue(77)),
                       (self._jsonArray(), QJsonValue(77))):
      box.insert(box.end(), value)
      self.assertEqual(self._numbers(box), [10, 11, 12, 13, 77])
      with self.assertRaises(IndexError):
        box.insert(box.end() + 1, value)
      with self.assertRaises(IndexError):
        box.insert(box.begin() - 1, value)
      self.assertEqual(box.size(), 5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  ITERATORS OF ANOTHER OR NONE # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_iterator_of_another(self) -> None:
    """An iterator of another container is refused, with ValueError."""
    for box, other in zip(self._all(), self._all()):
      with self.assertRaises(ValueError):
        box.erase(other.begin())
      self.assertEqual(box.size(), 4)

  def test_iterator_of_none(self) -> None:
    """An iterator made with no container reads nothing."""
    for cls in (QCborArray.Iterator, QCborArray.ConstIterator,
                QJsonArray.iterator, QJsonArray.const_iterator):
      with self.assertRaises(IndexError):
        cls()[0]
    with self.assertRaises(IndexError):
      QCborMap.Iterator().value()
    with self.assertRaises(IndexError):
      QJsonObject.iterator(None, 0).key()
    with self.assertRaises(IndexError):
      QCborValueConstRef().toInteger()

  def test_iterator_of_a_copy(self) -> None:
    """A copy of an iterator stands where the one copied stands."""
    box = self._cborArray()
    it = box.begin() + 2
    copied = QCborArray.Iterator(it)
    self.assertEqual(copied[0].toInteger(), 12)
    end = QCborArray.Iterator(box.end())
    self.assertTrue(end == box.end())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELD WHILE THE CONTAINER CHANGES # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_held_while_emptied(self) -> None:
    """What is held in a container that is emptied reads nothing."""
    box = self._cborArray()
    it, ref = box.constBegin() + 3, box.begin()[3]
    box.clear()
    with self.assertRaises(IndexError):
      it[0]
    with self.assertRaises(IndexError):
      ref.toInteger()
    jbox = self._jsonArray()
    jref = jbox[3]
    jbox.removeLast()
    with self.assertRaises(IndexError):
      jref.toInt()

  def test_held_while_shortened(self) -> None:
    """A map iterator at a pair taken out reads nothing."""
    for box in (self._cborMap(), self._jsonObject()):
      it = box.begin() + 3
      box.remove('k3')
      with self.assertRaises(IndexError):
        it.value()
      with self.assertRaises(IndexError):
        it.key()

  def test_held_while_moved(self) -> None:
    """One whose place is still there reads what stands there now."""
    box = self._cborArray()
    ref = box.begin()[1]
    box.removeAt(0)
    self.assertEqual(ref.toInteger(), 12)
    jbox = self._jsonArray()
    jref = jbox[1]
    jbox.removeAt(0)
    self.assertEqual(jref.toInt(), 12)

  def test_held_while_copied_and_changed(self) -> None:
    """A copy that shared the data and went takes nothing with it."""
    box = self._cborArray()
    it, ref = box.begin(), box.constBegin()[2]
    copied = QCborArray(box)
    for i in range(200):
      box.append(QCborValue(100 + i))
    del copied
    gc.collect()
    self.assertEqual(it[0].toInteger(), 10)
    self.assertEqual(ref.toInteger(), 12)
    self.assertEqual(it[203].toInteger(), 299)

  def test_held_while_swapped(self) -> None:
    """After 'swap' one reads the container's new values at its place."""
    box = self._cborArray()
    ref = box.begin()[1]
    end = box.begin()[3]
    box.swap(self._cborArray(2))
    gc.collect()
    self.assertEqual(ref.toInteger(), 11)
    with self.assertRaises(IndexError):
      end.toInteger()

  def test_held_while_container_goes(self) -> None:
    """A reference holds its container, also in one line."""
    ref = self._jsonArray()[2]
    gc.collect()
    self.assertEqual(ref.toInt(), 12)
    data = b'[1, 2, 3]'
    self.assertEqual(QJsonDocument.fromJson(data).array()[1].toInt(), 2)
    it = self._cborArray().constBegin()
    gc.collect()
    self.assertEqual(it[3].toInteger(), 13)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REFERENCES MADE AND CHANGED  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_json_reference_made_out_of_range(self) -> None:
    """'QJsonValueRef(array, idx)' with no such place is refused at once."""
    box = self._jsonArray()
    self.assertEqual(QJsonValueRef(box, 3).toInt(), 13)
    for cls in (QJsonValueRef, QJsonValueConstRef):
      with self.assertRaises(IndexError):
        cls(box, 99)
      with self.assertRaises(IndexError):
        cls(None, 0)
      with self.assertRaises(IndexError):
        cls(self._jsonObject(), 4)

  def test_json_constructors_lend(self) -> None:
    """A container handed to a constructor stays Python's own."""
    box = self._jsonArray()
    it = QJsonArray.iterator(box, 1)
    ref = QJsonValueRef(box, 2)
    self.assertTrue(box.uglySide.isOwned())
    self.assertEqual(it[0].toInt() + ref.toInt(), 23)

  def test_place_written_by_hand(self) -> None:
    """A place written into a reference's member is looked at too."""
    ref = self._cborArray().begin()[0]
    ref.i = 99
    with self.assertRaises(IndexError):
      ref.toInteger()
    self.assertEqual(ref.i, 99)
    ref.i = 2
    self.assertEqual(ref.toInteger(), 12)
    jref = self._jsonArray()[0]
    jref.index = 99
    with self.assertRaises(IndexError):
      jref.toInt()

  def test_reference_inside_a_value(self) -> None:
    """One taken of another is made anew where that one stands."""
    box = QCborArray()
    box.append(QCborValue(QCborArray()))
    inner = box.begin()[0][2]
    self.assertTrue(inner.isUndefined())
    self.assertEqual(box.at(0).toArray().size(), 3)
    named = box.begin()[0]['x']
    self.assertTrue(named.isUndefined())
    self.assertTrue(box.at(0).isMap())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLACES AS NUMBERS  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_cbor_insert_by_number(self) -> None:
    """A place far past the end is no end of the program."""
    box = self._cborArray()
    box.insert(6, QCborValue(7))
    self.assertEqual(box.size(), 7)
    self.assertTrue(box.at(4).isUndefined())
    box.insert(-1, QCborValue(8))
    self.assertEqual(box.at(7).toInteger(), 8)
    with self.assertRaises(IndexError):
      box.insert(-3, QCborValue(9))
    with self.assertRaises(MemoryError):
      box.insert(2 ** 40, QCborValue(9))
    self.assertEqual(box.size(), 8)

  def test_json_insert_and_replace_by_number(self) -> None:
    """'insert' and 'replace' of a QJsonArray take its places alone."""
    box = self._jsonArray()
    box.insert(4, QJsonValue(14))
    box.replace(0, QJsonValue(9))
    self.assertEqual(self._numbers(box), [9, 11, 12, 13, 14])
    for place in (6, -1, -3):
      with self.assertRaises(IndexError):
        box.insert(place, QJsonValue(7))
    for place in (5, 99, -9):
      with self.assertRaises(IndexError):
        box.replace(place, QJsonValue(7))
    self.assertEqual(self._numbers(box), [9, 11, 12, 13, 14])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT WORKS AS BEFORE # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_walks(self) -> None:
    """The walks of the containers read every value, as before."""
    box = self._cborMap()
    pairs = [(k.toString(), v.toInteger()) for k, v in box.keyValueBegin()]
    self.assertEqual(pairs[0], ('k0', 10))
    self.assertEqual(len(pairs), 4)
    it, values = self._jsonArray().begin(), []
    for j in range(4):
      values.append(it[j].toInt())
    self.assertEqual(values, [10, 11, 12, 13])
    self.assertEqual([str(k) for k in self._jsonObject()][-1], 'k3')
