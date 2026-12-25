"""
TestQItemSelectionRange asks each function of QItemSelectionRange what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QItemSelectionRange, QModelIndex
from cutienator.QtCore import QPersistentModelIndex

from tests.charon_test import CharonTest


class TestQItemSelectionRange(CharonTest):
  """The functions of QItemSelectionRange."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QItemSelectionRange()
    self.other = QItemSelectionRange()

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::top() const
    self.assertAnswer(one.top(), -1)
    self.assertAnswer(other.top(), -1)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::left() const
    self.assertAnswer(one.left(), -1)
    self.assertAnswer(other.left(), -1)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::bottom() const
    self.assertAnswer(one.bottom(), -1)
    self.assertAnswer(other.bottom(), -1)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::right() const
    self.assertAnswer(one.right(), -1)
    self.assertAnswer(other.right(), -1)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::width() const
    self.assertAnswer(one.width(), 1)
    self.assertAnswer(other.width(), 1)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QItemSelectionRange::height() const
    self.assertAnswer(one.height(), 1)
    self.assertAnswer(other.height(), 1)

  def test_top_left(self) -> None:
    """What 'topLeft' answers."""
    one, other = self.one, self.other
    #  const QPersistentModelIndex &QItemSelectionRange::topLeft() const
    given = one.topLeft()
    self.assertIs(type(given), QPersistentModelIndex)
    given = other.topLeft()
    self.assertIs(type(given), QPersistentModelIndex)

  def test_bottom_right(self) -> None:
    """What 'bottomRight' answers."""
    one, other = self.one, self.other
    #  const QPersistentModelIndex &QItemSelectionRange::bottomRight() const
    given = one.bottomRight()
    self.assertIs(type(given), QPersistentModelIndex)
    given = other.bottomRight()
    self.assertIs(type(given), QPersistentModelIndex)

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QModelIndex QItemSelectionRange::parent() const
    given = one.parent()
    self.assertIs(type(given), QModelIndex)
    given = other.parent()
    self.assertIs(type(given), QModelIndex)

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  const QAbstractItemModel *QItemSelectionRange::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionRange::contains(const QModelIndex &index) const
    self.assertAnswer(one.contains(QModelIndex()), True)
    self.assertAnswer(other.contains(QModelIndex()), True)
    self.assertAnswer(one.contains(QModelIndex()), True)
    self.assertAnswer(other.contains(QModelIndex()), True)
    #  bool QItemSelectionRange::contains(int row, int column, const
    #      QModelIndex &parentIndex) const
    self.assertAnswer(one.contains(2, 3, QModelIndex()), False)
    self.assertAnswer(other.contains(3, 5, QModelIndex()), False)
    self.assertAnswer(one.contains(5, 7, QModelIndex()), False)
    self.assertAnswer(other.contains(7, 2, QModelIndex()), False)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionRange::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QItemSelectionRange::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_made(self) -> None:
    """What a new QItemSelectionRange answers."""
    one, other = self.one, self.other
    #  QItemSelectionRange::QItemSelectionRange()
    made = QItemSelectionRange()
    #  QItemSelectionRange::QItemSelectionRange(const QModelIndex &topL,
    #      const QModelIndex &bottomR)
    made = QItemSelectionRange(QModelIndex(), QModelIndex())
    made = QItemSelectionRange(QModelIndex(), QModelIndex())
    #  QItemSelectionRange::QItemSelectionRange(const QModelIndex &index)
    made = QItemSelectionRange(QModelIndex())
    made = QItemSelectionRange(QModelIndex())
    #  QItemSelectionRange::QItemSelectionRange(const QItemSelectionRange
    #      &other)
    made = QItemSelectionRange(other)
    made = QItemSelectionRange(one)
