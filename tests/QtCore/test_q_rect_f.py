"""
TestQRectF asks each function of QRectF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMarginsF, QPointF, QRect, QRectF, QSizeF

from tests.charon_test import CharonTest


class TestQRectF(CharonTest):
  """The functions of QRectF."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRectF(1.5, 2.0, 40.0, 30.5)
    self.other = QRectF(-5.25, 10.0, 25.0, 15.0)
    self.empty = QRectF()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRectF::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRectF::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRectF::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRectF QRectF::normalized() const
    self.assertAnswer(one.normalized(), QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(other.normalized(), QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(empty.normalized(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::left() const
    self.assertAnswer(one.left(), 1.5)
    self.assertAnswer(other.left(), -5.25)
    self.assertAnswer(empty.left(), 0.0)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::top() const
    self.assertAnswer(one.top(), 2.0)
    self.assertAnswer(other.top(), 10.0)
    self.assertAnswer(empty.top(), 0.0)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::right() const
    self.assertAnswer(one.right(), 41.5)
    self.assertAnswer(other.right(), 19.75)
    self.assertAnswer(empty.right(), 0.0)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::bottom() const
    self.assertAnswer(one.bottom(), 32.5)
    self.assertAnswer(other.bottom(), 25.0)
    self.assertAnswer(empty.bottom(), 0.0)

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::x() const
    self.assertAnswer(one.x(), 1.5)
    self.assertAnswer(other.x(), -5.25)
    self.assertAnswer(empty.x(), 0.0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::y() const
    self.assertAnswer(one.y(), 2.0)
    self.assertAnswer(other.y(), 10.0)
    self.assertAnswer(empty.y(), 0.0)

  def test_top_left(self) -> None:
    """What 'topLeft' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QRectF::topLeft() const
    self.assertAnswer(one.topLeft(), QPointF(1.5, 2.0))
    self.assertAnswer(other.topLeft(), QPointF(-5.25, 10.0))
    self.assertAnswer(empty.topLeft(), QPointF(0.0, 0.0))

  def test_bottom_right(self) -> None:
    """What 'bottomRight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QRectF::bottomRight() const
    self.assertAnswer(one.bottomRight(), QPointF(41.5, 32.5))
    self.assertAnswer(other.bottomRight(), QPointF(19.75, 25.0))
    self.assertAnswer(empty.bottomRight(), QPointF(0.0, 0.0))

  def test_top_right(self) -> None:
    """What 'topRight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QRectF::topRight() const
    self.assertAnswer(one.topRight(), QPointF(41.5, 2.0))
    self.assertAnswer(other.topRight(), QPointF(19.75, 10.0))
    self.assertAnswer(empty.topRight(), QPointF(0.0, 0.0))

  def test_bottom_left(self) -> None:
    """What 'bottomLeft' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QRectF::bottomLeft() const
    self.assertAnswer(one.bottomLeft(), QPointF(1.5, 32.5))
    self.assertAnswer(other.bottomLeft(), QPointF(-5.25, 25.0))
    self.assertAnswer(empty.bottomLeft(), QPointF(0.0, 0.0))

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QRectF::center() const
    self.assertAnswer(one.center(), QPointF(21.5, 17.25))
    self.assertAnswer(other.center(), QPointF(7.25, 17.5))
    self.assertAnswer(empty.center(), QPointF(0.0, 0.0))

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::translated(qreal dx, qreal dy) const
    self.assertAnswer(
        one.translated(1.5, 0.25), QRectF(3.0, 2.25, 40.0, 30.5))
    self.assertAnswer(
        other.translated(0.25, 3.0), QRectF(-5.0, 13.0, 25.0, 15.0))
    #  QRectF QRectF::translated(const QPointF &p) const
    self.assertAnswer(
        one.translated(QPointF(1.5, -2.0)), QRectF(3.0, 0.0, 40.0, 30.5))
    self.assertAnswer(
        other.translated(QPointF(-0.75, 3.25)),
        QRectF(-6.0, 13.25, 25.0, 15.0))

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRectF QRectF::transposed() const
    self.assertAnswer(one.transposed(), QRectF(1.5, 2.0, 30.5, 40.0))
    self.assertAnswer(other.transposed(), QRectF(-5.25, 10.0, 15.0, 25.0))
    self.assertAnswer(empty.transposed(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_adjusted(self) -> None:
    """What 'adjusted' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::adjusted(qreal x1, qreal y1, qreal x2, qreal y2) const
    self.assertAnswer(
        one.adjusted(1.5, 0.25, 3.0, -2.5), QRectF(3.0, 2.25, 41.5, 27.75))
    self.assertAnswer(
        other.adjusted(0.25, 3.0, -2.5, 1.5),
        QRectF(-5.0, 13.0, 22.25, 13.5))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSizeF QRectF::size() const
    self.assertAnswer(one.size(), QSizeF(40.0, 30.5))
    self.assertAnswer(other.size(), QSizeF(25.0, 15.0))
    self.assertAnswer(empty.size(), QSizeF(0.0, 0.0))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::width() const
    self.assertAnswer(one.width(), 40.0)
    self.assertAnswer(other.width(), 25.0)
    self.assertAnswer(empty.width(), 0.0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QRectF::height() const
    self.assertAnswer(one.height(), 30.5)
    self.assertAnswer(other.height(), 15.0)
    self.assertAnswer(empty.height(), 0.0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QRectF::contains(const QRectF &r) const
    self.assertAnswer(one.contains(other), False)
    self.assertAnswer(other.contains(one), False)
    self.assertAnswer(one.contains(one), True)
    self.assertAnswer(other.contains(QRectF(-5.25, 10.0, 25.0, 15.0)), True)
    #  bool QRectF::contains(const QPointF &p) const
    self.assertAnswer(one.contains(QPointF(1.5, -2.0)), False)
    self.assertAnswer(other.contains(QPointF(-0.75, 3.25)), False)
    self.assertAnswer(one.contains(QPointF(4.0, 0.5)), False)
    self.assertAnswer(other.contains(QPointF(1.5, -2.0)), False)
    #  bool QRectF::contains(qreal x, qreal y) const
    self.assertAnswer(one.contains(1.5, 0.25), False)
    self.assertAnswer(other.contains(0.25, 3.0), False)
    self.assertAnswer(one.contains(3.0, -2.5), False)
    self.assertAnswer(other.contains(-2.5, 1.5), False)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::united(const QRectF &other) const
    self.assertAnswer(one.united(other), QRectF(-5.25, 2.0, 46.75, 30.5))
    self.assertAnswer(other.united(one), QRectF(-5.25, 2.0, 46.75, 30.5))

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::intersected(const QRectF &other) const
    self.assertAnswer(one.intersected(other), QRectF(1.5, 10.0, 18.25, 15.0))
    self.assertAnswer(other.intersected(one), QRectF(1.5, 10.0, 18.25, 15.0))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QRectF::intersects(const QRectF &r) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(
        other.intersects(QRectF(-5.25, 10.0, 25.0, 15.0)), True)

  def test_margins_added(self) -> None:
    """What 'marginsAdded' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::marginsAdded(const QMarginsF &margins) const
    self.assertAnswer(
        one.marginsAdded(QMarginsF(1.5, 2.0, 3.25, 4.0)),
        QRectF(0.0, 0.0, 44.75, 36.5))
    self.assertAnswer(
        other.marginsAdded(QMarginsF(9.0, 7.5, 5.0, 6.25)),
        QRectF(-14.25, 2.5, 39.0, 28.75))

  def test_margins_removed(self) -> None:
    """What 'marginsRemoved' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::marginsRemoved(const QMarginsF &margins) const
    self.assertAnswer(
        one.marginsRemoved(QMarginsF(1.5, 2.0, 3.25, 4.0)),
        QRectF(3.0, 4.0, 35.25, 24.5))
    self.assertAnswer(
        other.marginsRemoved(QMarginsF(9.0, 7.5, 5.0, 6.25)),
        QRectF(3.75, 17.5, 11.0, 1.25))

  def test_to_rect(self) -> None:
    """What 'toRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QRectF::toRect() const
    self.assertAnswer(one.toRect(), QRect(2, 2, 40, 31))
    self.assertAnswer(other.toRect(), QRect(-5, 10, 25, 15))
    self.assertAnswer(empty.toRect(), QRect(0, 0, 0, 0))

  def test_to_aligned_rect(self) -> None:
    """What 'toAlignedRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QRectF::toAlignedRect() const
    self.assertAnswer(one.toAlignedRect(), QRect(1, 2, 41, 31))
    self.assertAnswer(other.toAlignedRect(), QRect(-6, 10, 26, 15))
    self.assertAnswer(empty.toAlignedRect(), QRect(0, 0, 0, 0))

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::setLeft(qreal pos)
    one.setLeft(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, 30.5))
    other.setLeft(0.25)
    self.assertAnswer(other, QRectF(0.25, 10.0, 19.5, 15.0))

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QRectF::setTop(qreal pos)
    one.setTop(1.5)
    self.assertAnswer(one, QRectF(1.5, 1.5, 40.0, 31.0))
    other.setTop(0.25)
    self.assertAnswer(other, QRectF(-5.25, 0.25, 25.0, 24.75))

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::setRight(qreal pos)
    one.setRight(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 0.0, 30.5))
    other.setRight(0.25)
    self.assertAnswer(other, QRectF(-5.25, 10.0, 5.5, 15.0))

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QRectF::setBottom(qreal pos)
    one.setBottom(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, -0.5))
    other.setBottom(0.25)
    self.assertAnswer(other, QRectF(-5.25, 10.0, 25.0, -9.75))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QRectF::setX(qreal pos)
    one.setX(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, 30.5))
    other.setX(0.25)
    self.assertAnswer(other, QRectF(0.25, 10.0, 19.5, 15.0))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QRectF::setY(qreal pos)
    one.setY(1.5)
    self.assertAnswer(one, QRectF(1.5, 1.5, 40.0, 31.0))
    other.setY(0.25)
    self.assertAnswer(other, QRectF(-5.25, 0.25, 25.0, 24.75))

  def test_set_top_left(self) -> None:
    """What 'setTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::setTopLeft(const QPointF &p)
    one.setTopLeft(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, -2.0, 40.0, 34.5))
    other.setTopLeft(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-0.75, 3.25, 20.5, 21.75))

  def test_set_bottom_right(self) -> None:
    """What 'setBottomRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::setBottomRight(const QPointF &p)
    one.setBottomRight(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, 2.0, 0.0, -4.0))
    other.setBottomRight(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-5.25, 10.0, 4.5, -6.75))

  def test_set_top_right(self) -> None:
    """What 'setTopRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::setTopRight(const QPointF &p)
    one.setTopRight(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, -2.0, 0.0, 34.5))
    other.setTopRight(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-5.25, 3.25, 4.5, 21.75))

  def test_set_bottom_left(self) -> None:
    """What 'setBottomLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::setBottomLeft(const QPointF &p)
    one.setBottomLeft(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, -4.0))
    other.setBottomLeft(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-0.75, 10.0, 20.5, -6.75))

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QRectF::setRect(qreal x, qreal y, qreal w, qreal h)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QRectF(1.5, 0.25, 3.0, -2.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QRectF(0.25, 3.0, -2.5, 1.5))

  def test_set_coords(self) -> None:
    """What 'setCoords' answers."""
    one, other = self.one, self.other
    #  void QRectF::setCoords(qreal x1, qreal y1, qreal x2, qreal y2)
    one.setCoords(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QRectF(1.5, 0.25, 1.5, -2.75))
    other.setCoords(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QRectF(0.25, 3.0, -2.75, -1.5))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QRectF::setWidth(qreal w)
    one.setWidth(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 1.5, 30.5))
    other.setWidth(0.25)
    self.assertAnswer(other, QRectF(-5.25, 10.0, 0.25, 15.0))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QRectF::setHeight(qreal h)
    one.setHeight(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, 1.5))
    other.setHeight(0.25)
    self.assertAnswer(other, QRectF(-5.25, 10.0, 25.0, 0.25))

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QRectF::setSize(const QSizeF &s)
    one.setSize(QSizeF(2.5, 4.0))
    self.assertAnswer(one, QRectF(1.5, 2.0, 2.5, 4.0))
    other.setSize(QSizeF(6.25, 1.5))
    self.assertAnswer(other, QRectF(-5.25, 10.0, 6.25, 1.5))

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::operator|(const QRectF &r) const
    self.assertAnswer(one | other, QRectF(-5.25, 2.0, 46.75, 30.5))
    self.assertAnswer(other | one, QRectF(-5.25, 2.0, 46.75, 30.5))

  def test_and(self) -> None:
    """What 'operator&' answers."""
    one, other = self.one, self.other
    #  QRectF QRectF::operator&(const QRectF &r) const
    self.assertAnswer(one & other, QRectF(1.5, 10.0, 18.25, 15.0))
    self.assertAnswer(other & one, QRectF(1.5, 10.0, 18.25, 15.0))

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QRectF &QRectF::operator|=(const QRectF &r)
    one |= other
    self.assertAnswer(one, QRectF(-5.25, 2.0, 46.75, 30.5))
    other |= one
    self.assertAnswer(other, QRectF(-5.25, 2.0, 46.75, 30.5))

  def test_iand(self) -> None:
    """What 'operator&=' answers."""
    one, other = self.one, self.other
    #  QRectF &QRectF::operator&=(const QRectF &r)
    one &= other
    self.assertAnswer(one, QRectF(1.5, 10.0, 18.25, 15.0))
    other &= one
    self.assertAnswer(other, QRectF(1.5, 10.0, 18.25, 15.0))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QRectF &QRectF::operator+=(const QMarginsF &margins)
    one += QMarginsF(1.5, 2.0, 3.25, 4.0)
    self.assertAnswer(one, QRectF(0.0, 0.0, 44.75, 36.5))
    other += QMarginsF(9.0, 7.5, 5.0, 6.25)
    self.assertAnswer(other, QRectF(-14.25, 2.5, 39.0, 28.75))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QRectF &QRectF::operator-=(const QMarginsF &margins)
    one -= QMarginsF(1.5, 2.0, 3.25, 4.0)
    self.assertAnswer(one, QRectF(3.0, 4.0, 35.25, 24.5))
    other -= QMarginsF(9.0, 7.5, 5.0, 6.25)
    self.assertAnswer(other, QRectF(3.75, 17.5, 11.0, 1.25))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QRectF &lhs, const QRectF &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QRectF(-5.25, 10.0, 25.0, 15.0), True)
    #  bool operator==(const QRectF &lhs, const QRect &rhs)
    self.assertAnswer(one == QRect(2, 3, 40, 30), False)
    self.assertAnswer(other == QRect(-5, 10, 25, 15), False)
    self.assertAnswer(one == QRect(20, 8, 12, 60), False)
    self.assertAnswer(other == QRect(2, 3, 40, 30), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QRectF &lhs, const QRectF &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QRectF(-5.25, 10.0, 25.0, 15.0), False)
    #  bool operator!=(const QRectF &lhs, const QRect &rhs)
    self.assertAnswer(one != QRect(2, 3, 40, 30), True)
    self.assertAnswer(other != QRect(-5, 10, 25, 15), True)
    self.assertAnswer(one != QRect(20, 8, 12, 60), True)
    self.assertAnswer(other != QRect(2, 3, 40, 30), True)

  def test_made(self) -> None:
    """What a new QRectF answers."""
    #  QRectF::QRectF()
    self.assertAnswer(QRectF(), QRectF(0.0, 0.0, 0.0, 0.0))
    #  QRectF::QRectF(const QPointF &topleft, const QSizeF &size)
    self.assertAnswer(
        QRectF(QPointF(1.5, -2.0), QSizeF(2.5, 4.0)),
        QRectF(1.5, -2.0, 2.5, 4.0))
    self.assertAnswer(
        QRectF(QPointF(-0.75, 3.25), QSizeF(6.25, 1.5)),
        QRectF(-0.75, 3.25, 6.25, 1.5))
    #  QRectF::QRectF(const QPointF &topleft, const QPointF &bottomRight)
    self.assertAnswer(
        QRectF(QPointF(1.5, -2.0), QPointF(-0.75, 3.25)),
        QRectF(1.5, -2.0, -2.25, 5.25))
    self.assertAnswer(
        QRectF(QPointF(-0.75, 3.25), QPointF(4.0, 0.5)),
        QRectF(-0.75, 3.25, 4.75, -2.75))
    #  QRectF::QRectF(qreal left, qreal top, qreal width, qreal height)
    self.assertAnswer(
        QRectF(1.5, 0.25, 3.0, -2.5), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        QRectF(0.25, 3.0, -2.5, 1.5), QRectF(0.25, 3.0, -2.5, 1.5))
    #  QRectF::QRectF(const QRect &rect)
    self.assertAnswer(
        QRectF(QRect(2, 3, 40, 30)), QRectF(2.0, 3.0, 40.0, 30.0))
    self.assertAnswer(
        QRectF(QRect(-5, 10, 25, 15)), QRectF(-5.0, 10.0, 25.0, 15.0))
    #  QRectF::QRectF(const QRectF &other)
    self.assertAnswer(
        QRectF(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        QRectF(QRectF(20.0, 8.5, 12.25, 60.0)),
        QRectF(20.0, 8.5, 12.25, 60.0))

  def test_move_left(self) -> None:
    """What 'moveLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveLeft(qreal pos)
    one.moveLeft(1.5)
    self.assertAnswer(one, QRectF(1.5, 2.0, 40.0, 30.5))
    other.moveLeft(0.25)
    self.assertAnswer(other, QRectF(0.25, 10.0, 25.0, 15.0))

  def test_move_top(self) -> None:
    """What 'moveTop' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveTop(qreal pos)
    one.moveTop(1.5)
    self.assertAnswer(one, QRectF(1.5, 1.5, 40.0, 30.5))
    other.moveTop(0.25)
    self.assertAnswer(other, QRectF(-5.25, 0.25, 25.0, 15.0))

  def test_move_right(self) -> None:
    """What 'moveRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveRight(qreal pos)
    one.moveRight(1.5)
    self.assertAnswer(one, QRectF(-38.5, 2.0, 40.0, 30.5))
    other.moveRight(0.25)
    self.assertAnswer(other, QRectF(-24.75, 10.0, 25.0, 15.0))

  def test_move_bottom(self) -> None:
    """What 'moveBottom' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveBottom(qreal pos)
    one.moveBottom(1.5)
    self.assertAnswer(one, QRectF(1.5, -29.0, 40.0, 30.5))
    other.moveBottom(0.25)
    self.assertAnswer(other, QRectF(-5.25, -14.75, 25.0, 15.0))

  def test_move_top_left(self) -> None:
    """What 'moveTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveTopLeft(const QPointF &p)
    one.moveTopLeft(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, -2.0, 40.0, 30.5))
    other.moveTopLeft(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-0.75, 3.25, 25.0, 15.0))

  def test_move_bottom_right(self) -> None:
    """What 'moveBottomRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveBottomRight(const QPointF &p)
    one.moveBottomRight(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(-38.5, -32.5, 40.0, 30.5))
    other.moveBottomRight(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-25.75, -11.75, 25.0, 15.0))

  def test_move_top_right(self) -> None:
    """What 'moveTopRight' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveTopRight(const QPointF &p)
    one.moveTopRight(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(-38.5, -2.0, 40.0, 30.5))
    other.moveTopRight(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-25.75, 3.25, 25.0, 15.0))

  def test_move_bottom_left(self) -> None:
    """What 'moveBottomLeft' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveBottomLeft(const QPointF &p)
    one.moveBottomLeft(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, -32.5, 40.0, 30.5))
    other.moveBottomLeft(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-0.75, -11.75, 25.0, 15.0))

  def test_move_center(self) -> None:
    """What 'moveCenter' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveCenter(const QPointF &p)
    one.moveCenter(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(-18.5, -17.25, 40.0, 30.5))
    other.moveCenter(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-13.25, -4.25, 25.0, 15.0))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QRectF::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    self.assertAnswer(one, QRectF(3.0, 2.25, 40.0, 30.5))
    other.translate(0.25, 3.0)
    self.assertAnswer(other, QRectF(-5.0, 13.0, 25.0, 15.0))
    #  void QRectF::translate(const QPointF &p)
    one.translate(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(4.5, 0.25, 40.0, 30.5))
    other.translate(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-5.75, 16.25, 25.0, 15.0))

  def test_move_to(self) -> None:
    """What 'moveTo' answers."""
    one, other = self.one, self.other
    #  void QRectF::moveTo(qreal x, qreal y)
    one.moveTo(1.5, 0.25)
    self.assertAnswer(one, QRectF(1.5, 0.25, 40.0, 30.5))
    other.moveTo(0.25, 3.0)
    self.assertAnswer(other, QRectF(0.25, 3.0, 25.0, 15.0))
    #  void QRectF::moveTo(const QPointF &p)
    one.moveTo(QPointF(1.5, -2.0))
    self.assertAnswer(one, QRectF(1.5, -2.0, 40.0, 30.5))
    other.moveTo(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QRectF(-0.75, 3.25, 25.0, 15.0))

  def test_get_rect(self) -> None:
    """What 'getRect' answers."""
    one, other = self.one, self.other
    #  void QRectF::getRect(qreal *x, qreal *y, qreal *w, qreal *h) const
    self.assertAnswer(one.getRect(), (1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(other.getRect(), (-5.25, 10.0, 25.0, 15.0))

  def test_get_coords(self) -> None:
    """What 'getCoords' answers."""
    one, other = self.one, self.other
    #  void QRectF::getCoords(qreal *x1, qreal *y1, qreal *x2, qreal *y2)
    #      const
    self.assertAnswer(one.getCoords(), (1.5, 2.0, 41.5, 32.5))
    self.assertAnswer(other.getCoords(), (-5.25, 10.0, 19.75, 25.0))

  def test_adjust(self) -> None:
    """What 'adjust' answers."""
    one, other = self.one, self.other
    #  void QRectF::adjust(qreal x1, qreal y1, qreal x2, qreal y2)
    one.adjust(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QRectF(3.0, 2.25, 41.5, 27.75))
    other.adjust(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QRectF(-5.0, 13.0, 22.25, 13.5))
