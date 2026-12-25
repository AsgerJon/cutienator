"""
TestQLine asks each function of QLine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLine, QLineF, QPoint

from tests.charon_test import CharonTest


class TestQLine(CharonTest):
  """The functions of QLine."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLine(1, -2, 4, 2)
    self.other = QLine(0, 3, -6, 5)
    self.empty = QLine()

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QLine::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_p1(self) -> None:
    """What 'p1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QLine::p1() const
    self.assertAnswer(one.p1(), QPoint(1, -2))
    self.assertAnswer(other.p1(), QPoint(0, 3))
    self.assertAnswer(empty.p1(), QPoint(0, 0))

  def test_p2(self) -> None:
    """What 'p2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QLine::p2() const
    self.assertAnswer(one.p2(), QPoint(4, 2))
    self.assertAnswer(other.p2(), QPoint(-6, 5))
    self.assertAnswer(empty.p2(), QPoint(0, 0))

  def test_x1(self) -> None:
    """What 'x1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::x1() const
    self.assertAnswer(one.x1(), 1)
    self.assertAnswer(other.x1(), 0)
    self.assertAnswer(empty.x1(), 0)

  def test_y1(self) -> None:
    """What 'y1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::y1() const
    self.assertAnswer(one.y1(), -2)
    self.assertAnswer(other.y1(), 3)
    self.assertAnswer(empty.y1(), 0)

  def test_x2(self) -> None:
    """What 'x2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::x2() const
    self.assertAnswer(one.x2(), 4)
    self.assertAnswer(other.x2(), -6)
    self.assertAnswer(empty.x2(), 0)

  def test_y2(self) -> None:
    """What 'y2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::y2() const
    self.assertAnswer(one.y2(), 2)
    self.assertAnswer(other.y2(), 5)
    self.assertAnswer(empty.y2(), 0)

  def test_dx(self) -> None:
    """What 'dx' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::dx() const
    self.assertAnswer(one.dx(), 3)
    self.assertAnswer(other.dx(), -6)
    self.assertAnswer(empty.dx(), 0)

  def test_dy(self) -> None:
    """What 'dy' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  int QLine::dy() const
    self.assertAnswer(one.dy(), 4)
    self.assertAnswer(other.dy(), 2)
    self.assertAnswer(empty.dy(), 0)

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QLine QLine::translated(const QPoint &p) const
    self.assertAnswer(one.translated(QPoint(3, -4)), QLine(4, -6, 7, -2))
    self.assertAnswer(other.translated(QPoint(-7, 5)), QLine(-7, 8, -13, 10))
    #  QLine QLine::translated(int dx, int dy) const
    self.assertAnswer(one.translated(2, 3), QLine(3, 1, 6, 5))
    self.assertAnswer(other.translated(3, 5), QLine(3, 8, -3, 10))

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPoint QLine::center() const
    self.assertAnswer(one.center(), QPoint(2, 0))
    self.assertAnswer(other.center(), QPoint(-3, 4))
    self.assertAnswer(empty.center(), QPoint(0, 0))

  def test_to_line_f(self) -> None:
    """What 'toLineF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLineF QLine::toLineF() const
    self.assertAnswer(one.toLineF(), QLineF(1.0, -2.0, 4.0, 2.0))
    self.assertAnswer(other.toLineF(), QLineF(0.0, 3.0, -6.0, 5.0))
    self.assertAnswer(empty.toLineF(), QLineF(0.0, 0.0, 0.0, 0.0))

  def test_set_p1(self) -> None:
    """What 'setP1' answers."""
    one, other = self.one, self.other
    #  void QLine::setP1(const QPoint &p1)
    one.setP1(QPoint(3, -4))
    self.assertAnswer(one, QLine(3, -4, 4, 2))
    other.setP1(QPoint(-7, 5))
    self.assertAnswer(other, QLine(-7, 5, -6, 5))

  def test_set_p2(self) -> None:
    """What 'setP2' answers."""
    one, other = self.one, self.other
    #  void QLine::setP2(const QPoint &p2)
    one.setP2(QPoint(3, -4))
    self.assertAnswer(one, QLine(1, -2, 3, -4))
    other.setP2(QPoint(-7, 5))
    self.assertAnswer(other, QLine(0, 3, -7, 5))

  def test_set_points(self) -> None:
    """What 'setPoints' answers."""
    one, other = self.one, self.other
    #  void QLine::setPoints(const QPoint &p1, const QPoint &p2)
    one.setPoints(QPoint(3, -4), QPoint(-7, 5))
    self.assertAnswer(one, QLine(3, -4, -7, 5))
    other.setPoints(QPoint(-7, 5), QPoint(12, 9))
    self.assertAnswer(other, QLine(-7, 5, 12, 9))

  def test_set_line(self) -> None:
    """What 'setLine' answers."""
    one, other = self.one, self.other
    #  void QLine::setLine(int x1, int y1, int x2, int y2)
    one.setLine(2, 3, 5, 7)
    self.assertAnswer(one, QLine(2, 3, 5, 7))
    other.setLine(3, 5, 7, 2)
    self.assertAnswer(other, QLine(3, 5, 7, 2))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLine &lhs, const QLine &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLine(0, 3, -6, 5), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLine &lhs, const QLine &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLine(0, 3, -6, 5), False)

  def test_made(self) -> None:
    """What a new QLine answers."""
    #  QLine::QLine()
    self.assertAnswer(QLine(), QLine(0, 0, 0, 0))
    #  QLine::QLine(const QPoint &pt1, const QPoint &pt2)
    self.assertAnswer(
        QLine(QPoint(3, -4), QPoint(-7, 5)), QLine(3, -4, -7, 5))
    self.assertAnswer(
        QLine(QPoint(-7, 5), QPoint(12, 9)), QLine(-7, 5, 12, 9))
    #  QLine::QLine(int x1, int y1, int x2, int y2)
    self.assertAnswer(QLine(2, 3, 5, 7), QLine(2, 3, 5, 7))
    self.assertAnswer(QLine(3, 5, 7, 2), QLine(3, 5, 7, 2))
    #  QLine::QLine(const QLine &other)
    self.assertAnswer(QLine(QLine(0, 3, -6, 5)), QLine(0, 3, -6, 5))
    self.assertAnswer(QLine(QLine(7, 1, 2, 8)), QLine(7, 1, 2, 8))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QLine::translate(const QPoint &p)
    one.translate(QPoint(3, -4))
    self.assertAnswer(one, QLine(4, -6, 7, -2))
    other.translate(QPoint(-7, 5))
    self.assertAnswer(other, QLine(-7, 8, -13, 10))
    #  void QLine::translate(int dx, int dy)
    one.translate(2, 3)
    self.assertAnswer(one, QLine(6, -3, 9, 1))
    other.translate(3, 5)
    self.assertAnswer(other, QLine(-4, 13, -10, 15))
