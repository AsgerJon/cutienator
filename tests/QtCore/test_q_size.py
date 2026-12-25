"""
TestQSize asks each function of QSize what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QSize, QSizeF, Qt

from tests.charon_test import CharonTest


class TestQSize(CharonTest):
  """The functions of QSize."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSize(30, 20)
    self.other = QSize(7, 45)
    self.empty = QSize()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSize::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), False)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSize::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QSize::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QSize::width() const
    self.assertAnswer(one.width(), 30)
    self.assertAnswer(other.width(), 7)
    self.assertAnswer(empty.width(), -1)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QSize::height() const
    self.assertAnswer(one.height(), 20)
    self.assertAnswer(other.height(), 45)
    self.assertAnswer(empty.height(), -1)

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSize QSize::transposed() const
    self.assertAnswer(one.transposed(), QSize(20, 30))
    self.assertAnswer(other.transposed(), QSize(45, 7))
    self.assertAnswer(empty.transposed(), QSize(-1, -1))

  def test_scaled(self) -> None:
    """What 'scaled' answers."""
    one, other = self.one, self.other
    #  QSize QSize::scaled(int w, int h, Qt::AspectRatioMode mode) const
    self.assertAnswer(
        one.scaled(2, 3, Qt.AspectRatioMode.KeepAspectRatio), QSize(2, 1))
    self.assertAnswer(
        other.scaled(3, 5, Qt.AspectRatioMode.KeepAspectRatioByExpanding),
        QSize(3, 19))
    #  QSize QSize::scaled(const QSize &s, Qt::AspectRatioMode mode) const
    self.assertAnswer(
        one.scaled(other, Qt.AspectRatioMode.KeepAspectRatio), QSize(7, 4))
    self.assertAnswer(
        other.scaled(one, Qt.AspectRatioMode.KeepAspectRatioByExpanding),
        QSize(30, 192))

  def test_expanded_to(self) -> None:
    """What 'expandedTo' answers."""
    one, other = self.one, self.other
    #  QSize QSize::expandedTo(const QSize &a0) const
    self.assertAnswer(one.expandedTo(other), QSize(30, 45))
    self.assertAnswer(other.expandedTo(one), QSize(30, 45))

  def test_bounded_to(self) -> None:
    """What 'boundedTo' answers."""
    one, other = self.one, self.other
    #  QSize QSize::boundedTo(const QSize &a0) const
    self.assertAnswer(one.boundedTo(other), QSize(7, 20))
    self.assertAnswer(other.boundedTo(one), QSize(7, 20))

  def test_grown_by(self) -> None:
    """What 'grownBy' answers."""
    one, other = self.one, self.other
    #  QSize QSize::grownBy(QMargins m) const
    self.assertAnswer(one.grownBy(QMargins(1, 2, 3, 4)), QSize(34, 26))
    self.assertAnswer(other.grownBy(QMargins(9, 7, 5, 6)), QSize(21, 58))

  def test_shrunk_by(self) -> None:
    """What 'shrunkBy' answers."""
    one, other = self.one, self.other
    #  QSize QSize::shrunkBy(QMargins m) const
    self.assertAnswer(one.shrunkBy(QMargins(1, 2, 3, 4)), QSize(26, 14))
    self.assertAnswer(other.shrunkBy(QMargins(9, 7, 5, 6)), QSize(-7, 32))

  def test_to_size_f(self) -> None:
    """What 'toSizeF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSizeF QSize::toSizeF() const
    self.assertAnswer(one.toSizeF(), QSizeF(30.0, 20.0))
    self.assertAnswer(other.toSizeF(), QSizeF(7.0, 45.0))
    self.assertAnswer(empty.toSizeF(), QSizeF(-1.0, -1.0))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QSize::setWidth(int w)
    one.setWidth(2)
    self.assertAnswer(one, QSize(2, 20))
    other.setWidth(3)
    self.assertAnswer(other, QSize(3, 45))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QSize::setHeight(int h)
    one.setHeight(2)
    self.assertAnswer(one, QSize(30, 2))
    other.setHeight(3)
    self.assertAnswer(other, QSize(7, 3))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QSize &QSize::operator+=(const QSize &a0)
    one += other
    self.assertAnswer(one, QSize(37, 65))
    other += one
    self.assertAnswer(other, QSize(44, 110))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QSize &QSize::operator-=(const QSize &a0)
    one -= other
    self.assertAnswer(one, QSize(23, -25))
    other -= one
    self.assertAnswer(other, QSize(-16, 70))

  def test_imul(self) -> None:
    """What 'operator*=' answers."""
    one, other = self.one, self.other
    #  QSize &QSize::operator*=(qreal c)
    one *= 1.5
    self.assertAnswer(one, QSize(45, 30))
    other *= 0.25
    self.assertAnswer(other, QSize(2, 11))

  def test_itruediv(self) -> None:
    """What 'operator/=' answers."""
    one, other = self.one, self.other
    #  QSize &QSize::operator/=(qreal c)
    one /= 1.5
    self.assertAnswer(one, QSize(20, 13))
    other /= 0.25
    self.assertAnswer(other, QSize(28, 180))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QSize &lhs, const QSize &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QSize(7, 45), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QSize &lhs, const QSize &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QSize(7, 45), False)

  def test_add(self) -> None:
    """What 'operator+' answers."""
    one, other = self.one, self.other
    #  QSize operator+(const QSize &s1, const QSize &s2)
    self.assertAnswer(one + other, QSize(37, 65))
    self.assertAnswer(other + one, QSize(37, 65))

  def test_sub(self) -> None:
    """What 'operator-' answers."""
    one, other = self.one, self.other
    #  QSize operator-(const QSize &s1, const QSize &s2)
    self.assertAnswer(one - other, QSize(23, -25))
    self.assertAnswer(other - one, QSize(-23, 25))

  def test_mul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QSize operator*(const QSize &s, qreal c)
    self.assertAnswer(one * 1.5, QSize(45, 30))
    self.assertAnswer(other * 0.25, QSize(2, 11))

  def test_rmul(self) -> None:
    """What 'operator*' answers."""
    one, other = self.one, self.other
    #  QSize operator*(qreal c, const QSize &s)
    self.assertAnswer(1.5 * one, QSize(45, 30))
    self.assertAnswer(0.25 * other, QSize(2, 11))

  def test_truediv(self) -> None:
    """What 'operator/' answers."""
    one, other = self.one, self.other
    #  QSize operator/(const QSize &s, qreal c)
    self.assertAnswer(one / 1.5, QSize(20, 13))
    self.assertAnswer(other / 0.25, QSize(28, 180))

  def test_made(self) -> None:
    """What a new QSize answers."""
    #  QSize::QSize()
    self.assertAnswer(QSize(), QSize(-1, -1))
    #  QSize::QSize(int w, int h)
    self.assertAnswer(QSize(2, 3), QSize(2, 3))
    self.assertAnswer(QSize(3, 5), QSize(3, 5))
    #  QSize::QSize(const QSize &other)
    self.assertAnswer(QSize(QSize(7, 45)), QSize(7, 45))
    self.assertAnswer(QSize(QSize(16, 12)), QSize(16, 12))

  def test_transpose(self) -> None:
    """What 'transpose' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  void QSize::transpose()
    one.transpose()
    self.assertAnswer(one, QSize(20, 30))
    other.transpose()
    self.assertAnswer(other, QSize(45, 7))
    empty.transpose()
    self.assertAnswer(empty, QSize(-1, -1))

  def test_scale(self) -> None:
    """What 'scale' answers."""
    one, other = self.one, self.other
    #  void QSize::scale(int w, int h, Qt::AspectRatioMode mode)
    one.scale(2, 3, Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(one, QSize(2, 1))
    other.scale(3, 5, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(other, QSize(3, 19))
    #  void QSize::scale(const QSize &s, Qt::AspectRatioMode mode)
    one.scale(other, Qt.AspectRatioMode.KeepAspectRatio)
    self.assertAnswer(one, QSize(3, 1))
    other.scale(one, Qt.AspectRatioMode.KeepAspectRatioByExpanding)
    self.assertAnswer(other, QSize(3, 19))

  def test_rheight(self) -> None:
    """What 'rheight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int &QSize::rheight()
    self.assertAnswer(one.rheight().value, 20)
    self.assertAnswer(one, QSize(30, 20))
    self.assertAnswer(other.rheight().value, 45)
    self.assertAnswer(other, QSize(7, 45))
    self.assertAnswer(empty.rheight().value, -1)
    self.assertAnswer(empty, QSize(-1, -1))

  def test_rwidth(self) -> None:
    """What 'rwidth' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int &QSize::rwidth()
    self.assertAnswer(one.rwidth().value, 30)
    self.assertAnswer(one, QSize(30, 20))
    self.assertAnswer(other.rwidth().value, 7)
    self.assertAnswer(other, QSize(7, 45))
    self.assertAnswer(empty.rwidth().value, -1)
    self.assertAnswer(empty, QSize(-1, -1))
