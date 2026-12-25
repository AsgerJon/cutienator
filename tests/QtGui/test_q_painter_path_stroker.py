"""
TestQPainterPathStroker asks each function of QPainterPathStroker what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QPointF, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QGuiApplication, QPainterPath
from cutienator.QtGui import QPainterPathStroker, QPen

from tests.charon_test import CharonTest


class TestQPainterPathStroker(CharonTest):
  """The functions of QPainterPathStroker."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPainterPathStroker(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    self.other = QPainterPathStroker()

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPathStroker::width() const
    self.assertAnswer(one.width(), 2.5)
    self.assertAnswer(other.width(), 1.0)

  def test_cap_style(self) -> None:
    """What 'capStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenCapStyle QPainterPathStroker::capStyle() const
    self.assertAnswer(one.capStyle(), Qt.PenCapStyle.SquareCap)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.SquareCap)

  def test_join_style(self) -> None:
    """What 'joinStyle' answers."""
    one, other = self.one, self.other
    #  Qt::PenJoinStyle QPainterPathStroker::joinStyle() const
    self.assertAnswer(one.joinStyle(), Qt.PenJoinStyle.BevelJoin)
    self.assertAnswer(other.joinStyle(), Qt.PenJoinStyle.BevelJoin)

  def test_miter_limit(self) -> None:
    """What 'miterLimit' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPathStroker::miterLimit() const
    self.assertAnswer(one.miterLimit(), 2.0)
    self.assertAnswer(other.miterLimit(), 2.0)

  def test_curve_threshold(self) -> None:
    """What 'curveThreshold' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPathStroker::curveThreshold() const
    self.assertAnswer(one.curveThreshold(), 0.25)
    self.assertAnswer(other.curveThreshold(), 0.25)

  def test_dash_pattern(self) -> None:
    """What 'dashPattern' answers."""
    one, other = self.one, self.other
    #  QList<qreal> QPainterPathStroker::dashPattern() const
    self.assertAnswer(one.dashPattern(), QList[float]([]))
    self.assertAnswer(other.dashPattern(), QList[float]([]))

  def test_dash_offset(self) -> None:
    """What 'dashOffset' answers."""
    one, other = self.one, self.other
    #  qreal QPainterPathStroker::dashOffset() const
    self.assertAnswer(one.dashOffset(), 0.0)
    self.assertAnswer(other.dashOffset(), 0.0)

  def test_create_stroke(self) -> None:
    """What 'createStroke' answers."""
    one, other = self.one, self.other
    #  QPainterPath QPainterPathStroker::createStroke(const QPainterPath
    #      &path) const
    given = one.createStroke(QPainterPath(QPointF(1.5, -2.0)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(1.5, -2.0))
    self.assertAnswer(given.boundingRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(1.5, -2.0, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)
    given = other.createStroke(QPainterPath(QPointF(4.0, 0.5)))
    self.assertIs(type(given), QPainterPath)
    self.assertAnswer(given.capacity(), 1)
    self.assertAnswer(given.currentPosition(), QPointF(4.0, 0.5))
    self.assertAnswer(given.boundingRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.controlPointRect(), QRectF(4.0, 0.5, 0.0, 0.0))
    self.assertAnswer(given.elementCount(), 1)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setWidth(qreal width)
    one.setWidth(1.5)
    self.assertAnswer(one.width(), 1.5)
    other.setWidth(0.25)
    self.assertAnswer(other.width(), 0.25)

  def test_set_cap_style(self) -> None:
    """What 'setCapStyle' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setCapStyle(Qt::PenCapStyle style)
    one.setCapStyle(Qt.PenCapStyle.SquareCap)
    other.setCapStyle(Qt.PenCapStyle.MPenCapStyle)
    self.assertAnswer(other.capStyle(), Qt.PenCapStyle.RoundCap)

  def test_set_join_style(self) -> None:
    """What 'setJoinStyle' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setJoinStyle(Qt::PenJoinStyle style)
    one.setJoinStyle(Qt.PenJoinStyle.BevelJoin)
    other.setJoinStyle(Qt.PenJoinStyle.MPenJoinStyle)
    self.assertAnswer(other.joinStyle(), Qt.PenJoinStyle.RoundJoin)

  def test_set_miter_limit(self) -> None:
    """What 'setMiterLimit' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setMiterLimit(qreal length)
    one.setMiterLimit(1.5)
    self.assertAnswer(one.miterLimit(), 1.5)
    other.setMiterLimit(0.25)
    self.assertAnswer(other.miterLimit(), 0.25)

  def test_set_curve_threshold(self) -> None:
    """What 'setCurveThreshold' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setCurveThreshold(qreal threshold)
    one.setCurveThreshold(1.5)
    self.assertAnswer(one.curveThreshold(), 1.5)
    other.setCurveThreshold(0.25)

  def test_set_dash_pattern(self) -> None:
    """What 'setDashPattern' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setDashPattern(Qt::PenStyle a0)
    one.setDashPattern(Qt.PenStyle.SolidLine)
    other.setDashPattern(Qt.PenStyle.MPenStyle)
    #  void QPainterPathStroker::setDashPattern(const QList<qreal>
    #      &dashPattern)
    one.setDashPattern(
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.dashPattern(),
        QList[float]([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    other.setDashPattern(
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.dashPattern(),
        QList[float]([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))

  def test_set_dash_offset(self) -> None:
    """What 'setDashOffset' answers."""
    one, other = self.one, self.other
    #  void QPainterPathStroker::setDashOffset(qreal offset)
    one.setDashOffset(1.5)
    self.assertAnswer(one.dashOffset(), 1.5)
    other.setDashOffset(0.25)
    self.assertAnswer(other.dashOffset(), 0.25)

  def test_made(self) -> None:
    """What a new QPainterPathStroker answers."""
    #  QPainterPathStroker::QPainterPathStroker()
    made = QPainterPathStroker()
    self.assertAnswer(made.width(), 1.0)
    #  QPainterPathStroker::QPainterPathStroker(const QPen &pen)
    made = QPainterPathStroker(QPen(QBrush(QColor(12, 34, 56)), 2.5))
    made = QPainterPathStroker(
        QPen(QBrush(QColor(200, 100, 50)), 1.0, Qt.PenStyle.DashLine))
    self.assertAnswer(made.width(), 1.0)
    self.assertAnswer(made.dashPattern(), QList[float]([4.0, 2.0]))
