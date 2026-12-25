"""
TestQTableWidgetSelectionRange asks each function of
QTableWidgetSelectionRange what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtWidgets import QApplication, QTableWidgetSelectionRange

from tests.charon_test import CharonTest


class TestQTableWidgetSelectionRange(CharonTest):
  """The functions of QTableWidgetSelectionRange."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTableWidgetSelectionRange(2, 3, 5, 7)
    self.other = QTableWidgetSelectionRange()

  def test_top_row(self) -> None:
    """What 'topRow' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::topRow() const
    self.assertAnswer(one.topRow(), 2)
    self.assertAnswer(other.topRow(), -1)

  def test_bottom_row(self) -> None:
    """What 'bottomRow' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::bottomRow() const
    self.assertAnswer(one.bottomRow(), 5)
    self.assertAnswer(other.bottomRow(), -2)

  def test_left_column(self) -> None:
    """What 'leftColumn' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::leftColumn() const
    self.assertAnswer(one.leftColumn(), 3)
    self.assertAnswer(other.leftColumn(), -1)

  def test_right_column(self) -> None:
    """What 'rightColumn' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::rightColumn() const
    self.assertAnswer(one.rightColumn(), 7)
    self.assertAnswer(other.rightColumn(), -2)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::rowCount() const
    self.assertAnswer(one.rowCount(), 4)
    self.assertAnswer(other.rowCount(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QTableWidgetSelectionRange::columnCount() const
    self.assertAnswer(one.columnCount(), 5)
    self.assertAnswer(other.columnCount(), 0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QTableWidgetSelectionRange &lhs, const
    #      QTableWidgetSelectionRange &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QTableWidgetSelectionRange(2, 3, 5, 7), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QTableWidgetSelectionRange &lhs, const
    #      QTableWidgetSelectionRange &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QTableWidgetSelectionRange(2, 3, 5, 7), True)

  def test_made(self) -> None:
    """What a new QTableWidgetSelectionRange answers."""
    one, other = self.one, self.other
    #  QTableWidgetSelectionRange::QTableWidgetSelectionRange()
    made = QTableWidgetSelectionRange()
    self.assertAnswer(made.topRow(), -1)
    self.assertAnswer(made.bottomRow(), -2)
    self.assertAnswer(made.leftColumn(), -1)
    self.assertAnswer(made.rightColumn(), -2)
    self.assertAnswer(made.rowCount(), 0)
    self.assertAnswer(made.columnCount(), 0)
    #  QTableWidgetSelectionRange::QTableWidgetSelectionRange(int top, int
    #      left, int bottom, int right)
    made = QTableWidgetSelectionRange(2, 3, 5, 7)
    made = QTableWidgetSelectionRange(3, 5, 7, 2)
    self.assertAnswer(made.topRow(), 3)
    self.assertAnswer(made.bottomRow(), 7)
    self.assertAnswer(made.leftColumn(), 5)
    self.assertAnswer(made.rightColumn(), 2)
    self.assertAnswer(made.rowCount(), 5)
    self.assertAnswer(made.columnCount(), -2)
    #  QTableWidgetSelectionRange::QTableWidgetSelectionRange(const
    #      QTableWidgetSelectionRange &other)
    made = QTableWidgetSelectionRange(other)
    self.assertAnswer(made.topRow(), -1)
    self.assertAnswer(made.bottomRow(), -2)
    self.assertAnswer(made.leftColumn(), -1)
    self.assertAnswer(made.rightColumn(), -2)
    self.assertAnswer(made.rowCount(), 0)
    self.assertAnswer(made.columnCount(), 0)
    made = QTableWidgetSelectionRange(one)
