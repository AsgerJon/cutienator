"""
TestQLineF asks each function of QLineF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QLine, QLineF, QPointF

from tests.charon_test import CharonTest


class TestQLineF(CharonTest):
  """The functions of QLineF."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLineF(1.5, -2.0, 4.5, 2.0)
    self.other = QLineF(0.25, 3.0, -1.0, 0.5)
    self.empty = QLineF()

  def test_from_polar(self) -> None:
    """What 'fromPolar' answers."""
    #  QLineF QLineF::fromPolar(qreal length, qreal angle)
    self.assertAnswer(
        QLineF.fromPolar(1.5, 0.25),
        QLineF(0.0, 0.0, 1.4999857210811016, -0.006544963927119857))
    self.assertAnswer(
        QLineF.fromPolar(0.25, 3.0),
        QLineF(0.0, 0.0, 0.24965738368864346, -0.013083989060735959))

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QLineF::isNull() const
    self.assertAnswer(one.isNull(), False)
    self.assertAnswer(other.isNull(), False)
    self.assertAnswer(empty.isNull(), True)

  def test_p1(self) -> None:
    """What 'p1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QLineF::p1() const
    self.assertAnswer(one.p1(), QPointF(1.5, -2.0))
    self.assertAnswer(other.p1(), QPointF(0.25, 3.0))
    self.assertAnswer(empty.p1(), QPointF(0.0, 0.0))

  def test_p2(self) -> None:
    """What 'p2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QLineF::p2() const
    self.assertAnswer(one.p2(), QPointF(4.5, 2.0))
    self.assertAnswer(other.p2(), QPointF(-1.0, 0.5))
    self.assertAnswer(empty.p2(), QPointF(0.0, 0.0))

  def test_x1(self) -> None:
    """What 'x1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::x1() const
    self.assertAnswer(one.x1(), 1.5)
    self.assertAnswer(other.x1(), 0.25)
    self.assertAnswer(empty.x1(), 0.0)

  def test_y1(self) -> None:
    """What 'y1' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::y1() const
    self.assertAnswer(one.y1(), -2.0)
    self.assertAnswer(other.y1(), 3.0)
    self.assertAnswer(empty.y1(), 0.0)

  def test_x2(self) -> None:
    """What 'x2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::x2() const
    self.assertAnswer(one.x2(), 4.5)
    self.assertAnswer(other.x2(), -1.0)
    self.assertAnswer(empty.x2(), 0.0)

  def test_y2(self) -> None:
    """What 'y2' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::y2() const
    self.assertAnswer(one.y2(), 2.0)
    self.assertAnswer(other.y2(), 0.5)
    self.assertAnswer(empty.y2(), 0.0)

  def test_dx(self) -> None:
    """What 'dx' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::dx() const
    self.assertAnswer(one.dx(), 3.0)
    self.assertAnswer(other.dx(), -1.25)
    self.assertAnswer(empty.dx(), 0.0)

  def test_dy(self) -> None:
    """What 'dy' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::dy() const
    self.assertAnswer(one.dy(), 4.0)
    self.assertAnswer(other.dy(), -2.5)
    self.assertAnswer(empty.dy(), 0.0)

  def test_length(self) -> None:
    """What 'length' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::length() const
    self.assertAnswer(one.length(), 5.0)
    self.assertAnswer(other.length(), 2.7950849718747373)
    self.assertAnswer(empty.length(), 0.0)

  def test_angle(self) -> None:
    """What 'angle' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  qreal QLineF::angle() const
    self.assertAnswer(one.angle(), 306.86989764584405)
    self.assertAnswer(other.angle(), 116.56505117707799)
    self.assertAnswer(empty.angle(), -0.0)

  def test_angle_to(self) -> None:
    """What 'angleTo' answers."""
    one, other = self.one, self.other
    #  qreal QLineF::angleTo(const QLineF &l) const
    self.assertAnswer(one.angleTo(other), 169.69515353123393)
    self.assertAnswer(other.angleTo(one), 190.30484646876607)

  def test_unit_vector(self) -> None:
    """What 'unitVector' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLineF QLineF::unitVector() const
    self.assertAnswer(one.unitVector(), QLineF(1.5, -2.0, 2.1, -1.2))
    self.assertAnswer(
        other.unitVector(),
        QLineF(0.25, 3.0, -0.19721359549995793, 2.1055728090000843))
    self.assertAnswer(
        empty.unitVector(), QLineF(0.0, 0.0, float('nan'), float('nan')))

  def test_normal_vector(self) -> None:
    """What 'normalVector' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLineF QLineF::normalVector() const
    self.assertAnswer(one.normalVector(), QLineF(1.5, -2.0, 5.5, -5.0))
    self.assertAnswer(other.normalVector(), QLineF(0.25, 3.0, -2.25, 4.25))
    self.assertAnswer(empty.normalVector(), QLineF(0.0, 0.0, 0.0, 0.0))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  IntersectionType QLineF::intersects(const QLineF &l, QPointF
    #      *intersectionPoint) const
    intersectionPoint = QPointF(1.5, -2.0)
    self.assertAnswer(
        one.intersects(other, intersectionPoint),
        QLineF.IntersectionType.UnboundedIntersection)
    self.assertAnswer(intersectionPoint, QPointF(-9.75, -17.0))
    intersectionPoint = QPointF(-0.75, 3.25)
    self.assertAnswer(
        other.intersects(one, intersectionPoint),
        QLineF.IntersectionType.UnboundedIntersection)
    self.assertAnswer(intersectionPoint, QPointF(-9.75, -17.0))
    self.assertAnswer(
        one.intersects(other), QLineF.IntersectionType.UnboundedIntersection)

  def test_point_at(self) -> None:
    """What 'pointAt' answers."""
    one, other = self.one, self.other
    #  QPointF QLineF::pointAt(qreal t) const
    self.assertAnswer(one.pointAt(1.5), QPointF(6.0, 4.0))
    self.assertAnswer(other.pointAt(0.25), QPointF(-0.0625, 2.375))

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QLineF QLineF::translated(const QPointF &p) const
    self.assertAnswer(
        one.translated(QPointF(1.5, -2.0)), QLineF(3.0, -4.0, 6.0, 0.0))
    self.assertAnswer(
        other.translated(QPointF(-0.75, 3.25)),
        QLineF(-0.5, 6.25, -1.75, 3.75))
    #  QLineF QLineF::translated(qreal dx, qreal dy) const
    self.assertAnswer(
        one.translated(1.5, 0.25), QLineF(3.0, -1.75, 6.0, 2.25))
    self.assertAnswer(
        other.translated(0.25, 3.0), QLineF(0.5, 6.0, -0.75, 3.5))

  def test_center(self) -> None:
    """What 'center' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPointF QLineF::center() const
    self.assertAnswer(one.center(), QPointF(3.0, 0.0))
    self.assertAnswer(other.center(), QPointF(-0.375, 1.75))
    self.assertAnswer(empty.center(), QPointF(0.0, 0.0))

  def test_to_line(self) -> None:
    """What 'toLine' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QLine QLineF::toLine() const
    self.assertAnswer(one.toLine(), QLine(2, -2, 5, 2))
    self.assertAnswer(other.toLine(), QLine(0, 3, -1, 1))
    self.assertAnswer(empty.toLine(), QLine(0, 0, 0, 0))

  def test_set_length(self) -> None:
    """What 'setLength' answers."""
    one, other = self.one, self.other
    #  void QLineF::setLength(qreal len)
    one.setLength(1.5)
    self.assertAnswer(one, QLineF(1.5, -2.0, 2.4, -0.7999999999999998))
    other.setLength(0.25)
    self.assertAnswer(
        other, QLineF(0.25, 3.0, 0.13819660112501053, 2.776393202250021))

  def test_set_angle(self) -> None:
    """What 'setAngle' answers."""
    one, other = self.one, self.other
    #  void QLineF::setAngle(qreal angle)
    one.setAngle(1.5)
    self.assertAnswer(
        one, QLineF(1.5, -2.0, 6.498286624877786, -2.130884741539366))
    other.setAngle(0.25)
    self.assertAnswer(
        other, QLineF(0.25, 3.0, 3.0450583646803193, 2.9878041797905635))

  def test_set_p1(self) -> None:
    """What 'setP1' answers."""
    one, other = self.one, self.other
    #  void QLineF::setP1(const QPointF &p1)
    one.setP1(QPointF(1.5, -2.0))
    self.assertAnswer(one, QLineF(1.5, -2.0, 4.5, 2.0))
    other.setP1(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QLineF(-0.75, 3.25, -1.0, 0.5))

  def test_set_p2(self) -> None:
    """What 'setP2' answers."""
    one, other = self.one, self.other
    #  void QLineF::setP2(const QPointF &p2)
    one.setP2(QPointF(1.5, -2.0))
    self.assertAnswer(one, QLineF(1.5, -2.0, 1.5, -2.0))
    other.setP2(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QLineF(0.25, 3.0, -0.75, 3.25))

  def test_set_points(self) -> None:
    """What 'setPoints' answers."""
    one, other = self.one, self.other
    #  void QLineF::setPoints(const QPointF &p1, const QPointF &p2)
    one.setPoints(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(one, QLineF(1.5, -2.0, -0.75, 3.25))
    other.setPoints(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(other, QLineF(-0.75, 3.25, 4.0, 0.5))

  def test_set_line(self) -> None:
    """What 'setLine' answers."""
    one, other = self.one, self.other
    #  void QLineF::setLine(qreal x1, qreal y1, qreal x2, qreal y2)
    one.setLine(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one, QLineF(1.5, 0.25, 3.0, -2.5))
    other.setLine(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other, QLineF(0.25, 3.0, -2.5, 1.5))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QLineF &lhs, const QLineF &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QLineF(0.25, 3.0, -1.0, 0.5), True)
    #  bool operator==(const QLineF &lhs, const QLine &rhs)
    self.assertAnswer(one == QLine(1, -2, 4, 2), False)
    self.assertAnswer(other == QLine(0, 3, -6, 5), False)
    self.assertAnswer(one == QLine(7, 1, 2, 8), False)
    self.assertAnswer(other == QLine(1, -2, 4, 2), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QLineF &lhs, const QLineF &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QLineF(0.25, 3.0, -1.0, 0.5), False)
    #  bool operator!=(const QLineF &lhs, const QLine &rhs)
    self.assertAnswer(one != QLine(1, -2, 4, 2), True)
    self.assertAnswer(other != QLine(0, 3, -6, 5), True)
    self.assertAnswer(one != QLine(7, 1, 2, 8), True)
    self.assertAnswer(other != QLine(1, -2, 4, 2), True)

  def test_made(self) -> None:
    """What a new QLineF answers."""
    #  QLineF::QLineF()
    self.assertAnswer(QLineF(), QLineF(0.0, 0.0, 0.0, 0.0))
    #  QLineF::QLineF(const QPointF &pt1, const QPointF &pt2)
    self.assertAnswer(
        QLineF(QPointF(1.5, -2.0), QPointF(-0.75, 3.25)),
        QLineF(1.5, -2.0, -0.75, 3.25))
    self.assertAnswer(
        QLineF(QPointF(-0.75, 3.25), QPointF(4.0, 0.5)),
        QLineF(-0.75, 3.25, 4.0, 0.5))
    #  QLineF::QLineF(qreal x1, qreal y1, qreal x2, qreal y2)
    self.assertAnswer(
        QLineF(1.5, 0.25, 3.0, -2.5), QLineF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(
        QLineF(0.25, 3.0, -2.5, 1.5), QLineF(0.25, 3.0, -2.5, 1.5))
    #  QLineF::QLineF(const QLine &line)
    self.assertAnswer(
        QLineF(QLine(1, -2, 4, 2)), QLineF(1.0, -2.0, 4.0, 2.0))
    self.assertAnswer(
        QLineF(QLine(0, 3, -6, 5)), QLineF(0.0, 3.0, -6.0, 5.0))
    #  QLineF::QLineF(const QLineF &other)
    self.assertAnswer(
        QLineF(QLineF(0.25, 3.0, -1.0, 0.5)), QLineF(0.25, 3.0, -1.0, 0.5))
    self.assertAnswer(
        QLineF(QLineF(-2.0, 1.0, 6.0, 7.5)), QLineF(-2.0, 1.0, 6.0, 7.5))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QLineF::translate(const QPointF &p)
    one.translate(QPointF(1.5, -2.0))
    self.assertAnswer(one, QLineF(3.0, -4.0, 6.0, 0.0))
    other.translate(QPointF(-0.75, 3.25))
    self.assertAnswer(other, QLineF(-0.5, 6.25, -1.75, 3.75))
    #  void QLineF::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    self.assertAnswer(one, QLineF(4.5, -3.75, 7.5, 0.25))
    other.translate(0.25, 3.0)
    self.assertAnswer(other, QLineF(-0.25, 9.25, -1.5, 6.75))
