"""
TestQMarginsF asks each function of QMarginsF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QMarginsF

from tests.charon_test import CharonTest


class TestQMarginsF(CharonTest):
  """The functions of QMarginsF."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMarginsF(1.5, 2.0, 3.25, 4.0)
    self.other = QMarginsF(9.0, 7.5, 5.0, 6.25)
    self.empty = QMarginsF()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMarginsF::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QMarginsF::left() const
    self.assertAnswer(one.left(), 1.5)
    self.assertAnswer(other.left(), 9.0)
    self.assertAnswer(empty.left(), 0.0)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QMarginsF::top() const
    self.assertAnswer(one.top(), 2.0)
    self.assertAnswer(other.top(), 7.5)
    self.assertAnswer(empty.top(), 0.0)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QMarginsF::right() const
    self.assertAnswer(one.right(), 3.25)
    self.assertAnswer(other.right(), 5.0)
    self.assertAnswer(empty.right(), 0.0)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QMarginsF::bottom() const
    self.assertAnswer(one.bottom(), 4.0)
    self.assertAnswer(other.bottom(), 6.25)
    self.assertAnswer(empty.bottom(), 0.0)

  def test_to_margins(self) -> None:
    """What 'toMargins' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMargins QMarginsF::toMargins() const
    self.assertAnswer(one.toMargins(), QMargins(2, 2, 3, 4))
    self.assertAnswer(other.toMargins(), QMargins(9, 8, 5, 6))
    self.assertAnswer(empty.toMargins(), QMargins(0, 0, 0, 0))

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void QMarginsF::setLeft(qreal aleft)
    one.setLeft(1.5)
    self.assertAnswer(one, QMarginsF(1.5, 2.0, 3.25, 4.0))
    other.setLeft(0.25)
    self.assertAnswer(other, QMarginsF(0.25, 7.5, 5.0, 6.25))

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QMarginsF::setTop(qreal atop)
    one.setTop(1.5)
    self.assertAnswer(one, QMarginsF(1.5, 1.5, 3.25, 4.0))
    other.setTop(0.25)
    self.assertAnswer(other, QMarginsF(9.0, 0.25, 5.0, 6.25))

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void QMarginsF::setRight(qreal aright)
    one.setRight(1.5)
    self.assertAnswer(one, QMarginsF(1.5, 2.0, 1.5, 4.0))
    other.setRight(0.25)
    self.assertAnswer(other, QMarginsF(9.0, 7.5, 0.25, 6.25))

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QMarginsF::setBottom(qreal abottom)
    one.setBottom(1.5)
    self.assertAnswer(one, QMarginsF(1.5, 2.0, 3.25, 1.5))
    other.setBottom(0.25)
    self.assertAnswer(other, QMarginsF(9.0, 7.5, 5.0, 0.25))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QMarginsF &QMarginsF::operator+=(const QMarginsF &margins)
    one += other
    self.assertAnswer(one, QMarginsF(10.5, 9.5, 8.25, 10.25))
    other += one
    self.assertAnswer(other, QMarginsF(19.5, 17.0, 13.25, 16.5))
    #  QMarginsF &QMarginsF::operator+=(qreal addend)
    one += 1.5
    self.assertAnswer(one, QMarginsF(12.0, 11.0, 9.75, 11.75))
    other += 0.25
    self.assertAnswer(other, QMarginsF(19.75, 17.25, 13.5, 16.75))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QMarginsF &QMarginsF::operator-=(const QMarginsF &margins)
    one -= other
    self.assertAnswer(one, QMarginsF(-7.5, -5.5, -1.75, -2.25))
    other -= one
    self.assertAnswer(other, QMarginsF(16.5, 13.0, 6.75, 8.5))
    #  QMarginsF &QMarginsF::operator-=(qreal subtrahend)
    one -= 1.5
    self.assertAnswer(one, QMarginsF(-9.0, -7.0, -3.25, -3.75))
    other -= 0.25
    self.assertAnswer(other, QMarginsF(16.25, 12.75, 6.5, 8.25))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QMarginsF &QMarginsF::operator*=(qreal factor)
    one *= 1.5
    self.assertAnswer(one, QMarginsF(2.25, 3.0, 4.875, 6.0))
    other *= 0.25
    self.assertAnswer(other, QMarginsF(2.25, 1.875, 1.25, 1.5625))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QMarginsF &QMarginsF::operator/=(qreal divisor)
    one /= 1.5
    self.assertAnswer(
        one,
        QMarginsF(
            1.0, 1.3333333333333333, 2.1666666666666665, 2.6666666666666665))
    other /= 0.25
    self.assertAnswer(other, QMarginsF(36.0, 30.0, 20.0, 25.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMarginsF &lhs, const QMarginsF &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMarginsF(9.0, 7.5, 5.0, 6.25), True)
    #  bool operator==(const QMarginsF &lhs, const QMargins &rhs)
    self.assertAnswer(one == QMargins(1, 2, 3, 4), False)
    self.assertAnswer(other == QMargins(9, 7, 5, 6), False)
    self.assertAnswer(one == QMargins(11, 8, 13, 10), False)
    self.assertAnswer(other == QMargins(1, 2, 3, 4), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMarginsF &lhs, const QMarginsF &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMarginsF(9.0, 7.5, 5.0, 6.25), False)
    #  bool operator!=(const QMarginsF &lhs, const QMargins &rhs)
    self.assertAnswer(one != QMargins(1, 2, 3, 4), True)
    self.assertAnswer(other != QMargins(9, 7, 5, 6), True)
    self.assertAnswer(one != QMargins(11, 8, 13, 10), True)
    self.assertAnswer(other != QMargins(1, 2, 3, 4), True)

  def test_made(self) -> None:
    """What a new QMarginsF answers."""
    #  QMarginsF::QMarginsF()
    self.assertAnswer(QMarginsF(), QMarginsF(0.0, 0.0, 0.0, 0.0))
    #  QMarginsF::QMarginsF(qreal left, qreal top, qreal right, qreal bottom)
    self.assertAnswer(
        QMarginsF(1.5, 0.25, 3.0, -2.5), QMarginsF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        QMarginsF(0.25, 3.0, -2.5, 1.5), QMarginsF(0.25, 3.0, -2.5, 1.5))
    #  QMarginsF::QMarginsF(const QMargins &margins)
    self.assertAnswer(
        QMarginsF(QMargins(1, 2, 3, 4)), QMarginsF(1.0, 2.0, 3.0, 4.0))
    self.assertAnswer(
        QMarginsF(QMargins(9, 7, 5, 6)), QMarginsF(9.0, 7.0, 5.0, 6.0))
    #  QMarginsF::QMarginsF(const QMarginsF &other)
    self.assertAnswer(
        QMarginsF(QMarginsF(9.0, 7.5, 5.0, 6.25)),
        QMarginsF(9.0, 7.5, 5.0, 6.25))
    self.assertAnswer(
        QMarginsF(QMarginsF(0.5, 8.0, 2.5, 10.0)),
        QMarginsF(0.5, 8.0, 2.5, 10.0))
