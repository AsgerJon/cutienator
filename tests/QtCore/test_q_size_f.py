"""
TestQSizeF asks each function of QSizeF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMarginsF, QSize, QSizeF, Qt

from tests.charon_test import CharonTest


class TestQSizeF(CharonTest):
  """The functions of QSizeF."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSizeF(2.5, 4.0)
    self.other = QSizeF(6.25, 1.5)
    self.empty = QSizeF()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSizeF::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSizeF::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSizeF::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QSizeF::width() const
    self.assertAnswer(one.width(), 2.5)
    self.assertAnswer(other.width(), 6.25)
    self.assertAnswer(empty.width(), -1.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QSizeF::height() const
    self.assertAnswer(one.height(), 4.0)
    self.assertAnswer(other.height(), 1.5)
    self.assertAnswer(empty.height(), -1.0)

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSizeF QSizeF::transposed() const
    self.assertAnswer(one.transposed(), QSizeF(4.0, 2.5))
    self.assertAnswer(other.transposed(), QSizeF(1.5, 6.25))
    self.assertAnswer(empty.transposed(), QSizeF(-1.0, -1.0))

  def test_scaled(self) -> None:
    """What 'scaled' answers."""
    one, other = self.one, self.other
    #  QSizeF QSizeF::scaled(qreal w, qreal h, Qt::AspectRatioMode mode)
    #      const
    self.assertAnswer(
        one.scaled(1.5, 0.25, Qt.AspectRatioMode.KeepAspectRatio),
        QSizeF(0.15625, 0.25))
    self.assertAnswer(
        other.scaled(
            0.25, 3.0, Qt.AspectRatioMode.KeepAspectRatioByExpanding),
        QSizeF(12.5, 3.0))
    #  QSizeF QSizeF::scaled(const QSizeF &s, Qt::AspectRatioMode mode) const
    self.assertAnswer(
        one.scaled(other, Qt.AspectRatioMode.KeepAspectRatio),
        QSizeF(0.9375, 1.5))
    self.assertAnswer(
        other.scaled(one, Qt.AspectRatioMode.KeepAspectRatioByExpanding),
        QSizeF(16.666666666666668, 4.0))

  def test_expanded_to(self) -> None:
    """What 'expandedTo' answers."""
    one, other = self.one, self.other
    #  QSizeF QSizeF::expandedTo(const QSizeF &a0) const
    self.assertAnswer(one.expandedTo(other), QSizeF(6.25, 4.0))
    self.assertAnswer(other.expandedTo(one), QSizeF(6.25, 4.0))

  def test_bounded_to(self) -> None:
    """What 'boundedTo' answers."""
    one, other = self.one, self.other
    #  QSizeF QSizeF::boundedTo(const QSizeF &a0) const
    self.assertAnswer(one.boundedTo(other), QSizeF(2.5, 1.5))
    self.assertAnswer(other.boundedTo(one), QSizeF(2.5, 1.5))

  def test_grown_by(self) -> None:
    """What 'grownBy' answers."""
    one, other = self.one, self.other
    #  QSizeF QSizeF::grownBy(QMarginsF m) const
    self.assertAnswer(
        one.grownBy(QMarginsF(1.5, 2.0, 3.25, 4.0)), QSizeF(7.25, 10.0))
    self.assertAnswer(
        other.grownBy(QMarginsF(9.0, 7.5, 5.0, 6.25)), QSizeF(20.25, 15.25))

  def test_shrunk_by(self) -> None:
    """What 'shrunkBy' answers."""
    one, other = self.one, self.other
    #  QSizeF QSizeF::shrunkBy(QMarginsF m) const
    self.assertAnswer(
        one.shrunkBy(QMarginsF(1.5, 2.0, 3.25, 4.0)), QSizeF(-2.25, -2.0))
    self.assertAnswer(
        other.shrunkBy(QMarginsF(9.0, 7.5, 5.0, 6.25)),
        QSizeF(-7.75, -12.25))

  def test_to_size(self) -> None:
    """What 'toSize' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSize QSizeF::toSize() const
    self.assertAnswer(one.toSize(), QSize(3, 4))
    self.assertAnswer(other.toSize(), QSize(6, 2))
    self.assertAnswer(empty.toSize(), QSize(-1, -1))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QSizeF::setWidth(qreal w)
    one.setWidth(1.5)
    self.assertAnswer(one, QSizeF(1.5, 4.0))
    other.setWidth(0.25)
    self.assertAnswer(other, QSizeF(0.25, 1.5))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QSizeF::setHeight(qreal h)
    one.setHeight(1.5)
    self.assertAnswer(one, QSizeF(2.5, 1.5))
    other.setHeight(0.25)
    self.assertAnswer(other, QSizeF(6.25, 0.25))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QSizeF &QSizeF::operator+=(const QSizeF &a0)
    one += other
    self.assertAnswer(one, QSizeF(8.75, 5.5))
    other += one
    self.assertAnswer(other, QSizeF(15.0, 7.0))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QSizeF &QSizeF::operator-=(const QSizeF &a0)
    one -= other
    self.assertAnswer(one, QSizeF(-3.75, 2.5))
    other -= one
    self.assertAnswer(other, QSizeF(10.0, -1.0))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QSizeF &QSizeF::operator*=(qreal c)
    one *= 1.5
    self.assertAnswer(one, QSizeF(3.75, 6.0))
    other *= 0.25
    self.assertAnswer(other, QSizeF(1.5625, 0.375))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QSizeF &QSizeF::operator/=(qreal c)
    one /= 1.5
    self.assertAnswer(one, QSizeF(1.6666666666666667, 2.6666666666666665))
    other /= 0.25
    self.assertAnswer(other, QSizeF(25.0, 6.0))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSizeF &lhs, const QSizeF &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSizeF(6.25, 1.5), True)
    #  bool operator==(const QSizeF &lhs, const QSize &rhs)
    self.assertAnswer(one == QSize(30, 20), False)
    self.assertAnswer(other == QSize(7, 45), False)
    self.assertAnswer(one == QSize(16, 12), False)
    self.assertAnswer(other == QSize(30, 20), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSizeF &lhs, const QSizeF &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSizeF(6.25, 1.5), False)
    #  bool operator!=(const QSizeF &lhs, const QSize &rhs)
    self.assertAnswer(one != QSize(30, 20), True)
    self.assertAnswer(other != QSize(7, 45), True)
    self.assertAnswer(one != QSize(16, 12), True)
    self.assertAnswer(other != QSize(30, 20), True)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QSizeF operator+(const QSizeF &s1, const QSizeF &s2)
    self.assertAnswer(one + other, QSizeF(8.75, 5.5))
    self.assertAnswer(other + one, QSizeF(8.75, 5.5))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QSizeF operator-(const QSizeF &s1, const QSizeF &s2)
    self.assertAnswer(one - other, QSizeF(-3.75, 2.5))
    self.assertAnswer(other - one, QSizeF(3.75, -2.5))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QSizeF operator*(const QSizeF &s, qreal c)
    self.assertAnswer(one * 1.5, QSizeF(3.75, 6.0))
    self.assertAnswer(other * 0.25, QSizeF(1.5625, 0.375))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QSizeF operator*(qreal c, const QSizeF &s)
    self.assertAnswer(1.5 * one, QSizeF(3.75, 6.0))
    self.assertAnswer(0.25 * other, QSizeF(1.5625, 0.375))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QSizeF operator/(const QSizeF &s, qreal c)
    self.assertAnswer(
        one / 1.5, QSizeF(1.6666666666666667, 2.6666666666666665))
    self.assertAnswer(other / 0.25, QSizeF(25.0, 6.0))

  def test_made(self) -> None:
    """What a new QSizeF answers."""
    #  QSizeF::QSizeF()
    self.assertAnswer(QSizeF(), QSizeF(-1.0, -1.0))
    #  QSizeF::QSizeF(const QSize &sz)
    self.assertAnswer(QSizeF(QSize(30, 20)), QSizeF(30.0, 20.0))
    self.assertAnswer(QSizeF(QSize(7, 45)), QSizeF(7.0, 45.0))
    #  QSizeF::QSizeF(qreal w, qreal h)
    self.assertAnswer(QSizeF(1.5, 0.25), QSizeF(1.5, 0.25))
    self.assertAnswer(QSizeF(0.25, 3.0), QSizeF(0.25, 3.0))
    #  QSizeF::QSizeF(const QSizeF &other)
    self.assertAnswer(QSizeF(QSizeF(6.25, 1.5)), QSizeF(6.25, 1.5))
    self.assertAnswer(QSizeF(QSizeF(3.0, 8.5)), QSizeF(3.0, 8.5))

  def test_transpose(self) -> None:
    """What 'transpose' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QSizeF::transpose()
    one.transpose()
    self.assertAnswer(one, QSizeF(4.0, 2.5))
    other.transpose()
    self.assertAnswer(other, QSizeF(1.5, 6.25))
    empty.transpose()
    self.assertAnswer(empty, QSizeF(-1.0, -1.0))

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QSizeF::scale(qreal w, qreal h, Qt::AspectRatioMode mode)
    one.scale(1.5, 0.25, Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(one, QSizeF(0.15625, 0.25))
    other.scale(0.25, 3.0, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(other, QSizeF(12.5, 3.0))
    #  void QSizeF::scale(const QSizeF &s, Qt::AspectRatioMode mode)
    one.scale(other, Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(one, QSizeF(1.875, 3.0))
    other.scale(one, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(other, QSizeF(12.5, 3.0))

  def test_rheight(self) -> None:
    """What 'rheight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal &QSizeF::rheight()
    self.assertAnswer(one.rheight().value, 4.0)
    self.assertAnswer(one, QSizeF(2.5, 4.0))
    self.assertAnswer(other.rheight().value, 1.5)
    self.assertAnswer(other, QSizeF(6.25, 1.5))
    self.assertAnswer(empty.rheight().value, -1.0)
    self.assertAnswer(empty, QSizeF(-1.0, -1.0))

  def test_rwidth(self) -> None:
    """What 'rwidth' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal &QSizeF::rwidth()
    self.assertAnswer(one.rwidth().value, 2.5)
    self.assertAnswer(one, QSizeF(2.5, 4.0))
    self.assertAnswer(other.rwidth().value, 6.25)
    self.assertAnswer(other, QSizeF(6.25, 1.5))
    self.assertAnswer(empty.rwidth().value, -1.0)
    self.assertAnswer(empty, QSizeF(-1.0, -1.0))
