"""
TestQCanvasBoxGradient asks each function of QCanvasBoxGradient what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasBoxGradient
from cutienator.QtCore import QRectF
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasBoxGradient(CharonTest):
  """The functions of QCanvasBoxGradient."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasBoxGradient(1.5, 0.25, 3.0, -2.5)
    self.other = QCanvasBoxGradient()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QCanvasBoxGradient::rect() const
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 100.0, 100.0))

  def test_feather(self) -> None:
    """What 'feather' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxGradient::feather() const
    self.assertAnswer(one.feather(), 10.0)
    self.assertAnswer(other.feather(), 10.0)

  def test_radius(self) -> None:
    """What 'radius' answers."""
    one, other = self.one, self.other
    #  qreal QCanvasBoxGradient::radius() const
    self.assertAnswer(one.radius(), 0.0)
    self.assertAnswer(other.radius(), 0.0)

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxGradient::setRect(qreal x, qreal y, qreal width, qreal
    #      height)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    #  void QCanvasBoxGradient::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_set_feather(self) -> None:
    """What 'setFeather' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxGradient::setFeather(qreal feather)
    one.setFeather(1.5)
    self.assertAnswer(one.feather(), 1.5)
    other.setFeather(0.25)
    self.assertAnswer(other.feather(), 0.25)

  def test_set_radius(self) -> None:
    """What 'setRadius' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxGradient::setRadius(qreal radius)
    one.setRadius(1.5)
    self.assertAnswer(one.radius(), 1.5)
    other.setRadius(0.25)
    self.assertAnswer(other.radius(), 0.25)

  def test_made(self) -> None:
    """What a new QCanvasBoxGradient answers."""
    one, other = self.one, self.other
    #  QCanvasBoxGradient::QCanvasBoxGradient()
    made = QCanvasBoxGradient()
    self.assertAnswer(made.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    #  QCanvasBoxGradient::QCanvasBoxGradient(qreal x, qreal y, qreal width,
    #      qreal height)
    made = QCanvasBoxGradient(1.5, 0.25, 3.0, -2.5)
    made = QCanvasBoxGradient(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.rect(), QRectF(0.25, 3.0, -2.5, 1.5))
    #  QCanvasBoxGradient::QCanvasBoxGradient(const QRectF &rect)
    made = QCanvasBoxGradient(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(made.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    made = QCanvasBoxGradient(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(made.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    #  QCanvasBoxGradient::QCanvasBoxGradient(const QCanvasBoxGradient &a0)
    made = QCanvasBoxGradient(other)
    self.assertAnswer(made.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    made = QCanvasBoxGradient(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QCanvasBoxGradient::swap(QCanvasBoxGradient &other)
    one.swap(other)
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 100.0, 100.0))
    other.swap(one)
