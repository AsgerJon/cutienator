"""
TestQPolygon asks each function of QPolygon what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPoint, QPointF, QRect, Qt
from cutienator.QtGui import QGuiApplication, QPolygon, QPolygonF

from tests.charon_test import CharonTest


class TestQPolygon(CharonTest):
  """The functions of QPolygon."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])
    self.other = QPolygon(
        [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])
    self.empty = QPolygon()

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QPolygon QPolygon::translated(int dx, int dy) const
    self.assertAnswer(
        one.translated(2, 3),
        QPolygon([QPoint(3, 5), QPoint(32, 7), QPoint(17, 29)]))
    self.assertAnswer(
        other.translated(3, 5),
        QPolygon(
            [QPoint(3, 5), QPoint(12, 6), QPoint(11, 12), QPoint(2, 10)]))
    #  QPolygon QPolygon::translated(const QPoint &offset) const
    self.assertAnswer(
        one.translated(QPoint(3, -4)),
        QPolygon([QPoint(4, -2), QPoint(33, 0), QPoint(18, 22)]))
    self.assertAnswer(
        other.translated(QPoint(-7, 5)),
        QPolygon(
            [QPoint(-7, 5), QPoint(2, 6), QPoint(1, 12), QPoint(-8, 10)]))

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRect QPolygon::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRect(1, 2, 30, 25))
    self.assertAnswer(other.boundingRect(), QRect(-1, 0, 11, 8))
    self.assertAnswer(empty.boundingRect(), QRect(0, 0, 0, 0))

  def test_contains_point(self) -> None:
    """What 'containsPoint' answers."""
    one, other = self.one, self.other
    #  bool QPolygon::containsPoint(const QPoint &pt, Qt::FillRule fillRule)
    #      const
    self.assertAnswer(
        one.containsPoint(QPoint(3, -4), Qt.FillRule.WindingFill), False)
    self.assertAnswer(
        other.containsPoint(QPoint(-7, 5), Qt.FillRule.WindingFill), False)
    self.assertAnswer(
        one.containsPoint(QPoint(12, 9), Qt.FillRule.WindingFill), True)
    self.assertAnswer(
        other.containsPoint(QPoint(3, -4), Qt.FillRule.WindingFill), False)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QPolygon QPolygon::united(const QPolygon &r) const
    self.assertAnswer(
        one.united(other),
        QPolygon(
            [
                QPoint(9, 3),
                QPoint(30, 4),
                QPoint(15, 26),
                QPoint(3, 6),
                QPoint(-1, 5),
                QPoint(0, 0),
                QPoint(9, 1),
                QPoint(9, 3)]))
    self.assertAnswer(
        other.united(one),
        QPolygon(
            [
                QPoint(0, 0),
                QPoint(9, 1),
                QPoint(9, 3),
                QPoint(30, 4),
                QPoint(15, 26),
                QPoint(3, 6),
                QPoint(-1, 5),
                QPoint(0, 0)]))

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QPolygon QPolygon::intersected(const QPolygon &r) const
    self.assertAnswer(
        one.intersected(other),
        QPolygon(
            [
                QPoint(1, 2),
                QPoint(9, 3),
                QPoint(8, 7),
                QPoint(3, 6),
                QPoint(1, 2)]))
    self.assertAnswer(
        other.intersected(one),
        QPolygon(
            [
                QPoint(9, 3),
                QPoint(8, 7),
                QPoint(3, 6),
                QPoint(1, 2),
                QPoint(9, 3)]))

  def test_subtracted(self) -> None:
    """What 'subtracted' answers."""
    one, other = self.one, self.other
    #  QPolygon QPolygon::subtracted(const QPolygon &r) const
    self.assertAnswer(
        one.subtracted(other),
        QPolygon(
            [
                QPoint(9, 3),
                QPoint(30, 4),
                QPoint(15, 26),
                QPoint(3, 6),
                QPoint(8, 7),
                QPoint(9, 3)]))
    self.assertAnswer(
        other.subtracted(one),
        QPolygon(
            [
                QPoint(0, 0),
                QPoint(9, 1),
                QPoint(9, 3),
                QPoint(1, 2),
                QPoint(3, 6),
                QPoint(-1, 5),
                QPoint(0, 0)]))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QPolygon::intersects(const QPolygon &r) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(
        other.intersects(
            QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])),
        True)

  def test_to_polygon_f(self) -> None:
    """What 'toPolygonF' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPolygonF QPolygon::toPolygonF() const
    self.assertAnswer(
        one.toPolygonF(),
        QPolygonF(
            [QPointF(1.0, 2.0), QPointF(30.0, 4.0), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        other.toPolygonF(),
        QPolygonF(
            [
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.0, 7.0),
                QPointF(-1.0, 5.0)]))
    self.assertAnswer(empty.toPolygonF(), QPolygonF([]))

  def test_set_point(self) -> None:
    """What 'setPoint' answers."""
    one, other = self.one, self.other
    #  void QPolygon::setPoint(int index, int x, int y)
    one.setPoint(2, 3, 5)
    self.assertAnswer(
        one, QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(3, 5)]))
    other.setPoint(3, 5, 7)
    self.assertAnswer(
        other,
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(5, 7)]))
    #  void QPolygon::setPoint(int index, const QPoint &p)
    one.setPoint(2, QPoint(3, -4))
    self.assertAnswer(
        one, QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(3, -4)]))
    other.setPoint(3, QPoint(-7, 5))
    self.assertAnswer(
        other,
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-7, 5)]))

  def test_made(self) -> None:
    """What a new QPolygon answers."""
    #  QPolygon::QPolygon()
    self.assertAnswer(QPolygon(), QPolygon([]))
    #  QPolygon::QPolygon(const QList<QPoint> &v)
    self.assertAnswer(
        QPolygon(
            QList[QPoint](
                [
                    QPoint(3, -4),
                    QPoint(-7, 5),
                    QPoint(12, 9),
                    QPoint(3, -4),
                    QPoint(-7, 5),
                    QPoint(12, 9),
                    QPoint(3, -4),
                    QPoint(-7, 5)])),
        QPolygon(
            [
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5)]))
    self.assertAnswer(
        QPolygon(
            QList[QPoint](
                [
                    QPoint(-7, 5),
                    QPoint(12, 9),
                    QPoint(3, -4),
                    QPoint(-7, 5),
                    QPoint(12, 9),
                    QPoint(3, -4),
                    QPoint(-7, 5),
                    QPoint(12, 9)])),
        QPolygon(
            [
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9),
                QPoint(3, -4),
                QPoint(-7, 5),
                QPoint(12, 9)]))
    #  QPolygon::QPolygon(const QRect &r, bool closed)
    self.assertAnswer(
        QPolygon(QRect(2, 3, 40, 30), True),
        QPolygon(
            [
                QPoint(2, 3),
                QPoint(42, 3),
                QPoint(42, 33),
                QPoint(2, 33),
                QPoint(2, 3)]))
    self.assertAnswer(
        QPolygon(QRect(-5, 10, 25, 15), False),
        QPolygon(
            [
                QPoint(-5, 10),
                QPoint(20, 10),
                QPoint(20, 25),
                QPoint(-5, 25)]))
    self.assertAnswer(
        QPolygon(QRect(2, 3, 40, 30)),
        QPolygon(
            [QPoint(2, 3), QPoint(42, 3), QPoint(42, 33), QPoint(2, 33)]))
    #  QPolygon::QPolygon(const QPolygon &other)
    self.assertAnswer(
        QPolygon(
            QPolygon(
                [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])),
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))
    self.assertAnswer(
        QPolygon(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])),
        QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPolygon::swap(QPolygon &other)
    given = QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])
    one.swap(given)
    self.assertAnswer(
        one, QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))
    self.assertAnswer(
        given, QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)]))
    given = QPolygon(
        [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])
    other.swap(given)
    self.assertAnswer(
        other,
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))
    self.assertAnswer(
        given,
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)]))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QPolygon::translate(int dx, int dy)
    one.translate(2, 3)
    self.assertAnswer(
        one, QPolygon([QPoint(3, 5), QPoint(32, 7), QPoint(17, 29)]))
    other.translate(3, 5)
    self.assertAnswer(
        other,
        QPolygon(
            [QPoint(3, 5), QPoint(12, 6), QPoint(11, 12), QPoint(2, 10)]))
    #  void QPolygon::translate(const QPoint &offset)
    one.translate(QPoint(3, -4))
    self.assertAnswer(
        one, QPolygon([QPoint(6, 1), QPoint(35, 3), QPoint(20, 25)]))
    other.translate(QPoint(-7, 5))
    self.assertAnswer(
        other,
        QPolygon(
            [QPoint(-4, 10), QPoint(5, 11), QPoint(4, 17), QPoint(-5, 15)]))

  def test_point(self) -> None:
    """What 'point' answers."""
    one, other = self.one, self.other
    #  void QPolygon::point(int i, int *x, int *y) const
    self.assertAnswer(one.point(2), (15, 26))
    self.assertAnswer(other.point(3), (-1, 5))

  def test_put_points(self) -> None:
    """What 'putPoints' answers."""
    one, other = self.one, self.other
    #  void QPolygon::putPoints(int index, int nPoints, const QPolygon &from,
    #      int fromIndex)
    one.putPoints(2, 3, other)
    self.assertAnswer(
        one,
        QPolygon(
            [
                QPoint(1, 2),
                QPoint(30, 4),
                QPoint(0, 0),
                QPoint(9, 1),
                QPoint(8, 7)]))
