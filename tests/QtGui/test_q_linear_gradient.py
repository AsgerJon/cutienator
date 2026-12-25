"""
TestQLinearGradient asks each function of QLinearGradient what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPointF
from cutienator.QtGui import QGuiApplication, QLinearGradient

from tests.charon_test import CharonTest


class TestQLinearGradient(CharonTest):
  """The functions of QLinearGradient."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLinearGradient(QPointF(1.5, -2.0), QPointF(40.0, 30.5))
    self.other = QLinearGradient(QPointF(0.0, 0.0), QPointF(9.0, 1.0))

  def test_start(self) -> None:
    """What 'start' answers."""
    one, other = self.one, self.other
    #  QPointF QLinearGradient::start() const
    self.assertAnswer(one.start(), QPointF(1.5, -2.0))
    self.assertAnswer(other.start(), QPointF(0.0, 0.0))

  def test_final_stop(self) -> None:
    """What 'finalStop' answers."""
    one, other = self.one, self.other
    #  QPointF QLinearGradient::finalStop() const
    self.assertAnswer(one.finalStop(), QPointF(40.0, 30.5))
    self.assertAnswer(other.finalStop(), QPointF(9.0, 1.0))

  def test_set_start(self) -> None:
    """What 'setStart' answers."""
    one, other = self.one, self.other
    #  void QLinearGradient::setStart(const QPointF &start)
    one.setStart(QPointF(1.5, -2.0))
    other.setStart(QPointF(-0.75, 3.25))
    self.assertAnswer(other.start(), QPointF(-0.75, 3.25))
    #  void QLinearGradient::setStart(qreal x, qreal y)
    one.setStart(1.5, 0.25)
    self.assertAnswer(one.start(), QPointF(1.5, 0.25))
    other.setStart(0.25, 3.0)
    self.assertAnswer(other.start(), QPointF(0.25, 3.0))

  def test_set_final_stop(self) -> None:
    """What 'setFinalStop' answers."""
    one, other = self.one, self.other
    #  void QLinearGradient::setFinalStop(const QPointF &stop)
    one.setFinalStop(QPointF(1.5, -2.0))
    self.assertAnswer(one.finalStop(), QPointF(1.5, -2.0))
    other.setFinalStop(QPointF(-0.75, 3.25))
    self.assertAnswer(other.finalStop(), QPointF(-0.75, 3.25))
    #  void QLinearGradient::setFinalStop(qreal x, qreal y)
    one.setFinalStop(1.5, 0.25)
    self.assertAnswer(one.finalStop(), QPointF(1.5, 0.25))
    other.setFinalStop(0.25, 3.0)
    self.assertAnswer(other.finalStop(), QPointF(0.25, 3.0))

  def test_made(self) -> None:
    """What a new QLinearGradient answers."""
    one, other = self.one, self.other
    #  QLinearGradient::QLinearGradient()
    made = QLinearGradient()
    self.assertAnswer(made.start(), QPointF(0.0, 0.0))
    self.assertAnswer(made.finalStop(), QPointF(1.0, 1.0))
    #  QLinearGradient::QLinearGradient(const QPointF &start, const QPointF
    #      &finalStop)
    made = QLinearGradient(QPointF(1.5, -2.0), QPointF(-0.75, 3.25))
    self.assertAnswer(made.finalStop(), QPointF(-0.75, 3.25))
    made = QLinearGradient(QPointF(-0.75, 3.25), QPointF(4.0, 0.5))
    self.assertAnswer(made.start(), QPointF(-0.75, 3.25))
    self.assertAnswer(made.finalStop(), QPointF(4.0, 0.5))
    #  QLinearGradient::QLinearGradient(qreal xStart, qreal yStart, qreal
    #      xFinalStop, qreal yFinalStop)
    made = QLinearGradient(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(made.start(), QPointF(1.5, 0.25))
    self.assertAnswer(made.finalStop(), QPointF(3.0, -2.5))
    made = QLinearGradient(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.start(), QPointF(0.25, 3.0))
    self.assertAnswer(made.finalStop(), QPointF(-2.5, 1.5))
    #  QLinearGradient::QLinearGradient(const QLinearGradient &other)
    made = QLinearGradient(other)
    self.assertAnswer(made.start(), QPointF(0.0, 0.0))
    self.assertAnswer(made.finalStop(), QPointF(9.0, 1.0))
    made = QLinearGradient(one)
