"""
TestLedgerP145Places tests the classes of Qt that hold elements as Python has
a list: 'len', a loop, '[]' with a place from the end, and IndexError for a
place that is not there. Before 2026-12-17 a QList alone had all of it: 'len'
of a QByteArray was refused, 'text[-1]' and 'text[99]' read memory that was
not the text's, 'for bit in QBitArray(2)' never ended, and a loop over a QDir
ended the program (the ledger's P145 and P149).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import itertools
import os
import sys
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.QtCore import QAnyStringView, QBitArray, QByteArray
from cutienator.QtCore import QByteArrayView, QCborArray, QCborMap
from cutienator.QtCore import QCborValue, QDir, QJsonDocument, QJsonValue
from cutienator.QtCore import QKeyCombination, QLatin1String, QList
from cutienator.QtCore import QModelRoleData, QModelRoleDataSpan, QString
from cutienator.QtCore import QStringView, QVariant
from cutienator.QtGui import QKeySequence, QVector2D, QVector3D, QVector4D
from cutienator.QtNetwork import QHostAddress
from cutienator.QtWidgets import QApplication
from cutienator.QtXml import QDomDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class TestLedgerP145Places(BaseTest):
  """Tests 'len', loops and '[]' of what holds elements."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance()
    if cls.app is None:
      cls.app = QApplication(sys.argv[:1])

  @staticmethod
  def _json(text: bytes) -> QJsonDocument:
    """A document of JSON."""
    return QJsonDocument.fromJson(QByteArray(text))

  @staticmethod
  def _over(one: Any) -> list:
    """A loop, which is stopped after a hundred."""
    return [*itertools.islice(iter(one), 100)]

  def _places(self, one: Any, elements: list) -> None:
    """Every way to an element, and past the last."""
    shown = type(one).__name__
    count = len(elements)
    self.assertEqual(self._over(one), elements, shown)
    self.assertEqual([one[i] for i in range(count)], elements, shown)
    self.assertEqual([one[i - count] for i in range(count)], elements, shown)
    for place in (count, count + 1, 10 ** 6, -count - 1, -10 ** 6):
      with self.assertRaises(IndexError, msg='%s %d' % (shown, place)):
        one[place]

  def _whole(self, one: Any, elements: list) -> None:
    """The same for a class with 'len', and an empty one."""
    self._places(one, elements)
    self.assertEqual(len(one), len(elements))
    self.assertEqual([*reversed(one)], [*reversed(elements)])
    self.assertTrue(one)

  #@ TESTS

  def test_texts(self) -> None:
    """Texts, bytes and views of them."""
    for one in (QByteArray(b'abc'), QByteArrayView(b'abc'), QString('abc'),
                QStringView('abc'), QLatin1String('abc')):
      self._whole(one, ['a', 'b', 'c'])
      for place in (-1, 3, 10 ** 6):
        with self.assertRaises(IndexError):
          one.at(place)
      self.assertEqual(one.at(2), 'c')
      self.assertIn('b', one)
    self.assertEqual(len(QAnyStringView('abc')), 3)

  def test_empty(self) -> None:
    """An empty one is false, as in Python."""
    for one in (QByteArray(), QByteArrayView(), QString(), QStringView(),
                QAnyStringView(), QLatin1String(), QBitArray(),
                QCborArray(), QCborMap(), QKeySequence(),
                self._json(b'[]').array(), self._json(b'{}').object()):
      self.assertEqual(len(one), 0, type(one).__name__)
      self.assertFalse(one, type(one).__name__)

  def test_bits(self) -> None:
    """A QBitArray, whose functions wrote past its end."""
    bits = QBitArray(3)
    bits.setBit(1)
    self.assertEqual(self._over(bits), [False, True, False])
    self.assertEqual(len(bits), 3)
    self.assertTrue(bool(bits[1]))
    self.assertTrue(bool(bits[-2]))
    for change in (bits.setBit, bits.clearBit, bits.toggleBit, bits.testBit,
                   bits.at, lambda place: bits.setBit(place, True)):
      for place in (-1, 3, 10 ** 9):
        with self.assertRaises(IndexError):
          change(place)
    with self.assertRaises(IndexError):
      bits[3]
    self.assertEqual(self._over(bits), [False, True, False])

  def test_numbers(self) -> None:
    """The vectors, and the bytes of an address."""
    self._whole(QVector2D(1.0, 2.0), [1.0, 2.0])
    self._whole(QVector3D(1.0, 2.0, 3.0), [1.0, 2.0, 3.0])
    self._whole(QVector4D(1.0, 2.0, 3.0, 4.0), [1.0, 2.0, 3.0, 4.0])
    x, y, z = QVector3D(1.0, 2.0, 3.0)
    self.assertEqual((x, y, z), (1.0, 2.0, 3.0))
    self.assertTrue(QVector3D())
    self._whole(QHostAddress('::1').toIPv6Address(), [0] * 15 + [1])

  def test_keys(self) -> None:
    """A QKeySequence."""
    keys = QKeySequence('Ctrl+A, B')
    self.assertEqual(len(keys), 2)
    both = self._over(keys)
    self.assertEqual(len(both), 2)
    self.assertIsInstance(both[0], QKeyCombination)
    self.assertEqual(keys[-1].key(), both[1].key())
    for place in (2, -3):
      with self.assertRaises(IndexError):
        keys[place]

  def test_roles(self) -> None:
    """A QModelRoleDataSpan."""
    role = QModelRoleData(5)
    span = QModelRoleDataSpan(role)
    self.assertEqual([each.role() for each in span], [5])
    self.assertEqual(len(span), 1)
    self.assertEqual(span[-1].role(), 5)
    with self.assertRaises(IndexError):
      span[1]

  def test_folder(self) -> None:
    """A QDir gives its names; past the last the program ended."""
    with tempfile.TemporaryDirectory() as name:
      for each in ('a', 'b'):
        with open(os.path.join(name, each), 'w'):
          pass
      folder = QDir(name)
      folder.setFilter(QDir.Filter.Files)
      self._places(folder, ['a', 'b'])
      self.assertTrue(QDir(os.path.join(name, 'none')))

  def test_bars(self) -> None:
    """The sets of the charts, which are true whatever they hold."""
    from cutienator.QtCharts import QBarSet, QBoxSet
    bars = QBarSet('a')
    self.assertTrue(bars)
    self.assertEqual(self._over(bars), [])
    bars.append(1.0)
    bars.append(2.0)
    self._places(bars, [1.0, 2.0])
    self.assertEqual(bars.at(7), 0.0)
    self._places(QBoxSet(1.0, 2.0, 3.0, 4.0, 5.0),
                 [1.0, 2.0, 3.0, 4.0, 5.0])

  def test_json(self) -> None:
    """JSON: arrays, objects, and a value that holds one."""
    document = self._json(b'[1, 2]')
    array = document.array()
    self.assertEqual(len(array), 2)
    self.assertEqual([each.toInt() for each in array], [1, 2])
    self.assertEqual(array[-1].toInt(), 2)
    for place in (2, 10 ** 6, -3):
      with self.assertRaises(IndexError):
        array[place]
    self.assertTrue(array.at(7).isUndefined())
    for one in (document, QJsonValue(array), self._json(b'[[1, 2]]')[0]):
      self.assertEqual([each.toInt() for each in self._over(one)], [1, 2])
    named = self._json(b'{"a": 1, "b": 2}')
    self.assertEqual(len(named.object()), 2)
    self.assertEqual([*reversed(named.object())], ['b', 'a'])
    for one in (named, QJsonValue(named.object()), named.object()):
      self.assertEqual(self._over(one), ['a', 'b'])
    with self.assertRaises(TypeError):
      iter(QJsonValue(5))

  def test_cbor(self) -> None:
    """CBOR, the same."""
    array = QCborArray.fromVariantList(
        QList[QVariant]([QVariant(1), QVariant(2)]))
    self.assertEqual(len(array), 2)
    self.assertEqual(array[-1].toInteger(), 2)
    with self.assertRaises(IndexError):
      array[2]
    self.assertTrue(array.at(2).isUndefined())
    self.assertEqual(
        [each.toInteger() for each in self._over(QCborValue(array))], [1, 2])
    mapped = QCborMap()
    mapped.insert('a', QCborValue(1))
    mapped.insert('b', QCborValue(2))
    self.assertEqual(len(mapped), 2)
    self.assertEqual([each.toString() for each in reversed(mapped)],
                     ['b', 'a'])
    self.assertEqual(len(self._over(QCborValue(mapped))), 2)
    with self.assertRaises(TypeError):
      iter(QCborValue(5))

  def test_nodes(self) -> None:
    """The lists of nodes of XML."""
    document = QDomDocument()
    document.setContent('<a x="1" y="2"><b/><c/></a>')
    root = document.documentElement()
    self.assertEqual(len(root.childNodes()), 2)
    self.assertEqual([each.nodeName() for each in root.childNodes()],
                     ['b', 'c'])
    self.assertEqual(len(root.attributes()), 2)
    self.assertEqual(sorted(each.nodeName() for each in root.attributes()),
                     ['x', 'y'])
