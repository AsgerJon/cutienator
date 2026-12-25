"""
TestQRect asks each function of QRect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QMargins, QPoint, QRect, QRectF, QSize

from tests.charon_test import CharonTest


class TestQRect(CharonTest):
  """The functions of QRect."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRect(2, 3, 40, 30)
    self.other = QRect(-5, 10, 25, 15)
    self.empty = QRect()

  def test_span(self) -> None:
    """What 'span' answers."""
    #  QRect QRect::span(const QPoint &p1, const QPoint &p2)
    self.assertAnswer(
        QRect.span(QPoint(3, -4), QPoint(-7, 5)), QRect(-7, -4, 11, 10))
    self.assertAnswer(
        QRect.span(QPoint(-7, 5), QPoint(12, 9)), QRect(-7, 5, 20, 5))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRect::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRect::isEmpty() const
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(empty.isEmpty(), True)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QRect::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(empty.isValid(), False)

  def test_left(self) -> None:
    """What 'left' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::left() const
    self.assertAnswer(one.left(), 2)
    self.assertAnswer(other.left(), -5)
    self.assertAnswer(empty.left(), 0)

  def test_top(self) -> None:
    """What 'top' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::top() const
    self.assertAnswer(one.top(), 3)
    self.assertAnswer(other.top(), 10)
    self.assertAnswer(empty.top(), 0)

  def test_right(self) -> None:
    """What 'right' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::right() const
    self.assertAnswer(one.right(), 41)
    self.assertAnswer(other.right(), 19)
    self.assertAnswer(empty.right(), -1)

  def test_bottom(self) -> None:
    """What 'bottom' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::bottom() const
    self.assertAnswer(one.bottom(), 32)
    self.assertAnswer(other.bottom(), 24)
    self.assertAnswer(empty.bottom(), -1)

  def test_normalized(self) -> None:
    """What 'normalized' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QRect::normalized() const
    self.assertAnswer(one.normalized(), QRect(2, 3, 40, 30))
    self.assertAnswer(other.normalized(), QRect(-5, 10, 25, 15))
    self.assertAnswer(empty.normalized(), QRect(0, 0, 0, 0))

  def test_x(self) -> None:
    """What 'x' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::x() const
    self.assertAnswer(one.x(), 2)
    self.assertAnswer(other.x(), -5)
    self.assertAnswer(empty.x(), 0)

  def test_y(self) -> None:
    """What 'y' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::y() const
    self.assertAnswer(one.y(), 3)
    self.assertAnswer(other.y(), 10)
    self.assertAnswer(empty.y(), 0)

  def test_top_left(self) -> None:
    """What 'topLeft' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QRect::topLeft() const
    self.assertAnswer(one.topLeft(), QPoint(2, 3))
    self.assertAnswer(other.topLeft(), QPoint(-5, 10))
    self.assertAnswer(empty.topLeft(), QPoint(0, 0))

  def test_bottom_right(self) -> None:
    """What 'bottomRight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QRect::bottomRight() const
    self.assertAnswer(one.bottomRight(), QPoint(41, 32))
    self.assertAnswer(other.bottomRight(), QPoint(19, 24))
    self.assertAnswer(empty.bottomRight(), QPoint(-1, -1))

  def test_top_right(self) -> None:
    """What 'topRight' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QRect::topRight() const
    self.assertAnswer(one.topRight(), QPoint(41, 3))
    self.assertAnswer(other.topRight(), QPoint(19, 10))
    self.assertAnswer(empty.topRight(), QPoint(-1, 0))

  def test_bottom_left(self) -> None:
    """What 'bottomLeft' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QRect::bottomLeft() const
    self.assertAnswer(one.bottomLeft(), QPoint(2, 32))
    self.assertAnswer(other.bottomLeft(), QPoint(-5, 24))
    self.assertAnswer(empty.bottomLeft(), QPoint(0, -1))

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QRect::center() const
    self.assertAnswer(one.center(), QPoint(21, 17))
    self.assertAnswer(other.center(), QPoint(7, 17))
    self.assertAnswer(empty.center(), QPoint(0, 0))

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QRect QRect::translated(int dx, int dy) const
    self.assertAnswer(one.translated(2, 3), QRect(4, 6, 40, 30))
    self.assertAnswer(other.translated(3, 5), QRect(-2, 15, 25, 15))
    #  QRect QRect::translated(const QPoint &p) const
    self.assertAnswer(one.translated(QPoint(3, -4)), QRect(5, -1, 40, 30))
    self.assertAnswer(
        other.translated(QPoint(-7, 5)), QRect(-12, 15, 25, 15))

  def test_transposed(self) -> None:
    """What 'transposed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QRect::transposed() const
    self.assertAnswer(one.transposed(), QRect(2, 3, 30, 40))
    self.assertAnswer(other.transposed(), QRect(-5, 10, 15, 25))
    self.assertAnswer(empty.transposed(), QRect(0, 0, 0, 0))

  def test_adjusted(self) -> None:
    """What 'adjusted' answers."""
    one, other = self.one, self.other
    #  QRect QRect::adjusted(int x1, int y1, int x2, int y2) const
    self.assertAnswer(one.adjusted(2, 3, 5, 7), QRect(4, 6, 43, 34))
    self.assertAnswer(other.adjusted(3, 5, 7, 2), QRect(-2, 15, 29, 12))

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QSize QRect::size() const
    self.assertAnswer(one.size(), QSize(40, 30))
    self.assertAnswer(other.size(), QSize(25, 15))
    self.assertAnswer(empty.size(), QSize(0, 0))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::width() const
    self.assertAnswer(one.width(), 40)
    self.assertAnswer(other.width(), 25)
    self.assertAnswer(empty.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QRect::height() const
    self.assertAnswer(one.height(), 30)
    self.assertAnswer(other.height(), 15)
    self.assertAnswer(empty.height(), 0)

  def test_contains(self) -> None:
    """What 'contains' answers."""
    one, other = self.one, self.other
    #  bool QRect::contains(const QRect &r, bool proper) const
    self.assertAnswer(one.contains(other, True), False)
    self.assertAnswer(other.contains(one, False), False)
    self.assertAnswer(one.contains(one, True), False)
    self.assertAnswer(other.contains(QRect(-5, 10, 25, 15), False), True)
    self.assertAnswer(one.contains(other), False)
    #  bool QRect::contains(const QPoint &p, bool proper) const
    self.assertAnswer(one.contains(QPoint(3, -4), True), False)
    self.assertAnswer(other.contains(QPoint(-7, 5), False), False)
    self.assertAnswer(one.contains(QPoint(12, 9), True), True)
    self.assertAnswer(other.contains(QPoint(3, -4), False), False)
    self.assertAnswer(one.contains(QPoint(3, -4)), False)
    #  bool QRect::contains(int x, int y) const
    self.assertAnswer(one.contains(2, 3), True)
    self.assertAnswer(other.contains(3, 5), False)
    self.assertAnswer(one.contains(5, 7), True)
    self.assertAnswer(other.contains(7, 2), False)
    #  bool QRect::contains(int x, int y, bool proper) const
    self.assertAnswer(one.contains(2, 3, True), False)
    self.assertAnswer(other.contains(3, 5, False), False)
    self.assertAnswer(one.contains(5, 7, True), True)
    self.assertAnswer(other.contains(7, 2, False), False)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QRect QRect::united(const QRect &other) const
    self.assertAnswer(one.united(other), QRect(-5, 3, 47, 30))
    self.assertAnswer(other.united(one), QRect(-5, 3, 47, 30))

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QRect QRect::intersected(const QRect &other) const
    self.assertAnswer(one.intersected(other), QRect(2, 10, 18, 15))
    self.assertAnswer(other.intersected(one), QRect(2, 10, 18, 15))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QRect::intersects(const QRect &r) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(other.intersects(QRect(-5, 10, 25, 15)), True)

  def test_margins_added(self) -> None:
    """What 'marginsAdded' answers."""
    one, other = self.one, self.other
    #  QRect QRect::marginsAdded(const QMargins &margins) const
    self.assertAnswer(
        one.marginsAdded(QMargins(1, 2, 3, 4)), QRect(1, 1, 44, 36))
    self.assertAnswer(
        other.marginsAdded(QMargins(9, 7, 5, 6)), QRect(-14, 3, 39, 28))

  def test_margins_removed(self) -> None:
    """What 'marginsRemoved' answers."""
    one, other = self.one, self.other
    #  QRect QRect::marginsRemoved(const QMargins &margins) const
    self.assertAnswer(
        one.marginsRemoved(QMargins(1, 2, 3, 4)), QRect(3, 5, 36, 24))
    self.assertAnswer(
        other.marginsRemoved(QMargins(9, 7, 5, 6)), QRect(4, 17, 11, 2))

  def test_to_rect_f(self) -> None:
    """What 'toRectF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRectF QRect::toRectF() const
    self.assertAnswer(one.toRectF(), QRectF(2.0, 3.0, 40.0, 30.0))
    self.assertAnswer(other.toRectF(), QRectF(-5.0, 10.0, 25.0, 15.0))
    self.assertAnswer(empty.toRectF(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_set_left(self) -> None:
    """What 'setLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::setLeft(int pos)
    one.setLeft(2)
    self.assertAnswer(one, QRect(2, 3, 40, 30))
    other.setLeft(3)
    self.assertAnswer(other, QRect(3, 10, 17, 15))

  def test_set_top(self) -> None:
    """What 'setTop' answers."""
    one, other = self.one, self.other
    #  void QRect::setTop(int pos)
    one.setTop(2)
    self.assertAnswer(one, QRect(2, 2, 40, 31))
    other.setTop(3)
    self.assertAnswer(other, QRect(-5, 3, 25, 22))

  def test_set_right(self) -> None:
    """What 'setRight' answers."""
    one, other = self.one, self.other
    #  void QRect::setRight(int pos)
    one.setRight(2)
    self.assertAnswer(one, QRect(2, 3, 1, 30))
    other.setRight(3)
    self.assertAnswer(other, QRect(-5, 10, 9, 15))

  def test_set_bottom(self) -> None:
    """What 'setBottom' answers."""
    one, other = self.one, self.other
    #  void QRect::setBottom(int pos)
    one.setBottom(2)
    self.assertAnswer(one, QRect(2, 3, 40, 0))
    other.setBottom(3)
    self.assertAnswer(other, QRect(-5, 10, 25, -6))

  def test_set_x(self) -> None:
    """What 'setX' answers."""
    one, other = self.one, self.other
    #  void QRect::setX(int x)
    one.setX(2)
    self.assertAnswer(one, QRect(2, 3, 40, 30))
    other.setX(3)
    self.assertAnswer(other, QRect(3, 10, 17, 15))

  def test_set_y(self) -> None:
    """What 'setY' answers."""
    one, other = self.one, self.other
    #  void QRect::setY(int y)
    one.setY(2)
    self.assertAnswer(one, QRect(2, 2, 40, 31))
    other.setY(3)
    self.assertAnswer(other, QRect(-5, 3, 25, 22))

  def test_set_top_left(self) -> None:
    """What 'setTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::setTopLeft(const QPoint &p)
    one.setTopLeft(QPoint(3, -4))
    self.assertAnswer(one, QRect(3, -4, 39, 37))
    other.setTopLeft(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-7, 5, 27, 20))

  def test_set_bottom_right(self) -> None:
    """What 'setBottomRight' answers."""
    one, other = self.one, self.other
    #  void QRect::setBottomRight(const QPoint &p)
    one.setBottomRight(QPoint(3, -4))
    self.assertAnswer(one, QRect(2, 3, 2, -6))
    other.setBottomRight(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-5, 10, -1, -4))

  def test_set_top_right(self) -> None:
    """What 'setTopRight' answers."""
    one, other = self.one, self.other
    #  void QRect::setTopRight(const QPoint &p)
    one.setTopRight(QPoint(3, -4))
    self.assertAnswer(one, QRect(2, -4, 2, 37))
    other.setTopRight(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-5, 5, -1, 20))

  def test_set_bottom_left(self) -> None:
    """What 'setBottomLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::setBottomLeft(const QPoint &p)
    one.setBottomLeft(QPoint(3, -4))
    self.assertAnswer(one, QRect(3, 3, 39, -6))
    other.setBottomLeft(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-7, 10, 27, -4))

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QRect::setRect(int x, int y, int w, int h)
    one.setRect(2, 3, 5, 7)
    self.assertAnswer(one, QRect(2, 3, 5, 7))
    other.setRect(3, 5, 7, 2)
    self.assertAnswer(other, QRect(3, 5, 7, 2))

  def test_set_coords(self) -> None:
    """What 'setCoords' answers."""
    one, other = self.one, self.other
    #  void QRect::setCoords(int x1, int y1, int x2, int y2)
    one.setCoords(2, 3, 5, 7)
    self.assertAnswer(one, QRect(2, 3, 4, 5))
    other.setCoords(3, 5, 7, 2)
    self.assertAnswer(other, QRect(3, 5, 5, -2))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QRect::setWidth(int w)
    one.setWidth(2)
    self.assertAnswer(one, QRect(2, 3, 2, 30))
    other.setWidth(3)
    self.assertAnswer(other, QRect(-5, 10, 3, 15))

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void QRect::setHeight(int h)
    one.setHeight(2)
    self.assertAnswer(one, QRect(2, 3, 40, 2))
    other.setHeight(3)
    self.assertAnswer(other, QRect(-5, 10, 25, 3))

  def test_set_size(self) -> None:
    """What 'setSize' answers."""
    one, other = self.one, self.other
    #  void QRect::setSize(const QSize &s)
    one.setSize(QSize(30, 20))
    self.assertAnswer(one, QRect(2, 3, 30, 20))
    other.setSize(QSize(7, 45))
    self.assertAnswer(other, QRect(-5, 10, 7, 45))

  def test_or(self) -> None:
    """What 'operator|' answers."""
    one, other = self.one, self.other
    #  QRect QRect::operator|(const QRect &r) const
    self.assertAnswer(one | other, QRect(-5, 3, 47, 30))
    self.assertAnswer(other | one, QRect(-5, 3, 47, 30))

  def test_and(self) -> None:
    """What 'operator&' answers."""
    one, other = self.one, self.other
    #  QRect QRect::operator&(const QRect &r) const
    self.assertAnswer(one & other, QRect(2, 10, 18, 15))
    self.assertAnswer(other & one, QRect(2, 10, 18, 15))

  def test_ior(self) -> None:
    """What 'operator|=' answers."""
    one, other = self.one, self.other
    #  QRect &QRect::operator|=(const QRect &r)
    one |= other
    self.assertAnswer(one, QRect(-5, 3, 47, 30))
    other |= one
    self.assertAnswer(other, QRect(-5, 3, 47, 30))

  def test_iand(self) -> None:
    """What 'operator&=' answers."""
    one, other = self.one, self.other
    #  QRect &QRect::operator&=(const QRect &r)
    one &= other
    self.assertAnswer(one, QRect(2, 10, 18, 15))
    other &= one
    self.assertAnswer(other, QRect(2, 10, 18, 15))

  def test_iadd(self) -> None:
    """What 'operator+=' answers."""
    one, other = self.one, self.other
    #  QRect &QRect::operator+=(const QMargins &margins)
    one += QMargins(1, 2, 3, 4)
    self.assertAnswer(one, QRect(1, 1, 44, 36))
    other += QMargins(9, 7, 5, 6)
    self.assertAnswer(other, QRect(-14, 3, 39, 28))

  def test_isub(self) -> None:
    """What 'operator-=' answers."""
    one, other = self.one, self.other
    #  QRect &QRect::operator-=(const QMargins &margins)
    one -= QMargins(1, 2, 3, 4)
    self.assertAnswer(one, QRect(3, 5, 36, 24))
    other -= QMargins(9, 7, 5, 6)
    self.assertAnswer(other, QRect(4, 17, 11, 2))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QRect &lhs, const QRect &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QRect(-5, 10, 25, 15), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QRect &lhs, const QRect &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QRect(-5, 10, 25, 15), False)

  def test_made(self) -> None:
    """What a new QRect answers."""
    #  QRect::QRect()
    self.assertAnswer(QRect(), QRect(0, 0, 0, 0))
    #  QRect::QRect(const QPoint &topleft, const QPoint &bottomright)
    self.assertAnswer(
        QRect(QPoint(3, -4), QPoint(-7, 5)), QRect(3, -4, -9, 10))
    self.assertAnswer(
        QRect(QPoint(-7, 5), QPoint(12, 9)), QRect(-7, 5, 20, 5))
    #  QRect::QRect(const QPoint &topleft, const QSize &size)
    self.assertAnswer(
        QRect(QPoint(3, -4), QSize(30, 20)), QRect(3, -4, 30, 20))
    self.assertAnswer(
        QRect(QPoint(-7, 5), QSize(7, 45)), QRect(-7, 5, 7, 45))
    #  QRect::QRect(int left, int top, int width, int height)
    self.assertAnswer(QRect(2, 3, 5, 7), QRect(2, 3, 5, 7))
    self.assertAnswer(QRect(3, 5, 7, 2), QRect(3, 5, 7, 2))
    #  QRect::QRect(const QRect &other)
    self.assertAnswer(QRect(QRect(-5, 10, 25, 15)), QRect(-5, 10, 25, 15))
    self.assertAnswer(QRect(QRect(20, 8, 12, 60)), QRect(20, 8, 12, 60))

  def test_move_left(self) -> None:
    """What 'moveLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::moveLeft(int pos)
    one.moveLeft(2)
    self.assertAnswer(one, QRect(2, 3, 40, 30))
    other.moveLeft(3)
    self.assertAnswer(other, QRect(3, 10, 25, 15))

  def test_move_top(self) -> None:
    """What 'moveTop' answers."""
    one, other = self.one, self.other
    #  void QRect::moveTop(int pos)
    one.moveTop(2)
    self.assertAnswer(one, QRect(2, 2, 40, 30))
    other.moveTop(3)
    self.assertAnswer(other, QRect(-5, 3, 25, 15))

  def test_move_right(self) -> None:
    """What 'moveRight' answers."""
    one, other = self.one, self.other
    #  void QRect::moveRight(int pos)
    one.moveRight(2)
    self.assertAnswer(one, QRect(-37, 3, 40, 30))
    other.moveRight(3)
    self.assertAnswer(other, QRect(-21, 10, 25, 15))

  def test_move_bottom(self) -> None:
    """What 'moveBottom' answers."""
    one, other = self.one, self.other
    #  void QRect::moveBottom(int pos)
    one.moveBottom(2)
    self.assertAnswer(one, QRect(2, -27, 40, 30))
    other.moveBottom(3)
    self.assertAnswer(other, QRect(-5, -11, 25, 15))

  def test_move_top_left(self) -> None:
    """What 'moveTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::moveTopLeft(const QPoint &p)
    one.moveTopLeft(QPoint(3, -4))
    self.assertAnswer(one, QRect(3, -4, 40, 30))
    other.moveTopLeft(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-7, 5, 25, 15))

  def test_move_bottom_right(self) -> None:
    """What 'moveBottomRight' answers."""
    one, other = self.one, self.other
    #  void QRect::moveBottomRight(const QPoint &p)
    one.moveBottomRight(QPoint(3, -4))
    self.assertAnswer(one, QRect(-36, -33, 40, 30))
    other.moveBottomRight(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-31, -9, 25, 15))

  def test_move_top_right(self) -> None:
    """What 'moveTopRight' answers."""
    one, other = self.one, self.other
    #  void QRect::moveTopRight(const QPoint &p)
    one.moveTopRight(QPoint(3, -4))
    self.assertAnswer(one, QRect(-36, -4, 40, 30))
    other.moveTopRight(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-31, 5, 25, 15))

  def test_move_bottom_left(self) -> None:
    """What 'moveBottomLeft' answers."""
    one, other = self.one, self.other
    #  void QRect::moveBottomLeft(const QPoint &p)
    one.moveBottomLeft(QPoint(3, -4))
    self.assertAnswer(one, QRect(3, -33, 40, 30))
    other.moveBottomLeft(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-7, -9, 25, 15))

  def test_move_center(self) -> None:
    """What 'moveCenter' answers."""
    one, other = self.one, self.other
    #  void QRect::moveCenter(const QPoint &p)
    one.moveCenter(QPoint(3, -4))
    self.assertAnswer(one, QRect(-16, -18, 40, 30))
    other.moveCenter(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-19, -2, 25, 15))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QRect::translate(int dx, int dy)
    one.translate(2, 3)
    self.assertAnswer(one, QRect(4, 6, 40, 30))
    other.translate(3, 5)
    self.assertAnswer(other, QRect(-2, 15, 25, 15))
    #  void QRect::translate(const QPoint &p)
    one.translate(QPoint(3, -4))
    self.assertAnswer(one, QRect(7, 2, 40, 30))
    other.translate(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-9, 20, 25, 15))

  def test_move_to(self) -> None:
    """What 'moveTo' answers."""
    one, other = self.one, self.other
    #  void QRect::moveTo(int x, int t)
    one.moveTo(2, 3)
    self.assertAnswer(one, QRect(2, 3, 40, 30))
    other.moveTo(3, 5)
    self.assertAnswer(other, QRect(3, 5, 25, 15))
    #  void QRect::moveTo(const QPoint &p)
    one.moveTo(QPoint(3, -4))
    self.assertAnswer(one, QRect(3, -4, 40, 30))
    other.moveTo(QPoint(-7, 5))
    self.assertAnswer(other, QRect(-7, 5, 25, 15))

  def test_get_rect(self) -> None:
    """What 'getRect' answers."""
    one, other = self.one, self.other
    #  void QRect::getRect(int *x, int *y, int *w, int *h) const
    self.assertAnswer(one.getRect(), (2, 3, 40, 30))
    self.assertAnswer(other.getRect(), (-5, 10, 25, 15))

  def test_get_coords(self) -> None:
    """What 'getCoords' answers."""
    one, other = self.one, self.other
    #  void QRect::getCoords(int *x1, int *y1, int *x2, int *y2) const
    self.assertAnswer(one.getCoords(), (2, 3, 41, 32))
    self.assertAnswer(other.getCoords(), (-5, 10, 19, 24))

  def test_adjust(self) -> None:
    """What 'adjust' answers."""
    one, other = self.one, self.other
    #  void QRect::adjust(int x1, int y1, int x2, int y2)
    one.adjust(2, 3, 5, 7)
    self.assertAnswer(one, QRect(4, 6, 43, 34))
    other.adjust(3, 5, 7, 2)
    self.assertAnswer(other, QRect(-2, 15, 29, 12))
