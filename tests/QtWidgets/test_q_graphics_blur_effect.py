"""
TestQGraphicsBlurEffect asks each function of QGraphicsBlurEffect what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QRectF
from cutienator.QtGui import QPainter, QPixmap
from cutienator.QtWidgets import QApplication, QGraphicsBlurEffect

from tests.charon_test import CharonTest


class TestQGraphicsBlurEffect(CharonTest):
  """The functions of QGraphicsBlurEffect."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsBlurEffect()
    self.other = QGraphicsBlurEffect()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsBlurEffect::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGraphicsBlurEffect.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGraphicsBlurEffect.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGraphicsBlurEffect.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsBlurEffect.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsBlurEffect::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bounding_rect_for(self) -> None:
    """What 'boundingRectFor' answers."""
    one, other = self.one, self.other
    #  QRectF QGraphicsBlurEffect::boundingRectFor(const QRectF &rect) const
    self.assertAnswer(
        one.boundingRectFor(QRectF(1.5, 2.0, 40.0, 30.5)),
        QRectF(-12.0, -11.5, 67.0, 57.5))
    self.assertAnswer(
        other.boundingRectFor(QRectF(-5.25, 10.0, 25.0, 15.0)),
        QRectF(-18.75, -3.5, 52.0, 42.0))

  def test_blur_radius(self) -> None:
    """What 'blurRadius' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsBlurEffect::blurRadius() const
    self.assertAnswer(one.blurRadius(), 5.0)
    self.assertAnswer(other.blurRadius(), 5.0)

  def test_blur_hints(self) -> None:
    """What 'blurHints' answers."""
    one, other = self.one, self.other
    #  BlurHints QGraphicsBlurEffect::blurHints() const
    self.assertAnswer(
        one.blurHints(), QGraphicsBlurEffect.BlurHints.PerformanceHint)
    self.assertAnswer(
        other.blurHints(), QGraphicsBlurEffect.BlurHints.PerformanceHint)

  def test_set_blur_radius(self) -> None:
    """What 'setBlurRadius' answers."""
    one, other = self.one, self.other
    #  void QGraphicsBlurEffect::setBlurRadius(qreal blurRadius)
    one.setBlurRadius(1.5)
    self.assertAnswer(one.blurRadius(), 1.5)
    other.setBlurRadius(0.25)
    self.assertAnswer(other.blurRadius(), 0.25)

  def test_set_blur_hints(self) -> None:
    """What 'setBlurHints' answers."""
    one, other = self.one, self.other
    #  void QGraphicsBlurEffect::setBlurHints(BlurHints hints)
    one.setBlurHints(QGraphicsBlurEffect.BlurHints.QualityHint)
    self.assertAnswer(
        one.blurHints(), QGraphicsBlurEffect.BlurHints.QualityHint)
    other.setBlurHints(QGraphicsBlurEffect.BlurHints.AnimationHint)
    self.assertAnswer(
        other.blurHints(), QGraphicsBlurEffect.BlurHints.AnimationHint)

  def test_made(self) -> None:
    """What a new QGraphicsBlurEffect answers."""
    #  QGraphicsBlurEffect::QGraphicsBlurEffect(QObject *parent)
    parent = QObject()
    made = QGraphicsBlurEffect(parent)
    parent2 = QObject()
    made = QGraphicsBlurEffect(parent2)
    made = QGraphicsBlurEffect()

  def test_blur_radius_changed(self) -> None:
    """What 'blurRadiusChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsBlurEffect::blurRadiusChanged(qreal blurRadius)
    self.assertEmits(one.blurRadiusChanged, (1.5,), (1.5,))
    self.assertEmits(other.blurRadiusChanged, (0.25,), (0.25,))

  def test_blur_hints_changed(self) -> None:
    """What 'blurHintsChanged' answers."""
    one, other = self.one, self.other
    #  void QGraphicsBlurEffect::blurHintsChanged(BlurHints hints)
    self.assertEmits(
        one.blurHintsChanged,
        (QGraphicsBlurEffect.BlurHints.QualityHint,),
        (QGraphicsBlurEffect.BlurHints.QualityHint,))
    self.assertEmits(
        other.blurHintsChanged,
        (QGraphicsBlurEffect.BlurHints.AnimationHint,),
        (QGraphicsBlurEffect.BlurHints.AnimationHint,))

  def test_draw(self) -> None:
    """What 'draw' answers."""
    one, other = self.one, self.other
    #  void QGraphicsBlurEffect::draw(QPainter *painter)
    painter = QPainter(QPixmap(40, 30))
    one.draw(painter)
    painter2 = QPainter(QPixmap(40, 30))
    other.draw(painter2)

class TestQGraphicsBlurEffectOfQt(TestQGraphicsBlurEffect):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
