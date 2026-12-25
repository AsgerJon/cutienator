"""
TestQEasingCurve asks each function of QEasingCurve what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QEasingCurve, QList, QPointF

from tests.charon_test import CharonTest


class TestQEasingCurve(CharonTest):
  """The functions of QEasingCurve."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEasingCurve(QEasingCurve.Type.InQuad)
    self.other = QEasingCurve(QEasingCurve.Type.OutBounce)

  def test_from_cubic_bezier(self) -> None:
    """What 'fromCubicBezier' answers."""
    #  QEasingCurve QEasingCurve::fromCubicBezier(QPointF c1, QPointF c2)
    given = QEasingCurve.fromCubicBezier(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertIs(type(given), QEasingCurve)
    self.assertAnswer(
        given.toCubicSpline(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(1.0, 1.0)]))
    self.assertAnswer(given.type(), QEasingCurve.Type.BezierSpline)
    given = QEasingCurve.fromCubicBezier(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertIs(type(given), QEasingCurve)
    self.assertAnswer(
        given.toCubicSpline(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.0, 1.0)]))
    self.assertAnswer(given.type(), QEasingCurve.Type.BezierSpline)

  def test_amplitude(self) -> None:
    """What 'amplitude' answers."""
    one, other = self.one, self.other
    #  qreal QEasingCurve::amplitude() const
    self.assertAnswer(one.amplitude(), 1.0)
    self.assertAnswer(other.amplitude(), 1.0)

  def test_period(self) -> None:
    """What 'period' answers."""
    one, other = self.one, self.other
    #  qreal QEasingCurve::period() const
    self.assertAnswer(one.period(), 0.3)
    self.assertAnswer(other.period(), 0.3)

  def test_overshoot(self) -> None:
    """What 'overshoot' answers."""
    one, other = self.one, self.other
    #  qreal QEasingCurve::overshoot() const
    self.assertAnswer(one.overshoot(), 1.70158)
    self.assertAnswer(other.overshoot(), 1.70158)

  def test_to_cubic_spline(self) -> None:
    """What 'toCubicSpline' answers."""
    one, other = self.one, self.other
    #  QList<QPointF> QEasingCurve::toCubicSpline() const
    self.assertAnswer(one.toCubicSpline(), QList[QPointF]([]))
    self.assertAnswer(other.toCubicSpline(), QList[QPointF]([]))

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  Type QEasingCurve::type() const
    self.assertAnswer(one.type(), QEasingCurve.Type.InQuad)
    self.assertAnswer(other.type(), QEasingCurve.Type.OutBounce)

  def test_value_for_progress(self) -> None:
    """What 'valueForProgress' answers."""
    one, other = self.one, self.other
    #  qreal QEasingCurve::valueForProgress(qreal progress) const
    self.assertAnswer(one.valueForProgress(1.5), 1.0)
    self.assertAnswer(other.valueForProgress(0.25), 0.47265625)

  def test_set_amplitude(self) -> None:
    """What 'setAmplitude' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::setAmplitude(qreal amplitude)
    one.setAmplitude(1.5)
    self.assertAnswer(one.amplitude(), 1.5)
    other.setAmplitude(0.25)
    self.assertAnswer(other.amplitude(), 0.25)

  def test_set_period(self) -> None:
    """What 'setPeriod' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::setPeriod(qreal period)
    one.setPeriod(1.5)
    self.assertAnswer(one.period(), 1.5)
    other.setPeriod(0.25)
    self.assertAnswer(other.period(), 0.25)

  def test_set_overshoot(self) -> None:
    """What 'setOvershoot' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::setOvershoot(qreal overshoot)
    one.setOvershoot(1.5)
    self.assertAnswer(one.overshoot(), 1.5)
    other.setOvershoot(0.25)
    self.assertAnswer(other.overshoot(), 0.25)

  def test_set_type(self) -> None:
    """What 'setType' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::setType(Type type)
    one.setType(QEasingCurve.Type.InQuad)
    other.setType(QEasingCurve.Type.Custom)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QEasingCurve &lhs, const QEasingCurve &rhs)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QEasingCurve(QEasingCurve.Type.InQuad), False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QEasingCurve &lhs, const QEasingCurve &rhs)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QEasingCurve(QEasingCurve.Type.InQuad), True)

  def test_made(self) -> None:
    """What a new QEasingCurve answers."""
    one, other = self.one, self.other
    #  QEasingCurve::QEasingCurve(Type type)
    made = QEasingCurve(QEasingCurve.Type.InQuad)
    made = QEasingCurve(QEasingCurve.Type.Custom)
    self.assertAnswer(made.type(), QEasingCurve.Type.Linear)
    made = QEasingCurve()
    self.assertAnswer(made.type(), QEasingCurve.Type.Linear)
    #  QEasingCurve::QEasingCurve(const QEasingCurve &other)
    made = QEasingCurve(other)
    self.assertAnswer(made.type(), QEasingCurve.Type.OutBounce)
    made = QEasingCurve(one)

  def test_add_cubic_bezier_segment(self) -> None:
    """What 'addCubicBezierSegment' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::addCubicBezierSegment(const QPointF &c1, const
    #      QPointF &c2, const QPointF &endPoint)
    one.addCubicBezierSegment(
        QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(
        one.toCubicSpline(),
        QList[QPointF](
            [QPointF(1.5, -2.0), QPointF(-0.75, 3.25), QPointF(4.0, 0.5)]))
    other.addCubicBezierSegment(
        QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0))
    self.assertAnswer(
        other.toCubicSpline(),
        QList[QPointF](
            [QPointF(-0.75, 3.25), QPointF(4.0, 0.5), QPointF(1.5, -2.0)]))

  def test_add_tcbsegment(self) -> None:
    """What 'addTCBSegment' answers."""
    one, other = self.one, self.other
    #  void QEasingCurve::addTCBSegment(const QPointF &nextPoint, qreal t,
    #      qreal c, qreal b)
    one.addTCBSegment(QPointF(1.5, -2.0), 1.5, 0.25, 3.0)
    other.addTCBSegment(QPointF(-0.75, 3.25), 0.25, 3.0, -2.5)
