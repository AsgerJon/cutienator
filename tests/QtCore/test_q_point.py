"""
TestQPoint asks each function of QPoint what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF

from tests.charon_test import CharonTest


class TestQPoint(CharonTest):
  """The functions of QPoint."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPoint(3, -4)
    self.other = QPoint(-7, 5)
    self.empty = QPoint()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  int QPoint::dotProduct(const QPoint &p1, const QPoint &p2)
    self.assertAnswer(QPoint.dotProduct(QPoint(-7, 5), QPoint(12, 9)), -39)
    self.assertAnswer(QPoint.dotProduct(QPoint(12, 9), QPoint(3, -4)), 0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPoint::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPoint::x() const
    self.assertAnswer(one.x(), 3)
    self.assertAnswer(other.x(), -7)
    self.assertAnswer(empty.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPoint::y() const
    self.assertAnswer(one.y(), -4)
    self.assertAnswer(other.y(), 5)
    self.assertAnswer(empty.y(), 0)

  def test_manhattan_length(self) -> None:
    """What 'manhattanLength' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QPoint::manhattanLength() const
    self.assertAnswer(one.manhattanLength(), 7)
    self.assertAnswer(other.manhattanLength(), 12)
    self.assertAnswer(empty.manhattanLength(), 0)

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QPoint::transposed() const
    self.assertAnswer(one.transposed(), QPoint(-4, 3))
    self.assertAnswer(other.transposed(), QPoint(5, -7))
    self.assertAnswer(empty.transposed(), QPoint(0, 0))

  def test_to_point_f(self) -> None:
    """What 'toPointF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QPoint::toPointF() const
    self.assertAnswer(one.toPointF(), QPointF(3.0, -4.0))
    self.assertAnswer(other.toPointF(), QPointF(-7.0, 5.0))
    self.assertAnswer(empty.toPointF(), QPointF(0.0, 0.0))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QPoint::setX(int x)
    one.setX(2)
    self.assertAnswer(one, QPoint(2, -4))
    other.setX(3)
    self.assertAnswer(other, QPoint(3, 5))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QPoint::setY(int y)
    one.setY(2)
    self.assertAnswer(one, QPoint(3, 2))
    other.setY(3)
    self.assertAnswer(other, QPoint(-7, 3))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QPoint &QPoint::operator+=(const QPoint &p)
    one += other
    self.assertAnswer(one, QPoint(-4, 1))
    other += one
    self.assertAnswer(other, QPoint(-11, 6))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QPoint &QPoint::operator-=(const QPoint &p)
    one -= other
    self.assertAnswer(one, QPoint(10, -9))
    other -= one
    self.assertAnswer(other, QPoint(-17, 14))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QPoint &QPoint::operator*=(double factor)
    one *= 1.5
    self.assertAnswer(one, QPoint(5, -6))
    other *= 0.25
    self.assertAnswer(other, QPoint(-2, 1))
    #  QPoint &QPoint::operator*=(int factor)
    one *= 2
    self.assertAnswer(one, QPoint(10, -12))
    other *= 3
    self.assertAnswer(other, QPoint(-6, 3))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QPoint &QPoint::operator/=(qreal divisor)
    one /= 1.5
    self.assertAnswer(one, QPoint(2, -3))
    other /= 0.25
    self.assertAnswer(other, QPoint(-28, 20))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPoint &lhs, const QPoint &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPoint(-7, 5), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPoint &lhs, const QPoint &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPoint(-7, 5), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QPoint operator+(const QPoint &p1, const QPoint &p2)
    self.assertAnswer(one + other, QPoint(-4, 1))
    self.assertAnswer(other + one, QPoint(-4, 1))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QPoint operator-(const QPoint &p1, const QPoint &p2)
    self.assertAnswer(one - other, QPoint(10, -9))
    self.assertAnswer(other - one, QPoint(-10, 9))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QPoint operator*(const QPoint &p, double factor)
    self.assertAnswer(one * 1.5, QPoint(5, -6))
    self.assertAnswer(other * 0.25, QPoint(-2, 1))
    #  QPoint operator*(const QPoint &p, int factor)
    self.assertAnswer(one * 2, QPoint(6, -8))
    self.assertAnswer(other * 3, QPoint(-21, 15))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QPoint operator*(double factor, const QPoint &p)
    self.assertAnswer(1.5 * one, QPoint(5, -6))
    self.assertAnswer(0.25 * other, QPoint(-2, 1))
    #  QPoint operator*(int factor, const QPoint &p)
    self.assertAnswer(2 * one, QPoint(6, -8))
    self.assertAnswer(3 * other, QPoint(-21, 15))

  def test_pos(self) -> None:
    """What 'operator+' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint operator+(const QPoint &p)
    self.assertAnswer(+one, QPoint(3, -4))
    self.assertAnswer(+other, QPoint(-7, 5))
    self.assertAnswer(+empty, QPoint(0, 0))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint operator-(const QPoint &p)
    self.assertAnswer(-one, QPoint(-3, 4))
    self.assertAnswer(-other, QPoint(7, -5))
    self.assertAnswer(-empty, QPoint(0, 0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QPoint operator/(const QPoint &p, qreal c)
    self.assertAnswer(one / 1.5, QPoint(2, -3))
    self.assertAnswer(other / 0.25, QPoint(-28, 20))

  def test_made(self) -> None:
    """What a new QPoint answers."""
    #  QPoint::QPoint()
    self.assertAnswer(QPoint(), QPoint(0, 0))
    #  QPoint::QPoint(int xpos, int ypos)
    self.assertAnswer(QPoint(2, 3), QPoint(2, 3))
    self.assertAnswer(QPoint(3, 5), QPoint(3, 5))
    #  QPoint::QPoint(const QPoint &other)
    self.assertAnswer(QPoint(QPoint(-7, 5)), QPoint(-7, 5))
    self.assertAnswer(QPoint(QPoint(12, 9)), QPoint(12, 9))

  def test_rx(self) -> None:
    """What 'rx' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int &QPoint::rx()
    self.assertAnswer(one.rx().value, 3)
    self.assertAnswer(one, QPoint(3, -4))
    self.assertAnswer(other.rx().value, -7)
    self.assertAnswer(other, QPoint(-7, 5))
    self.assertAnswer(empty.rx().value, 0)
    self.assertAnswer(empty, QPoint(0, 0))

  def test_ry(self) -> None:
    """What 'ry' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int &QPoint::ry()
    self.assertAnswer(one.ry().value, -4)
    self.assertAnswer(one, QPoint(3, -4))
    self.assertAnswer(other.ry().value, 5)
    self.assertAnswer(other, QPoint(-7, 5))
    self.assertAnswer(empty.ry().value, 0)
    self.assertAnswer(empty, QPoint(0, 0))
