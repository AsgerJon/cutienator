"""
TestValuesOfAnyType puts values of each type into a QVariant, and has Qt
make, copy, compare, write and remove them in memory by their QMetaType. By
hand: Charon has no memory to hand over.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import struct
from array import array
from typing import Any

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBitArray, QBuffer, QByteArray, QChar
from cutienator.QtCore import QDataStream, QDebug, QEasingCurve
from cutienator.QtCore import QIODevice, QJsonArray
from cutienator.QtCore import QJsonDocument, QJsonObject, QJsonValue, QLine
from cutienator.QtCore import QLineF, QList, QLocale, QMetaType
from cutienator.QtCore import QPartialOrdering, QPersistentModelIndex, QPoint
from cutienator.QtCore import QRegularExpression, QString, QStringListModel
from cutienator.QtCore import QUuid, QVariant, Qt

INT, TEXT = QMetaType.Type.Int.value, QMetaType.Type.QString.value
POINT = QMetaType.Type.QPoint.value


class TestValuesOfAnyType(BaseTest):
  """QVariant, QMetaType and QPartialOrdering."""

  def test_made_of_each(self) -> None:
    """A value of each type that Qt knows by itself comes back."""
    bits = QBitArray(5)
    bits.setBit(3)
    several = QJsonArray()
    several.append(QJsonValue(1.5))
    held = QJsonObject()
    held.insert('key', QJsonValue('word'))
    curve = QEasingCurve(QEasingCurve.Type.InOutBack)
    curve.setOvershoot(2.5)
    model = QStringListModel(['a', 'b'])
    place = QPersistentModelIndex(model.index(1, 0))
    number = QUuid('{12345678-1234-1234-1234-1234567890ab}')
    pattern = QRegularExpression('^a+$')
    for value, name, ask in (
        (QChar('x'), 'QChar', 'toChar'),
        (bits, 'QBitArray', 'toBitArray'),
        (several, 'QJsonArray', 'toJsonArray'),
        (held, 'QJsonObject', 'toJsonObject'),
        (QList[QVariant]([QVariant(1), QVariant('b')]), 'QVariantList',
         'toList'),
        (QLocale('da_DK'), 'QLocale', 'toLocale'),
        (pattern, 'QRegularExpression', 'toRegularExpression'),
        (QJsonValue('word'), 'QJsonValue', 'toJsonValue'),
        (number, 'QUuid', 'toUuid'),
        (QLine(1, 2, 3, 4), 'QLine', 'toLine'),
        (QLineF(1.5, 2, 3, 4), 'QLineF', 'toLineF'),
        (curve, 'QEasingCurve', 'toEasingCurve'),
        (QJsonDocument(held), 'QJsonDocument', 'toJsonDocument'),
        (place, 'QPersistentModelIndex', 'toPersistentModelIndex')):
      with self.subTest(name=name):
        one = QVariant(value)
        self.assertEqual(one.typeName(), name)
        self.assertFalse(one.isNull())
        self.assertEqual(getattr(one, ask)(), value)
    self.assertEqual(QVariant(place).toModelIndex(), model.index(1, 0))

  def test_text_of_none(self) -> None:
    """None is C++'s 'nullptr' for a text: a text with nothing in it."""
    one = QVariant(None)
    self.assertEqual((one.typeName(), one.toString()), ('QString', ''))

  def test_made_of_memory(self) -> None:
    """A type by its number, and memory that holds one."""
    one = QVariant()
    one.create(INT, array('i', [7]))
    self.assertEqual((one.typeName(), one.toInt()), ('int', (7, True)))
    one.create(POINT, struct.pack('ii', 3, 4))
    self.assertEqual(one.toPoint(), QPoint(3, 4))
    one.create(QMetaType(INT), array('i', [-5]))
    self.assertEqual(one.toInt(), (-5, True))
    one.create(QMetaType(TEXT), None)
    self.assertEqual((one.typeName(), one.toString()), ('QString', ''))
    with self.assertRaises(ValueError):
      one.create(POINT, b'1234')

  def test_put_into_memory(self) -> None:
    """What it holds, as another type, where the program says."""
    out = array('i', [0])
    self.assertTrue(QVariant('42').convert(INT, out))
    self.assertEqual(out[0], 42)
    self.assertFalse(QVariant('no number').convert(INT, out))
    both = array('d', [0.0])
    self.assertTrue(QVariant(3).convert(QMetaType.Type.Double.value, both))
    self.assertEqual(both[0], 3.0)

  def test_read(self) -> None:
    """Written into a stream, and read into another."""
    data = QByteArray()
    out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    QVariant(QPoint(1, 2)).save(out)
    QVariant('word').save(out)
    back = QDataStream(data, QIODevice.OpenModeFlag.ReadOnly)
    one = QVariant()
    one.load(back)
    self.assertEqual((one.typeName(), one.toPoint()),
                     ('QPoint', QPoint(1, 2)))
    one.load(back)
    self.assertEqual((one.typeName(), one.toString()), ('QString', 'word'))
    self.assertTrue(back.atEnd())

  def test_made_and_removed(self) -> None:
    """An object of a type by its number, made, copied, compared, removed."""
    kind = QMetaType(TEXT)
    first = QMetaType.create(TEXT)
    self.assertTrue(first)
    data = QByteArray()
    out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    #  A text is written as the number of its bytes and its letters.
    self.assertTrue(QMetaType.save(out, TEXT, first))
    self.assertEqual(bytes(data), b'\xff\xff\xff\xff')
    source = QByteArray(b'\0\0\0\x04\0a\0b')
    back = QDataStream(source, QIODevice.OpenModeFlag.ReadOnly)
    self.assertTrue(QMetaType.load(back, TEXT, first))
    second = QMetaType.create(TEXT, first)
    self.assertNotEqual(first, second)
    self.assertTrue(kind.equals(first, second))
    self.assertEqual(
        kind.compare(first, second),
        QPartialOrdering(Qt.partial_ordering.equivalent))
    empty = QMetaType.create(TEXT)
    self.assertFalse(kind.equals(first, empty))
    self.assertEqual(
        kind.compare(empty, first),
        QPartialOrdering(Qt.partial_ordering.less))
    self.assertEqual(QMetaType.compare(empty, first, TEXT), (True, -1))
    self.assertEqual(QMetaType.equals(first, second, TEXT), (True, 0))
    number = array('i', [0])
    self.assertFalse(QMetaType.convert(first, TEXT, number, INT))
    for each in (first, second, empty):
      QMetaType.destroy(TEXT, each)

  def test_made_where_the_program_says(self) -> None:
    """In memory of Python, for types of plain values."""
    where = array('i', [0, 0])
    self.assertTrue(QMetaType.construct(POINT, where, array('i', [5, 6])))
    self.assertEqual([*where], [5, 6])
    QMetaType.destruct(POINT, where)
    self.assertTrue(QMetaType.construct(POINT, where, None))
    self.assertEqual([*where], [0, 0])
    number, word = array('d', [2.5]), array('i', [0])
    self.assertTrue(QMetaType.convert(
        number, QMetaType.Type.Double.value, word, INT))
    self.assertEqual(word[0], 3)
    self.assertEqual(
        QMetaType(INT).compare(array('i', [1]), array('i', [2])),
        QPartialOrdering(Qt.partial_ordering.less))

  def test_said(self) -> None:
    """What a type and its values say in a line of a program."""
    self.assertEqual(self.said(lambda out: out << QMetaType(INT)),
                     'QMetaType(int)')
    point = array('i', [3, 4])
    self.assertEqual(
        self.said(lambda out: QMetaType(POINT).debugStream(out, point)),
        'QPoint(3,4)')
    self.assertEqual(
        self.said(lambda out: QMetaType.debugStream(out, point, POINT)),
        'QPoint(3,4)')

  @staticmethod
  def said(write: Any) -> str:
    """Gives what is written into a QDebug."""
    text = QByteArray()
    buffer = QBuffer(text)
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    out = QDebug(buffer)
    write(out)
    del out
    return bytes(buffer.data()).decode().strip()

  def test_orderings(self) -> None:
    """Made of each of the three orderings of Qt."""
    part, weak = Qt.partial_ordering, Qt.weak_ordering
    strong = Qt.strong_ordering
    less = QPartialOrdering(part.less)
    for same in (weak.less, strong.less):
      self.assertEqual(QPartialOrdering(same), less)
    self.assertTrue(QPartialOrdering(less) == part.less)
    self.assertFalse(QPartialOrdering(less) == part.greater)
    self.assertTrue(QPartialOrdering(less) != part.greater)
    self.assertFalse(less != part.less)
    self.assertTrue(less != QPartialOrdering(part.unordered))
    self.assertFalse(less != QPartialOrdering(weak.less))
    self.assertEqual(QPartialOrdering(strong.equal), part.equivalent)

  def test_compared(self) -> None:
    """What cannot be compared has no order."""
    unordered = QPartialOrdering(Qt.partial_ordering.unordered)
    self.assertEqual(
        QVariant.compare(QVariant(1), QVariant(QPoint())), unordered)
    self.assertEqual(
        QVariant.compare(QVariant(1), QVariant(2.5)),
        QPartialOrdering(Qt.partial_ordering.less))
    self.assertEqual(QString('a'), QVariant('a').toString())
