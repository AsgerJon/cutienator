"""
TestQTextTableFormat asks each function of QTextTableFormat what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, Qt
from cutienator.QtGui import QGuiApplication, QTextLength, QTextTableFormat

from tests.charon_test import CharonTest


class TestQTextTableFormat(CharonTest):
  """The functions of QTextTableFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextTableFormat()
    self.other = QTextTableFormat()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QTextTableFormat::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)

  def test_columns(self) -> None:
    """What 'columns' answers."""
    one, other = self.one, self.other
    #  int QTextTableFormat::columns() const
    self.assertAnswer(one.columns(), 1)
    self.assertAnswer(other.columns(), 1)

  def test_column_width_constraints(self) -> None:
    """What 'columnWidthConstraints' answers."""
    one, other = self.one, self.other
    #  QList<QTextLength> QTextTableFormat::columnWidthConstraints() const
    self.assertAnswer(one.columnWidthConstraints(), QList[QTextLength]([]))
    self.assertAnswer(other.columnWidthConstraints(), QList[QTextLength]([]))

  def test_cell_spacing(self) -> None:
    """What 'cellSpacing' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableFormat::cellSpacing() const
    self.assertAnswer(one.cellSpacing(), 0.0)
    self.assertAnswer(other.cellSpacing(), 0.0)

  def test_cell_padding(self) -> None:
    """What 'cellPadding' answers."""
    one, other = self.one, self.other
    #  qreal QTextTableFormat::cellPadding() const
    self.assertAnswer(one.cellPadding(), 4.0)
    self.assertAnswer(other.cellPadding(), 4.0)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  Qt::Alignment QTextTableFormat::alignment() const
    self.assertAnswer(one.alignment(), Qt.Alignment(0))
    self.assertAnswer(other.alignment(), Qt.Alignment(0))

  def test_header_row_count(self) -> None:
    """What 'headerRowCount' answers."""
    one, other = self.one, self.other
    #  int QTextTableFormat::headerRowCount() const
    self.assertAnswer(one.headerRowCount(), 0)
    self.assertAnswer(other.headerRowCount(), 0)

  def test_border_collapse(self) -> None:
    """What 'borderCollapse' answers."""
    one, other = self.one, self.other
    #  bool QTextTableFormat::borderCollapse() const
    self.assertAnswer(one.borderCollapse(), True)
    self.assertAnswer(other.borderCollapse(), True)

  def test_set_columns(self) -> None:
    """What 'setColumns' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setColumns(int columns)
    one.setColumns(2)
    self.assertAnswer(one.columns(), 2)
    self.assertAnswer(one.propertyCount(), 7)
    other.setColumns(3)
    self.assertAnswer(other.columns(), 3)
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_column_width_constraints(self) -> None:
    """What 'setColumnWidthConstraints' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setColumnWidthConstraints(const
    #      QList<QTextLength> &constraints)
    one.setColumnWidthConstraints(
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type.FixedLength, 2.5),
                QTextLength(QTextLength.Type.PercentageLength, 40.0),
                QTextLength(QTextLength.Type.FixedLength, 2.5)]))
    self.assertAnswer(
        one.columnWidthConstraints(),
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type(1), 2.5),
                QTextLength(QTextLength.Type(2), 40.0),
                QTextLength(QTextLength.Type(1), 2.5)]))
    self.assertAnswer(one.propertyCount(), 7)
    other.setColumnWidthConstraints(
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type.PercentageLength, 40.0),
                QTextLength(QTextLength.Type.FixedLength, 2.5),
                QTextLength(QTextLength.Type.PercentageLength, 40.0)]))
    self.assertAnswer(
        other.columnWidthConstraints(),
        QList[QTextLength](
            [
                QTextLength(QTextLength.Type(2), 40.0),
                QTextLength(QTextLength.Type(1), 2.5),
                QTextLength(QTextLength.Type(2), 40.0)]))
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_cell_spacing(self) -> None:
    """What 'setCellSpacing' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setCellSpacing(qreal spacing)
    one.setCellSpacing(1.5)
    self.assertAnswer(one.cellSpacing(), 1.5)
    self.assertAnswer(one.propertyCount(), 7)
    other.setCellSpacing(0.25)
    self.assertAnswer(other.cellSpacing(), 0.25)
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_cell_padding(self) -> None:
    """What 'setCellPadding' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setCellPadding(qreal padding)
    one.setCellPadding(1.5)
    self.assertAnswer(one.cellPadding(), 1.5)
    other.setCellPadding(0.25)
    self.assertAnswer(other.cellPadding(), 0.25)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setAlignment(Qt::Alignment alignment)
    one.setAlignment(Qt.Alignment.AlignLeft)
    self.assertAnswer(one.alignment(), Qt.Alignment.AlignLeft)
    self.assertAnswer(one.propertyCount(), 7)
    other.setAlignment(Qt.Alignment.AlignCenter)
    self.assertAnswer(other.alignment(), Qt.Alignment.AlignCenter)
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_header_row_count(self) -> None:
    """What 'setHeaderRowCount' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setHeaderRowCount(int count)
    one.setHeaderRowCount(2)
    self.assertAnswer(one.headerRowCount(), 2)
    self.assertAnswer(one.propertyCount(), 7)
    other.setHeaderRowCount(3)
    self.assertAnswer(other.headerRowCount(), 3)
    self.assertAnswer(other.propertyCount(), 7)

  def test_set_border_collapse(self) -> None:
    """What 'setBorderCollapse' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::setBorderCollapse(bool borderCollapse)
    one.setBorderCollapse(True)
    other.setBorderCollapse(False)
    self.assertAnswer(other.borderCollapse(), False)

  def test_made(self) -> None:
    """What a new QTextTableFormat answers."""
    one, other = self.one, self.other
    #  QTextTableFormat::QTextTableFormat()
    made = QTextTableFormat()
    #  QTextTableFormat::QTextTableFormat(const QTextTableFormat &other)
    made = QTextTableFormat(other)
    made = QTextTableFormat(one)

  def test_clear_column_width_constraints(self) -> None:
    """What 'clearColumnWidthConstraints' answers."""
    one, other = self.one, self.other
    #  void QTextTableFormat::clearColumnWidthConstraints()
    one.clearColumnWidthConstraints()
    other.clearColumnWidthConstraints()
