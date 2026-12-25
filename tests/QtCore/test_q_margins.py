"""
TestQMargins asks each function of QMargins what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QMarginsF

from tests.charon_test import CharonTest


class TestQMargins(CharonTest):
  """The functions of QMargins."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMargins(1, 2, 3, 4)
    self.other = QMargins(9, 7, 5, 6)
    self.empty = QMargins()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QMargins::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMargins::left() const
    self.assertAnswer(one.left(), 1)
    self.assertAnswer(other.left(), 9)
    self.assertAnswer(empty.left(), 0)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMargins::top() const
    self.assertAnswer(one.top(), 2)
    self.assertAnswer(other.top(), 7)
    self.assertAnswer(empty.top(), 0)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMargins::right() const
    self.assertAnswer(one.right(), 3)
    self.assertAnswer(other.right(), 5)
    self.assertAnswer(empty.right(), 0)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QMargins::bottom() const
    self.assertAnswer(one.bottom(), 4)
    self.assertAnswer(other.bottom(), 6)
    self.assertAnswer(empty.bottom(), 0)

  def test_to_margins_f(self) -> None:
    """What 'toMarginsF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QMarginsF QMargins::toMarginsF() const
    self.assertAnswer(one.toMarginsF(), QMarginsF(1.0, 2.0, 3.0, 4.0))
    self.assertAnswer(other.toMarginsF(), QMarginsF(9.0, 7.0, 5.0, 6.0))
    self.assertAnswer(empty.toMarginsF(), QMarginsF(0.0, 0.0, 0.0, 0.0))

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void QMargins::setLeft(int left)
    one.setLeft(2)
    self.assertAnswer(one, QMargins(2, 2, 3, 4))
    other.setLeft(3)
    self.assertAnswer(other, QMargins(3, 7, 5, 6))

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QMargins::setTop(int top)
    one.setTop(2)
    self.assertAnswer(one, QMargins(1, 2, 3, 4))
    other.setTop(3)
    self.assertAnswer(other, QMargins(9, 3, 5, 6))

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void QMargins::setRight(int right)
    one.setRight(2)
    self.assertAnswer(one, QMargins(1, 2, 2, 4))
    other.setRight(3)
    self.assertAnswer(other, QMargins(9, 7, 3, 6))

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QMargins::setBottom(int bottom)
    one.setBottom(2)
    self.assertAnswer(one, QMargins(1, 2, 3, 2))
    other.setBottom(3)
    self.assertAnswer(other, QMargins(9, 7, 5, 3))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QMargins &QMargins::operator+=(const QMargins &margins)
    one += other
    self.assertAnswer(one, QMargins(10, 9, 8, 10))
    other += one
    self.assertAnswer(other, QMargins(19, 16, 13, 16))
    #  QMargins &QMargins::operator+=(int a0)
    one += 2
    self.assertAnswer(one, QMargins(12, 11, 10, 12))
    other += 3
    self.assertAnswer(other, QMargins(22, 19, 16, 19))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QMargins &QMargins::operator-=(const QMargins &margins)
    one -= other
    self.assertAnswer(one, QMargins(-8, -5, -2, -2))
    other -= one
    self.assertAnswer(other, QMargins(17, 12, 7, 8))
    #  QMargins &QMargins::operator-=(int a0)
    one -= 2
    self.assertAnswer(one, QMargins(-10, -7, -4, -4))
    other -= 3
    self.assertAnswer(other, QMargins(14, 9, 4, 5))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QMargins &QMargins::operator*=(int a0)
    one *= 2
    self.assertAnswer(one, QMargins(2, 4, 6, 8))
    other *= 3
    self.assertAnswer(other, QMargins(27, 21, 15, 18))
    #  QMargins &QMargins::operator*=(qreal a0)
    one *= 1.5
    self.assertAnswer(one, QMargins(3, 6, 9, 12))
    other *= 0.25
    self.assertAnswer(other, QMargins(7, 5, 4, 5))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QMargins &QMargins::operator/=(int a0)
    one /= 2
    self.assertAnswer(one, QMargins(0, 1, 1, 2))
    other /= 3
    self.assertAnswer(other, QMargins(3, 2, 1, 2))
    #  QMargins &QMargins::operator/=(qreal a0)
    one /= 1.5
    self.assertAnswer(one, QMargins(0, 1, 1, 1))
    other /= 0.25
    self.assertAnswer(other, QMargins(12, 8, 4, 8))

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QMargins operator+(const QMargins &m1, const QMargins &m2)
    self.assertAnswer(one + other, QMargins(10, 9, 8, 10))
    self.assertAnswer(other + one, QMargins(10, 9, 8, 10))
    #  QMargins operator+(const QMargins &lhs, int rhs)
    self.assertAnswer(one + 2, QMargins(3, 4, 5, 6))
    self.assertAnswer(other + 3, QMargins(12, 10, 8, 9))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QMargins operator-(const QMargins &m1, const QMargins &m2)
    self.assertAnswer(one - other, QMargins(-8, -5, -2, -2))
    self.assertAnswer(other - one, QMargins(8, 5, 2, 2))
    #  QMargins operator-(const QMargins &lhs, int rhs)
    self.assertAnswer(one - 2, QMargins(-1, 0, 1, 2))
    self.assertAnswer(other - 3, QMargins(6, 4, 2, 3))

  def test_radd(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QMargins operator+(int lhs, const QMargins &rhs)
    self.assertAnswer(2 + one, QMargins(3, 4, 5, 6))
    self.assertAnswer(3 + other, QMargins(12, 10, 8, 9))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QMargins operator*(const QMargins &margins, int factor)
    self.assertAnswer(one * 2, QMargins(2, 4, 6, 8))
    self.assertAnswer(other * 3, QMargins(27, 21, 15, 18))
    #  QMargins operator*(const QMargins &margins, qreal factor)
    self.assertAnswer(one * 1.5, QMargins(2, 3, 5, 6))
    self.assertAnswer(other * 0.25, QMargins(2, 2, 1, 2))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QMargins operator*(int factor, const QMargins &margins)
    self.assertAnswer(2 * one, QMargins(2, 4, 6, 8))
    self.assertAnswer(3 * other, QMargins(27, 21, 15, 18))
    #  QMargins operator*(qreal factor, const QMargins &margins)
    self.assertAnswer(1.5 * one, QMargins(2, 3, 5, 6))
    self.assertAnswer(0.25 * other, QMargins(2, 2, 1, 2))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QMargins operator/(const QMargins &margins, int divisor)
    self.assertAnswer(one / 2, QMargins(0, 1, 1, 2))
    self.assertAnswer(other / 3, QMargins(3, 2, 1, 2))
    #  QMargins operator/(const QMargins &margins, qreal divisor)
    self.assertAnswer(one / 1.5, QMargins(1, 1, 2, 3))
    self.assertAnswer(other / 0.25, QMargins(36, 28, 20, 24))

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QMargins operator|(const QMargins &m1, const QMargins &m2)
    self.assertAnswer(one | other, QMargins(9, 7, 5, 6))
    self.assertAnswer(other | one, QMargins(9, 7, 5, 6))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QMargins &lhs, const QMargins &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QMargins(9, 7, 5, 6), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QMargins &lhs, const QMargins &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QMargins(9, 7, 5, 6), False)

  def test_made(self) -> None:
    """What a new QMargins answers."""
    #  QMargins::QMargins()
    self.assertAnswer(QMargins(), QMargins(0, 0, 0, 0))
    #  QMargins::QMargins(int left, int top, int right, int bottom)
    self.assertAnswer(QMargins(2, 3, 5, 7), QMargins(2, 3, 5, 7))
    self.assertAnswer(QMargins(3, 5, 7, 2), QMargins(3, 5, 7, 2))
    #  QMargins::QMargins(const QMargins &other)
    self.assertAnswer(QMargins(QMargins(9, 7, 5, 6)), QMargins(9, 7, 5, 6))
    self.assertAnswer(
        QMargins(QMargins(11, 8, 13, 10)), QMargins(11, 8, 13, 10))
