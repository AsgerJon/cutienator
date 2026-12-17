"""
TestLedgerP151BasedLists tests the classes Qt builds on a list, and the
places of a text that are not there: the ledger's P151 and P150.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc
import unittest
from typing import TYPE_CHECKING

from cutienator.QtCore import QAnyStringView, QBitArray, QByteArray
from cutienator.QtCore import QByteArrayView, QCborArray, QCborValue
from cutienator.QtCore import QDataStream, QIODevice, QItemSelection
from cutienator.QtCore import QItemSelectionModel, QItemSelectionRange
from cutienator.QtCore import QLatin1String, QList, QMetaType, QPoint
from cutienator.QtCore import QPointF, QRect, QString, QStringListModel
from cutienator.QtCore import QStringView, QVariant, QXmlStreamAttribute
from cutienator.QtCore import QXmlStreamAttributes, QXmlStreamReader
from cutienator.QtGui import QPainterPath, QPolygon, QPolygonF
from cutienator.occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


class TestLedgerP151BasedLists(unittest.TestCase):
  """QPolygon and five others are the lists they are in Qt, and a place or a
  count that is not there is refused."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CLASSES QT BUILDS ON A LIST  # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_polygon_is_a_list(self) -> None:
    """It is added to, read, changed and compared as one, and is a QPolygon
    still."""
    polygon = QPolygon([QPoint(1, 2), QPoint(3, 4)])
    self.assertIsInstance(polygon, QList[QPoint])
    polygon.append(QPoint(5, 6))
    polygon[0] = QPoint(0, 0)
    polygon << QPoint(7, 7)
    del polygon[1]
    self.assertEqual([*polygon], [QPoint(0, 0), QPoint(5, 6), QPoint(7, 7)])
    self.assertEqual((len(polygon), polygon[-1]), (3, QPoint(7, 7)))
    self.assertEqual(polygon.boundingRect(), QRect(0, 0, 8, 8))
    self.assertIs(type(polygon[0:2]), QList[QPoint])
    self.assertEqual(copy.copy(polygon), polygon)
    self.assertNotEqual(polygon, QPolygon())
    self.assertIs(type(QVariant(polygon).value()), QPolygon)
    self.assertEqual(str(QPolygon()), 'QPolygon([])')
    self.assertEqual(QMetaType.fromType(QPolygon).name(), 'QPolygon')
    self.assertEqual(polygon._getPartName(), 'QtGui')

  def test_what_a_polygon_is_made_of(self) -> None:
    """A list or any other row of points, and what Qt makes one of."""
    points = [QPointF(0, 0), QPointF(3, 4)]
    self.assertEqual([*QPolygonF(each for each in points)], points)
    self.assertEqual(QPolygonF(QPolygon([QPoint(3, 4)])), points[1:])
    self.assertEqual(len(QPolygon(QRect(0, 0, 2, 2))), 4)
    for wrong in (5, points):
      with self.assertRaises(TypeError):
        QPolygon(wrong)
    path = QPainterPath()
    path.addPolygon(points)
    self.assertEqual(path.elementCount(), 2)
    some = QList[QPolygonF]([QPolygonF(points)])
    self.assertIs(type(some[0]), QPolygonF)
    self.assertEqual(some[0], points)

  def test_a_class_of_a_program(self) -> None:
    """One built on QPolygon is made and changed as well."""
    class Own(QPolygon):
      """A polygon of a program."""

    own = Own([QPoint(1, 1)])
    own.append(QPoint(2, 2))
    self.assertEqual((len(own), len(Own())), (2, 0))

  def test_a_polygon_in_a_stream(self) -> None:
    """It is written and read as Qt does."""
    data, polygon = QByteArray(), QPolygon([QPoint(1, 2)])
    out = QDataStream(data, QIODevice.OpenModeFlag.WriteOnly)
    out << polygon
    back = QDataStream(data, QIODevice.OpenModeFlag.ReadOnly)
    self.assertEqual(back >> QPolygon, polygon)

  def test_a_selection(self) -> None:
    """An empty one can be made and filled with ranges, and read."""
    model = QStringListModel(['a', 'b', 'c', 'd'])
    chosen = QItemSelection()
    self.assertFalse(chosen)
    chosen.append(QItemSelectionRange(model.index(0, 0), model.index(1, 0)))
    chosen.select(model.index(3, 0), model.index(3, 0))
    self.assertEqual([(each.top(), each.bottom()) for each in chosen],
                     [(0, 1), (3, 3)])
    selecting = QItemSelectionModel(model)
    selecting.select(chosen, QItemSelectionModel.SelectionFlag.Select)
    self.assertEqual(len(selecting.selectedIndexes()), 3)
    self.assertEqual(len(selecting.selection()), 2)
    chosen.removeFirst()
    self.assertEqual(len(chosen.indexes()), 1)
    self.assertFalse(chosen.contains(model.index(0, 0)))
    self.assertEqual(QMetaType.fromType(QItemSelection).name(),
                     'QItemSelection')

  def test_attributes(self) -> None:
    """Those of an element are gone through, and added in each way."""
    reader = QXmlStreamReader('<a one="1" two="2"/>')
    reader.readNextStartElement()
    self.assertEqual({str(each.name()): str(each.value())
                      for each in reader.attributes()},
                     {'one': '1', 'two': '2'})
    self.assertEqual(reader.attributes(), reader.attributes())
    own = QXmlStreamAttributes()
    own.append('k', 'v')
    own.append(QXmlStreamAttribute('n', 'w'))
    own.append([QXmlStreamAttribute('m', 'x')])
    self.assertEqual((len(own), own.value('n')), (3, 'w'))
    own.remove(0)
    self.assertFalse(own.hasAttribute('k'))
    with self.assertRaises(TypeError):
      own.append(5)

  @unittest.skipUnless(
      'QtNfc' in Rituals.getInstalledParts(), 'QtNfc is not here')
  def test_a_message_of_records(self) -> None:
    """A QNdefMessage is filled and read record by record."""
    from cutienator.QtNfc import QNdefMessage, QNdefRecord
    record = QNdefRecord()
    record.setTypeNameFormat(QNdefRecord.TypeNameFormat.Mime)
    record.setType(QByteArray(b'text/plain'))
    record.setPayload(QByteArray(b'abc'))
    message = QNdefMessage([record])
    message.append(record)
    back = QNdefMessage.fromByteArray(message.toByteArray())
    self.assertEqual([bytes(each.payload()) for each in back],
                     [b'abc', b'abc'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLACES THAT ARE NOT THERE  # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refused(self, *calls: Callable) -> None:
    """Each call raises IndexError."""
    for number, call in enumerate(calls):
      with self.assertRaises(IndexError, msg=number):
        call()

  def test_texts_and_bytes(self) -> None:
    """The functions of the texts, the bytes and their views that Qt does not
    look in: each piece that is not there is refused, and those that are come
    as before."""
    for make in (QString, QByteArray, QStringView, QLatin1String,
                 QAnyStringView, lambda text: QByteArrayView(text.encode())):
      three = make('abc')
      self._refused(
          lambda: three.first(4), lambda: three.first(-1),
          lambda: three.last(4), lambda: three.sliced(4),
          lambda: three.sliced(-1), lambda: three.sliced(1, 3),
          lambda: three.chopped(4), lambda: three.slice(4),
          lambda: three.slice(2, 2), lambda: make('').front(),
          lambda: make('').back())
      self.assertEqual(self._textOf(three.first(2)), 'ab')
      self.assertEqual(self._textOf(three.last(2)), 'bc')
      self.assertEqual(self._textOf(three.sliced(3)), '')
      self.assertEqual(self._textOf(three.chopped(3)), '')
      three.slice(1, 1)
      self.assertEqual(self._textOf(three), 'b')
      if make not in (QString, QByteArray):
        self._refused(lambda: three.chop(2), lambda: three.truncate(2))

  @staticmethod
  def _textOf(some: Any) -> str:
    """Gives what a text or a row of bytes holds."""
    if isinstance(some, (QByteArray, QByteArrayView)):
      return bytes(some).decode()
    if isinstance(some, (str, QString)):
      return str(some)
    return some.toString()

  def test_pieces(self) -> None:
    """'[1:3]' gives what it gives of a str, and a view has none with a
    step."""
    text = 'abcdef'
    for piece in (slice(1, 3), slice(4, 99), slice(-2, None), slice(9, 12),
                  slice(None)):
      for make in (QString, QByteArray, QStringView):
        self.assertEqual(self._textOf(make(text)[piece]), text[piece])
      self.assertEqual(bytes(QByteArrayView(b'abcdef')[piece]),
                       b'abcdef'[piece])
    self.assertEqual(QString(text)[::-2], text[::-2])
    self.assertEqual(QByteArray(b'abcdef')[::-1], QByteArray(b'fedcba'))
    for view in (QStringView(text), QByteArrayView(b'abcdef')):
      with self.assertRaises(ValueError):
        view[::2]

  def test_a_piece_of_a_view_holds_it(self) -> None:
    """What nothing but the piece holds is read right after memory was
    used again."""
    text = 'abcdefgh' * 40
    pieces = [
        QByteArrayView(text.encode()).first(300),
        QByteArrayView(text.encode()).trimmed().left(300),
        QLatin1String(text).first(300), copy.copy(QLatin1String(text)),
        QLatin1String(text).sliced(8).sliced(8)]
    gc.collect()
    self._used = [QByteArray(b'z' * size) for size in range(8, 900, 8)]
    self.assertEqual([self._textOf(each) for each in pieces],
                     [text[:300], text[:300], text[:300], text, text[16:]])

  def test_bits_and_arrays(self) -> None:
    """A QBitArray is not written past its end, and a QCborArray takes out
    nothing that is not there."""
    bits = QBitArray(4)
    self._refused(lambda: bits.fill(True, 0, 99),
                  lambda: bits.fill(True, 3, 1))
    bits.fill(True, 1, 3)
    self.assertEqual([*bits], [False, True, True, False])
    self.assertEqual([*bits[2:]], [True, False])
    array, empty = QCborArray(), QCborArray()
    array.append(QCborValue(1))
    self._refused(
        lambda: array.removeAt(1), lambda: array.takeAt(-1),
        empty.removeFirst, empty.removeLast, empty.takeFirst, empty.takeLast)
    self.assertEqual(array.takeAt(0).toInteger(), 1)

  def test_points(self) -> None:
    """A point that is not there is neither read nor written, and as many
    numbers have to be there as the points need."""
    points = QPolygon([QPoint(1, 2), QPoint(3, 4)])
    self._refused(
        lambda: points.point(2), lambda: points.setPoint(2, 7, 8),
        lambda: points.setPoint(-1, QPoint(7, 8)),
        lambda: points.putPoints(-1, 1, [1, 2]),
        lambda: points.putPoints(0, 2, QPolygon(points), 1))
    for call in (lambda: points.putPoints(0, 2, [1, 2, 3]),
                 lambda: points.setPoints(3, [1, 2]),
                 lambda: points.putPoints(0, -1, [1, 2]),
                 lambda: QPolygon(3, [1, 2, 3, 4])):
      with self.assertRaises(ValueError):
        call()
    self.assertEqual([*points], [QPoint(1, 2), QPoint(3, 4)])
    points.putPoints(1, 2, [5, 6, 7, 8])
    self.assertEqual(points.point(2), (7, 8))


if __name__ == '__main__':
  unittest.main()
