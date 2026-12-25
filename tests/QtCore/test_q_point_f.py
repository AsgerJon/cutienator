"""
TestQPointF asks each function of QPointF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QPointF

from tests.charon_test import CharonTest


class TestQPointF(CharonTest):
  """The functions of QPointF."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointF(1.5, -2.0)
    self.other = QPointF(-0.75, 3.25)
    self.empty = QPointF()

  def test_dot_product(self) -> None:
    """What 'dotProduct' answers."""
    #  qreal QPointF::dotProduct(const QPointF &p1, const QPointF &p2)
    self.assertAnswer(
        QPointF.dotProduct(QPointF(-0.75, 3.25), QPointF(4.0, 0.5)), -1.375)
    self.assertAnswer(
        QPointF.dotProduct(QPointF(4.0, 0.5), QPointF(1.5, -2.0)), 5.0)

  def test_manhattan_length(self) -> None:
    """What 'manhattanLength' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPointF::manhattanLength() const
    self.assertAnswer(one.manhattanLength(), 3.5)
    self.assertAnswer(other.manhattanLength(), 4.0)
    self.assertAnswer(empty.manhattanLength(), 0.0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPointF::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPointF::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), -0.75)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QPointF::y() const
    self.assertAnswer(one.y(), -2.0)
    self.assertAnswer(other.y(), 3.25)
    self.assertAnswer(empty.y(), 0.0)

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QPointF::transposed() const
    self.assertAnswer(one.transposed(), QPointF(-2.0, 1.5))
    self.assertAnswer(other.transposed(), QPointF(3.25, -0.75))
    self.assertAnswer(empty.transposed(), QPointF(0.0, 0.0))

  def test_to_point(self) -> None:
    """What 'toPoint' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QPointF::toPoint() const
    self.assertAnswer(one.toPoint(), QPoint(2, -2))
    self.assertAnswer(other.toPoint(), QPoint(-1, 3))
    self.assertAnswer(empty.toPoint(), QPoint(0, 0))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QPointF::setX(qreal x)
    one.setX(1.5)
    self.assertAnswer(one, QPointF(1.5, -2.0))
    other.setX(0.25)
    self.assertAnswer(other, QPointF(0.25, 3.25))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QPointF::setY(qreal y)
    one.setY(1.5)
    self.assertAnswer(one, QPointF(1.5, 1.5))
    other.setY(0.25)
    self.assertAnswer(other, QPointF(-0.75, 0.25))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QPointF &QPointF::operator+=(const QPointF &p)
    one += other
    self.assertAnswer(one, QPointF(0.75, 1.25))
    other += one
    self.assertAnswer(other, QPointF(0.0, 4.5))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QPointF &QPointF::operator-=(const QPointF &p)
    one -= other
    self.assertAnswer(one, QPointF(2.25, -5.25))
    other -= one
    self.assertAnswer(other, QPointF(-3.0, 8.5))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QPointF &QPointF::operator*=(qreal c)
    one *= 1.5
    self.assertAnswer(one, QPointF(2.25, -3.0))
    other *= 0.25
    self.assertAnswer(other, QPointF(-0.1875, 0.8125))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QPointF &QPointF::operator/=(qreal c)
    one /= 1.5
    self.assertAnswer(one, QPointF(1.0, -1.3333333333333333))
    other /= 0.25
    self.assertAnswer(other, QPointF(-3.0, 13.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPointF &lhs, const QPointF &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPointF(-0.75, 3.25), True)
    #  bool operator==(const QPointF &lhs, const QPoint &rhs)
    self.assertAnswer(one == QPoint(3, -4), False)
    self.assertAnswer(other == QPoint(-7, 5), False)
    self.assertAnswer(one == QPoint(12, 9), False)
    self.assertAnswer(other == QPoint(3, -4), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPointF &lhs, const QPointF &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPointF(-0.75, 3.25), False)
    #  bool operator!=(const QPointF &lhs, const QPoint &rhs)
    self.assertAnswer(one != QPoint(3, -4), True)
    self.assertAnswer(other != QPoint(-7, 5), True)
    self.assertAnswer(one != QPoint(12, 9), True)
    self.assertAnswer(other != QPoint(3, -4), True)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QPointF operator+(const QPointF &p1, const QPointF &p2)
    self.assertAnswer(one + other, QPointF(0.75, 1.25))
    self.assertAnswer(other + one, QPointF(0.75, 1.25))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QPointF operator-(const QPointF &p1, const QPointF &p2)
    self.assertAnswer(one - other, QPointF(2.25, -5.25))
    self.assertAnswer(other - one, QPointF(-2.25, 5.25))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QPointF operator*(const QPointF &p, qreal c)
    self.assertAnswer(one * 1.5, QPointF(2.25, -3.0))
    self.assertAnswer(other * 0.25, QPointF(-0.1875, 0.8125))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QPointF operator*(qreal c, const QPointF &p)
    self.assertAnswer(1.5 * one, QPointF(2.25, -3.0))
    self.assertAnswer(0.25 * other, QPointF(-0.1875, 0.8125))

  def test_pos(self) -> None:
    """What 'operator+' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF operator+(const QPointF &p)
    self.assertAnswer(+one, QPointF(1.5, -2.0))
    self.assertAnswer(+other, QPointF(-0.75, 3.25))
    self.assertAnswer(+empty, QPointF(0.0, 0.0))

  def test_neg(self) -> None:
    """What 'operator-' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF operator-(const QPointF &p)
    self.assertAnswer(-one, QPointF(-1.5, 2.0))
    self.assertAnswer(-other, QPointF(0.75, -3.25))
    self.assertAnswer(-empty, QPointF(-0.0, -0.0))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QPointF operator/(const QPointF &p, qreal divisor)
    self.assertAnswer(one / 1.5, QPointF(1.0, -1.3333333333333333))
    self.assertAnswer(other / 0.25, QPointF(-3.0, 13.0))

  def test_made(self) -> None:
    """What a new QPointF answers."""
    #  QPointF::QPointF()
    self.assertAnswer(QPointF(), QPointF(0.0, 0.0))
    #  QPointF::QPointF(const QPoint &p)
    self.assertAnswer(QPointF(QPoint(3, -4)), QPointF(3.0, -4.0))
    self.assertAnswer(QPointF(QPoint(-7, 5)), QPointF(-7.0, 5.0))
    #  QPointF::QPointF(qreal xpos, qreal ypos)
    self.assertAnswer(QPointF(1.5, 0.25), QPointF(1.5, 0.25))
    self.assertAnswer(QPointF(0.25, 3.0), QPointF(0.25, 3.0))
    #  QPointF::QPointF(const QPointF &other)
    self.assertAnswer(QPointF(QPointF(-0.75, 3.25)), QPointF(-0.75, 3.25))
    self.assertAnswer(QPointF(QPointF(4.0, 0.5)), QPointF(4.0, 0.5))

  def test_rx(self) -> None:
    """What 'rx' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal &QPointF::rx()
    self.assertAnswer(one.rx().value, 1.5)
    self.assertAnswer(one, QPointF(1.5, -2.0))
    self.assertAnswer(other.rx().value, -0.75)
    self.assertAnswer(other, QPointF(-0.75, 3.25))
    self.assertAnswer(empty.rx().value, 0.0)
    self.assertAnswer(empty, QPointF(0.0, 0.0))

  def test_ry(self) -> None:
    """What 'ry' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal &QPointF::ry()
    self.assertAnswer(one.ry().value, -2.0)
    self.assertAnswer(one, QPointF(1.5, -2.0))
    self.assertAnswer(other.ry().value, 3.25)
    self.assertAnswer(other, QPointF(-0.75, 3.25))
    self.assertAnswer(empty.ry().value, 0.0)
    self.assertAnswer(empty, QPointF(0.0, 0.0))
