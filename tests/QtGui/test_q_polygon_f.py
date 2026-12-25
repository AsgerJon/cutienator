"""
TestQPolygonF asks each function of QPolygonF what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPoint, QPointF, QRectF, Qt
from cutienator.QtGui import QGuiApplication, QPolygon, QPolygonF

from tests.charon_test import CharonTest


class TestQPolygonF(CharonTest):
  """The functions of QPolygonF."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPolygonF(
        [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)])
    self.other = QPolygonF(
        [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])
    self.empty = QPolygonF()

  def test_translated(self) -> None:
    """What 'translated' answers."""
    one, other = self.one, self.other
    #  QPolygonF QPolygonF::translated(qreal dx, qreal dy) const
    self.assertAnswer(
        one.translated(1.5, 0.25),
        QPolygonF(
            [QPointF(3.0, 2.25), QPointF(31.5, 4.75), QPointF(16.5, 26.25)]))
    self.assertAnswer(
        other.translated(0.25, 3.0),
        QPolygonF(
            [QPointF(0.25, 3.0), QPointF(9.25, 4.0), QPointF(8.75, 10.0)]))
    #  QPolygonF QPolygonF::translated(const QPointF &offset) const
    self.assertAnswer(
        one.translated(QPointF(1.5, -2.0)),
        QPolygonF(
            [QPointF(3.0, 0.0), QPointF(31.5, 2.5), QPointF(16.5, 24.0)]))
    self.assertAnswer(
        other.translated(QPointF(-0.75, 3.25)),
        QPolygonF(
            [
                QPointF(-0.75, 3.25),
                QPointF(8.25, 4.25),
                QPointF(7.75, 10.25)]))

  def test_to_polygon(self) -> None:
    """What 'toPolygon' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QPolygon QPolygonF::toPolygon() const
    self.assertAnswer(
        one.toPolygon(),
        QPolygon([QPoint(2, 2), QPoint(30, 5), QPoint(15, 26)]))
    self.assertAnswer(
        other.toPolygon(),
        QPolygon([QPoint(0, 0), QPoint(9, 1), QPoint(9, 7)]))
    self.assertAnswer(empty.toPolygon(), QPolygon([]))

  def test_is_closed(self) -> None:
    """What 'isClosed' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  bool QPolygonF::isClosed() const
    self.assertAnswer(one.isClosed(), False)
    self.assertAnswer(other.isClosed(), False)
    self.assertAnswer(empty.isClosed(), False)

  def test_bounding_rect(self) -> None:
    """What 'boundingRect' answers."""
    one, other, empty = self.one, self.other, self.empty
    #  QRectF QPolygonF::boundingRect() const
    self.assertAnswer(one.boundingRect(), QRectF(1.5, 2.0, 28.5, 24.0))
    self.assertAnswer(other.boundingRect(), QRectF(0.0, 0.0, 9.0, 7.0))
    self.assertAnswer(empty.boundingRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_contains_point(self) -> None:
    """What 'containsPoint' answers."""
    one, other = self.one, self.other
    #  bool QPolygonF::containsPoint(const QPointF &pt, Qt::FillRule
    #      fillRule) const
    self.assertAnswer(
        one.containsPoint(QPointF(1.5, -2.0), Qt.FillRule.WindingFill),
        False)
    self.assertAnswer(
        other.containsPoint(QPointF(-0.75, 3.25), Qt.FillRule.WindingFill),
        False)
    self.assertAnswer(
        one.containsPoint(QPointF(4.0, 0.5), Qt.FillRule.WindingFill), False)
    self.assertAnswer(
        other.containsPoint(QPointF(1.5, -2.0), Qt.FillRule.WindingFill),
        False)

  def test_united(self) -> None:
    """What 'united' answers."""
    one, other = self.one, self.other
    #  QPolygonF QPolygonF::united(const QPolygonF &r) const
    self.assertAnswer(
        one.united(other),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.862844702467346, 2.6458635703918723),
                QPointF(30.0, 4.5),
                QPointF(15.0, 26.0),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.united(one),
        QPolygonF(
            [
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.862844702467344, 2.6458635703918723),
                QPointF(30.0, 4.5),
                QPointF(15.0, 26.0),
                QPointF(1.5, 2.0),
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(0.0, 0.0)]))

  def test_intersected(self) -> None:
    """What 'intersected' answers."""
    one, other = self.one, self.other
    #  QPolygonF QPolygonF::intersected(const QPolygonF &r) const
    self.assertAnswer(
        one.intersected(other),
        QPolygonF(
            [
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(8.862844702467346, 2.6458635703918723),
                QPointF(8.5, 7.0),
                QPointF(2.5392706872370265, 2.091164095371669)]))
    self.assertAnswer(
        other.intersected(one),
        QPolygonF(
            [
                QPointF(8.862844702467344, 2.6458635703918723),
                QPointF(8.5, 7.0),
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(8.862844702467344, 2.6458635703918723)]))

  def test_subtracted(self) -> None:
    """What 'subtracted' answers."""
    one, other = self.one, self.other
    #  QPolygonF QPolygonF::subtracted(const QPolygonF &r) const
    self.assertAnswer(
        one.subtracted(other),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(8.5, 7.0),
                QPointF(8.862844702467346, 2.6458635703918723),
                QPointF(30.0, 4.5),
                QPointF(15.0, 26.0),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        other.subtracted(one),
        QPolygonF(
            [
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.862844702467344, 2.6458635703918723),
                QPointF(2.5392706872370265, 2.091164095371669),
                QPointF(0.0, 0.0)]))

  def test_intersects(self) -> None:
    """What 'intersects' answers."""
    one, other = self.one, self.other
    #  bool QPolygonF::intersects(const QPolygonF &r) const
    self.assertAnswer(one.intersects(other), True)
    self.assertAnswer(other.intersects(one), True)
    self.assertAnswer(one.intersects(one), True)
    self.assertAnswer(
        other.intersects(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        True)

  def test_made(self) -> None:
    """What a new QPolygonF answers."""
    #  QPolygonF::QPolygonF()
    self.assertAnswer(QPolygonF(), QPolygonF([]))
    #  QPolygonF::QPolygonF(const QList<QPointF> &v)
    self.assertAnswer(
        QPolygonF(
            QList[QPointF](
                [
                    QPointF(1.5, -2.0),
                    QPointF(-0.75, 3.25),
                    QPointF(4.0, 0.5)])),
        QPolygonF(
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    self.assertAnswer(
        QPolygonF(
            QList[QPointF](
                [
                    QPointF(-0.75, 3.25),
                    QPointF(4.0, 0.5),
                    QPointF(1.5, -2.0)])),
        QPolygonF(
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))
    #  QPolygonF::QPolygonF(const QRectF &r)
    self.assertAnswer(
        QPolygonF(QRectF(1.5, 2.0, 40.0, 30.5)),
        QPolygonF(
            [
                QPointF(1.5, 2.0),
                QPointF(41.5, 2.0),
                QPointF(41.5, 32.5),
                QPointF(1.5, 32.5),
                QPointF(1.5, 2.0)]))
    self.assertAnswer(
        QPolygonF(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QPolygonF(
            [
                QPointF(-5.25, 10.0),
                QPointF(19.75, 10.0),
                QPointF(19.75, 25.0),
                QPointF(-5.25, 25.0),
                QPointF(-5.25, 10.0)]))
    #  QPolygonF::QPolygonF(const QPolygon &a)
    self.assertAnswer(
        QPolygonF(QPolygon([QPoint(1, 2), QPoint(30, 4), QPoint(15, 26)])),
        QPolygonF(
            [QPointF(1.0, 2.0), QPointF(30.0, 4.0), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        QPolygonF(
            QPolygon(
                [QPoint(0, 0), QPoint(9, 1), QPoint(8, 7), QPoint(-1, 5)])),
        QPolygonF(
            [
                QPointF(0.0, 0.0),
                QPointF(9.0, 1.0),
                QPointF(8.0, 7.0),
                QPointF(-1.0, 5.0)]))
    #  QPolygonF::QPolygonF(const QPolygonF &other)
    self.assertAnswer(
        QPolygonF(
            QPolygonF(
                [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])),
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(
        QPolygonF(
            QPolygonF(
                [
                    QPointF(1.5, 2.0),
                    QPointF(30.0, 4.5),
                    QPointF(15.0, 26.0)])),
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPolygonF::swap(QPolygonF &other)
    given = QPolygonF(
        [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)])
    one.swap(given)
    self.assertAnswer(
        one,
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    self.assertAnswer(
        given,
        QPolygonF(
            [QPointF(1.5, 2.0), QPointF(30.0, 4.5), QPointF(15.0, 26.0)]))
    given = QPolygonF(
        [QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)])
    other.swap(given)
    self.assertAnswer(
        other,
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))
    self.assertAnswer(
        given,
        QPolygonF([QPointF(0.0, 0.0), QPointF(9.0, 1.0), QPointF(8.5, 7.0)]))

  def test_translate(self) -> None:
    """What 'translate' answers."""
    one, other = self.one, self.other
    #  void QPolygonF::translate(qreal dx, qreal dy)
    one.translate(1.5, 0.25)
    self.assertAnswer(
        one,
        QPolygonF(
            [QPointF(3.0, 2.25), QPointF(31.5, 4.75), QPointF(16.5, 26.25)]))
    other.translate(0.25, 3.0)
    self.assertAnswer(
        other,
        QPolygonF(
            [QPointF(0.25, 3.0), QPointF(9.25, 4.0), QPointF(8.75, 10.0)]))
    #  void QPolygonF::translate(const QPointF &offset)
    one.translate(QPointF(1.5, -2.0))
    self.assertAnswer(
        one,
        QPolygonF(
            [QPointF(4.5, 0.25), QPointF(33.0, 2.75), QPointF(18.0, 24.25)]))
    other.translate(QPointF(-0.75, 3.25))
    self.assertAnswer(
        other,
        QPolygonF(
            [QPointF(-0.5, 6.25), QPointF(8.5, 7.25), QPointF(8.0, 13.25)]))
