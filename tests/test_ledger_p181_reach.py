"""
TestLedgerP181Reach tests the functions of QtCore and QtGui that took a
number Qt reads as a place or a count without a look: a count Qt makes
room for and the system has not is refused with MemoryError, a base out of
2 to 36 with ValueError, a place there is none at with IndexError, and the
rows and columns of a model, which Qt counts in an int, with OverflowError
or Qt's own False. And the matchers that read a pattern Python had let go
of. Cured by hand on 2026-12-18 (the ledger's P181 and P182).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys

from worktoy.work_test import BaseTest

from cutienator.QtCore import QBitArray, QBuffer, QByteArray
from cutienator.QtCore import QByteArrayMatcher, QByteArrayView
from cutienator.QtCore import QCoreApplication, QIODevice, QLatin1String
from cutienator.QtCore import QLatin1StringMatcher, QLocale, QModelIndex
from cutienator.QtCore import QSortFilterProxyModel, QString
from cutienator.QtCore import QStringListModel, QVersionNumber
from cutienator.QtGui import QGuiApplication, QImage, QMatrix4x4
from cutienator.QtGui import QPainterPath, QStandardItem, QStandardItemModel
from cutienator.QtGui import QTextCursor, QTextDocument, QTextLayout
from cutienator.QtGui import QVector4D

#  The largest int, and a count of more bytes than a program of 64 bits
#  can reach, so that no system has room for them.
F = 2 ** 31 - 1
FAR = 2 ** 47


class TestLedgerP181Reach(BaseTest):
  """Tests of places and counts Qt reads without a look."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def _items(rows: int = 2, columns: int = 2) -> QStandardItemModel:
    """A model of rows by columns, with text."""
    model = QStandardItemModel(rows, columns)
    for row in range(rows):
      for column in range(columns):
        model.setItem(row, column, QStandardItem('%d%d' % (row, column)))
    return model

  @staticmethod
  def _table() -> tuple:
    """A text of 'ab' and a table of 2 by 2 in front of it."""
    text = QTextDocument()
    text.setPlainText('ab')
    return text, QTextCursor(text).insertTable(2, 2)

  @staticmethod
  def _stir() -> None:
    """Lets go of what nothing holds and writes over freed memory."""
    gc.collect()
    junk = [bytes([120]) * 64 for _ in range(2000)]
    junk += [('x' * 64) + str(i) for i in range(2000)]
    del junk

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  COUNTS QT MAKES ROOM FOR # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_text_counts_without_room(self) -> None:
    """A text of more letters than there is room for is refused."""
    with self.assertRaises(MemoryError):
      QString('ab').resize(FAR)
    with self.assertRaises(MemoryError):
      QString('ab').leftJustified(FAR)
    with self.assertRaises(MemoryError):
      QString('ab').repeated(FAR)
    with self.assertRaises(MemoryError):
      QString('ab').insert(FAR, 'x')
    with self.assertRaises(MemoryError):
      QString(FAR, 'a')
    with self.assertRaises(MemoryError):
      QString('%1').arg(5, FAR)

  def test_bytes_and_bits_without_room(self) -> None:
    """Bytes and bits of more than there is room for are refused."""
    with self.assertRaises(MemoryError):
      QByteArray(b'ab').fill('a', FAR)
    with self.assertRaises(MemoryError):
      QByteArray(b'ab').insert(1, FAR, 'x')
    with self.assertRaises(MemoryError):
      QByteArray(b'ab').repeated(FAR)
    with self.assertRaises(MemoryError):
      QBitArray(FAR * 8)

  def test_counts_with_room(self) -> None:
    """A count there is room for does as before."""
    text = QString('ab')
    text.resize(4, 'x')
    self.assertEqual(text, 'abxx')
    self.assertEqual(QString('ab').leftJustified(4, '.'), 'ab..')
    self.assertEqual(QString('ab').repeated(3), 'ababab')
    self.assertEqual(QByteArray(b'ab').repeated(2), QByteArray(b'abab'))
    self.assertEqual(QBitArray(9).size(), 9)

  def test_read_far_more_than_there_is(self) -> None:
    """Qt makes room for as many bytes as 'read' is asked for."""
    device = QBuffer()
    device.setData(QByteArray(b'abcd'))
    device.open(QIODevice.OpenModeFlag.ReadOnly)
    with self.assertRaises(MemoryError):
      device.read(FAR)
    self.assertEqual(device.read(99), QByteArray(b'abcd'))

  def test_digits_past_an_int(self) -> None:
    """A precision whose digits Qt cannot count in an int is refused."""
    with self.assertRaises(OverflowError):
      QString.number(1.5, 'f', F)
    with self.assertRaises(OverflowError):
      QByteArray.number(1.5, 'e', F)
    with self.assertRaises(OverflowError):
      QLocale().toString(1.5, 'f', F)
    with self.assertRaises(OverflowError):
      QString('%1').arg(1.5, 0, 'g', F)
    self.assertEqual(QString.number(1.5, 'f', 2), '1.50')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  BASES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_bases_out_of_two_to_thirty_six(self) -> None:
    """A base Qt divides by without a look is refused."""
    for base in (0, 1, 37):
      with self.assertRaises(ValueError):
        QString.number(5, base)
      with self.assertRaises(ValueError):
        QByteArray.number(5, base)
      with self.assertRaises(ValueError):
        QString().setNum(5, base)
    self.assertEqual(QString.number(255, 16), 'ff')
    self.assertEqual(QByteArray.number(35, 36), QByteArray(b'z'))

  def test_replace_a_count_below_zero(self) -> None:
    """Qt's 'QString::replace' takes no count below 0."""
    with self.assertRaises(ValueError):
      QString('abcd').replace(1, -1, 'x')
    with self.assertRaises(ValueError):
      QString('abcd').replace(1, -FAR, 'x')
    self.assertEqual(QString('abcd').replace(1, 2, 'x'), 'axd')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PLACES # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_colors_of_a_picture(self) -> None:
    """A picture has no color past its table of colors."""
    image = QImage(4, 4, QImage.Format.Format_ARGB32)
    with self.assertRaises(IndexError):
      image.color(0)
    indexed = QImage(4, 4, QImage.Format.Format_Indexed8)
    indexed.setColorCount(2)
    indexed.setColor(1, 0xff102030)
    self.assertEqual(indexed.color(1), 0xff102030)
    with self.assertRaises(IndexError):
      indexed.color(2)

  def test_rows_and_columns_of_a_matrix(self) -> None:
    """A matrix has four rows and four columns."""
    matrix = QMatrix4x4()
    for call in (lambda: matrix.row(4), lambda: matrix.column(-1),
                 lambda: matrix.setRow(F, QVector4D()),
                 lambda: matrix.setColumn(4, QVector4D()),
                 lambda: matrix(4, 0), lambda: matrix(0, -1)):
      with self.assertRaises(IndexError):
        call()
    self.assertEqual(matrix(3, 3), 1.0)

  def test_elements_of_a_path(self) -> None:
    """A path has no element past its last."""
    path = QPainterPath()
    path.lineTo(1, 1)
    with self.assertRaises(IndexError):
      path.elementAt(2)
    with self.assertRaises(IndexError):
      path.setElementPositionAt(9, 1, 1)
    with self.assertRaises(OverflowError):
      path.reserve(F)
    path.setElementPositionAt(1, 5, 6)
    self.assertEqual(path.elementAt(1).x, 5.0)

  def test_segments_below_zero(self) -> None:
    """A version has no segment below 0, and Qt gives 0 for one."""
    version = QVersionNumber(1, 2)
    self.assertEqual(version.segmentAt(-1), 0)
    self.assertEqual(version.segmentAt(-FAR), 0)
    self.assertEqual(version.segmentAt(1), 2)

  def test_matcher_far_from_the_end(self) -> None:
    """A place far below 0 starts from the first letter."""
    matcher = QLatin1StringMatcher(QLatin1String('ab'))
    self.assertEqual(matcher.indexIn(QLatin1String('xxab'), -F), 2)
    self.assertEqual(matcher.indexIn('xxab', -FAR), 2)
    self.assertEqual(matcher.indexIn('xxab', -1), -1)

  def test_sort_by_no_column(self) -> None:
    """A proxy sorts by no column below -1."""
    model = self._items()
    proxy = QSortFilterProxyModel()
    proxy.setSourceModel(model)
    with self.assertRaises(IndexError):
      proxy.sort(-2)
    proxy.sort(-1)
    proxy.sort(F)

  def test_line_after_its_layout(self) -> None:
    """A line takes columns while its layout is laid out alone."""
    layout = QTextLayout('abcd efgh')
    layout.beginLayout()
    line = layout.createLine()
    line.setNumColumns(5)
    layout.endLayout()
    self.assertEqual(line.textLength(), 5)
    with self.assertRaises(RuntimeError):
      line.setNumColumns(1)
    self.assertEqual(layout.engine().findItem(0, F), 0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MODELS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_rows_past_an_int(self) -> None:
    """Rows and columns past an int are refused."""
    model = self._items()
    with self.assertRaises(OverflowError):
      model.insertRows(0, F)
    with self.assertRaises(OverflowError):
      model.setRowCount(F)
    with self.assertRaises(OverflowError):
      model.setItem(F, 0, QStandardItem('x'))
    with self.assertRaises(OverflowError):
      model.setItem(2 ** 16, 2 ** 16, QStandardItem('x'))
    with self.assertRaises(OverflowError):
      model.setHorizontalHeaderItem(F, QStandardItem('h'))
    with self.assertRaises(OverflowError):
      QStandardItem('a').setChild(F, 0, QStandardItem('b'))
    with self.assertRaises(OverflowError):
      QStringListModel(['a']).insertRows(0, F)
    self.assertEqual(model.rowCount(), 2)

  def test_rows_below_zero(self) -> None:
    """A model has no fewer than 0 rows and 0 columns."""
    with self.assertRaises(ValueError):
      QStandardItemModel(-1, 2)
    with self.assertRaises(ValueError):
      QStandardItemModel(2, -1)

  def test_remove_past_the_end(self) -> None:
    """Rows that are not there are not removed: Qt's own False."""
    model = self._items()
    self.assertFalse(model.removeRows(F, 1))
    self.assertFalse(model.removeRows(1, F))
    self.assertFalse(model.removeRow(F))
    self.assertFalse(QStringListModel(['a']).removeRows(F, 1))
    self.assertFalse(QStringListModel(['a', 'b']).moveRows(
        QModelIndex(), F, 1, QModelIndex(), 0))
    self.assertTrue(model.removeRows(0, 1))
    self.assertEqual(model.rowCount(), 1)

  def test_model_functions_as_before(self) -> None:
    """Rows and columns there are taken as before."""
    model = self._items()
    self.assertTrue(model.insertRows(1, 2))
    self.assertEqual(model.rowCount(), 4)
    model.setItem(5, 3, QStandardItem('x'))
    self.assertEqual((model.rowCount(), model.columnCount()), (6, 4))
    self.assertEqual(model.item(5, 3).text(), 'x')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXT TABLES  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_remove_from_a_table(self) -> None:
    """Rows and columns of a text table past its end."""
    text, table = self._table()
    table.removeRows(1, F)
    self.assertEqual(table.rows(), 1)
    with self.assertRaises(IndexError):
      table.removeColumns(1, 5)
    self.assertEqual(table.columns(), 2)

  def test_split_into_less_than_one(self) -> None:
    """A cell is split into at least 1 row and 1 column."""
    text, table = self._table()
    for numbers in ((-1, 1), (1, -F), (0, 1)):
      with self.assertRaises(ValueError):
        table.splitCell(0, 0, *numbers)

  def test_resize_to_no_columns(self) -> None:
    """A table resized to no columns is removed, and the text stays."""
    text, table = self._table()
    table.resize(1, 0)
    self.assertEqual(text.toPlainText(), 'ab')

  def test_cells_past_an_int(self) -> None:
    """A table of more cells than an int holds is refused."""
    text, table = self._table()
    with self.assertRaises(OverflowError):
      table.insertRows(0, F)
    with self.assertRaises(OverflowError):
      table.appendColumns(F)
    with self.assertRaises(OverflowError):
      QTextCursor(text).insertTable(F, 2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  MATCHERS # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_latin1_matcher_holds_its_pattern(self) -> None:
    """A matcher holds the letters Qt has the address of alone."""
    matcher = QLatin1StringMatcher(QLatin1String(''.join(['a', 'b'])))
    other = QLatin1StringMatcher()
    other.setPattern(QLatin1String(''.join(['a', 'b'])))
    copied = QLatin1StringMatcher(QLatin1StringMatcher(QLatin1String(
        ''.join(['a', 'b']))))
    first = QLatin1StringMatcher(QLatin1String(''.join(['a', 'b'])))
    pattern = first.pattern()
    del first
    self._stir()
    again = QLatin1StringMatcher(pattern)
    self._stir()
    for each in (matcher, other, copied, again):
      self.assertEqual(each.indexIn(QLatin1String('xxab'), 0), 2)

  def test_copy_of_a_byte_matcher(self) -> None:
    """A copy of a byte matcher holds the bytes of the first."""
    copied = QByteArrayMatcher(QByteArrayMatcher(QByteArrayView(
        bytes([97, 98]))))
    self._stir()
    self.assertEqual(copied.indexIn(QByteArray(b'xxab'), 0), 2)
