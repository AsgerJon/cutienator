"""
TestQTextTable asks each function of QTextTable what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMap, QVariant, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QTextCursor
from cutienator.QtGui import QTextDocument, QTextFrameFormat, QTextTable
from cutienator.QtGui import QTextTableCell, QTextTableFormat

from tests.charon_test import CharonTest


class TestQTextTable(CharonTest):
  """The functions of QTextTable."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextTable(QTextDocument())
    self.other = QTextTable(QTextDocument())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QTextTable::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QTextTable.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QTextTable.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextTable.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextTable.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QTextTable::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rows(self) -> None:
    """What 'rows' answers."""
    one, other = self.one, self.other
    #  int QTextTable::rows() const
    self.assertAnswer(one.rows(), 0)
    self.assertAnswer(other.rows(), 0)

  def test_columns(self) -> None:
    """What 'columns' answers."""
    one, other = self.one, self.other
    #  int QTextTable::columns() const
    self.assertAnswer(one.columns(), 1)
    self.assertAnswer(other.columns(), 1)

  def test_cell_at(self) -> None:
    """What 'cellAt' answers."""
    one, other = self.one, self.other
    #  QTextTableCell QTextTable::cellAt(int row, int col) const
    given = one.cellAt(2, 3)
    self.assertIs(type(given), QTextTableCell)
    given = other.cellAt(3, 5)
    self.assertIs(type(given), QTextTableCell)
    #  QTextTableCell QTextTable::cellAt(int position) const
    given = one.cellAt(2)
    self.assertIs(type(given), QTextTableCell)
    given = other.cellAt(3)
    self.assertIs(type(given), QTextTableCell)
    #  QTextTableCell QTextTable::cellAt(const QTextCursor &c) const
    given = one.cellAt(QTextCursor())
    self.assertIs(type(given), QTextTableCell)
    given = other.cellAt(QTextCursor())
    self.assertIs(type(given), QTextTableCell)

  def test_row_start(self) -> None:
    """What 'rowStart' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextTable::rowStart(const QTextCursor &c) const
    given = one.rowStart(QTextCursor())
    self.assertIs(type(given), QTextCursor)
    given = other.rowStart(QTextCursor())
    self.assertIs(type(given), QTextCursor)

  def test_row_end(self) -> None:
    """What 'rowEnd' answers."""
    one, other = self.one, self.other
    #  QTextCursor QTextTable::rowEnd(const QTextCursor &c) const
    given = one.rowEnd(QTextCursor())
    self.assertIs(type(given), QTextCursor)
    given = other.rowEnd(QTextCursor())
    self.assertIs(type(given), QTextCursor)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QTextTableFormat QTextTable::format() const
    given = one.format()
    self.assertIs(type(given), QTextTableFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.cellPadding(), 0.0)
    self.assertAnswer(given.borderCollapse(), False)
    self.assertAnswer(given.border(), 0.0)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isFrameFormat(), False)
    self.assertAnswer(given.isTableFormat(), False)
    given = other.format()
    self.assertIs(type(given), QTextTableFormat)
    self.assertAnswer(given.isValid(), False)
    self.assertAnswer(given.cellPadding(), 0.0)
    self.assertAnswer(given.borderCollapse(), False)
    self.assertAnswer(given.border(), 0.0)
    self.assertAnswer(
        given.borderBrush(), QBrush(QColor(0, 0, 0, 255), Qt.BrushStyle(0)))
    self.assertAnswer(
        given.borderStyle(), QTextFrameFormat.BorderStyle.BorderStyle_None)
    self.assertAnswer(given.isEmpty(), True)
    self.assertAnswer(given.type(), -1)
    self.assertAnswer(given.properties(), QMap[int, QVariant]({}))
    self.assertAnswer(given.propertyCount(), 0)
    self.assertAnswer(given.objectType(), 0)
    self.assertAnswer(given.isFrameFormat(), False)
    self.assertAnswer(given.isTableFormat(), False)

  def test_made(self) -> None:
    """What a new QTextTable answers."""
    #  QTextTable::QTextTable(QTextDocument *doc)
    doc3 = QTextDocument()
    made = QTextTable(doc3)
    doc4 = QTextDocument()
    made = QTextTable(doc4)
