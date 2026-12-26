"""
TestQGraphicsItemAnimation asks each function of QGraphicsItemAnimation what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QPointF, QRectF, QTimeLine
from cutienator.QtGui import QTransform
from cutienator.QtWidgets import QApplication, QGraphicsItemAnimation
from cutienator.QtWidgets import QGraphicsRectItem

from tests.charon_test import CharonTest


class TestQGraphicsItemAnimation(CharonTest):
  """The functions of QGraphicsItemAnimation."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QGraphicsItemAnimation()
    self.other = QGraphicsItemAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGraphicsItemAnimation::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QGraphicsItemAnimation.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QGraphicsItemAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QGraphicsItemAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGraphicsItemAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QGraphicsItemAnimation::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_item(self) -> None:
    """What 'item' answers."""
    one, other = self.one, self.other
    #  QGraphicsItem *QGraphicsItemAnimation::item() const
    self.assertIsNone(one.item())
    self.assertIsNone(other.item())

  def test_time_line(self) -> None:
    """What 'timeLine' answers."""
    one, other = self.one, self.other
    #  QTimeLine *QGraphicsItemAnimation::timeLine() const
    self.assertIsNone(one.timeLine())
    self.assertIsNone(other.timeLine())

  def test_pos_at(self) -> None:
    """What 'posAt' answers."""
    one, other = self.one, self.other
    #  QPointF QGraphicsItemAnimation::posAt(qreal step) const
    self.assertAnswer(one.posAt(1.5), QPointF(0.0, 0.0))
    self.assertAnswer(other.posAt(0.25), QPointF(0.0, 0.0))

  def test_transform_at(self) -> None:
    """What 'transformAt' answers."""
    one, other = self.one, self.other
    #  QTransform QGraphicsItemAnimation::transformAt(qreal step) const
    self.assertAnswer(
        one.transformAt(1.5),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))
    self.assertAnswer(
        other.transformAt(0.25),
        QTransform(1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0))

  def test_rotation_at(self) -> None:
    """What 'rotationAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::rotationAt(qreal step) const
    self.assertAnswer(one.rotationAt(1.5), 0.0)
    self.assertAnswer(other.rotationAt(0.25), 0.0)

  def test_x_translation_at(self) -> None:
    """What 'xTranslationAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::xTranslationAt(qreal step) const
    self.assertAnswer(one.xTranslationAt(1.5), 0.0)
    self.assertAnswer(other.xTranslationAt(0.25), 0.0)

  def test_y_translation_at(self) -> None:
    """What 'yTranslationAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::yTranslationAt(qreal step) const
    self.assertAnswer(one.yTranslationAt(1.5), 0.0)
    self.assertAnswer(other.yTranslationAt(0.25), 0.0)

  def test_vertical_scale_at(self) -> None:
    """What 'verticalScaleAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::verticalScaleAt(qreal step) const
    self.assertAnswer(one.verticalScaleAt(1.5), 1.0)
    self.assertAnswer(other.verticalScaleAt(0.25), 1.0)

  def test_horizontal_scale_at(self) -> None:
    """What 'horizontalScaleAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::horizontalScaleAt(qreal step) const
    self.assertAnswer(one.horizontalScaleAt(1.5), 1.0)
    self.assertAnswer(other.horizontalScaleAt(0.25), 1.0)

  def test_vertical_shear_at(self) -> None:
    """What 'verticalShearAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::verticalShearAt(qreal step) const
    self.assertAnswer(one.verticalShearAt(1.5), 0.0)
    self.assertAnswer(other.verticalShearAt(0.25), 0.0)

  def test_horizontal_shear_at(self) -> None:
    """What 'horizontalShearAt' answers."""
    one, other = self.one, self.other
    #  qreal QGraphicsItemAnimation::horizontalShearAt(qreal step) const
    self.assertAnswer(one.horizontalShearAt(1.5), 0.0)
    self.assertAnswer(other.horizontalShearAt(0.25), 0.0)

  def test_set_item(self) -> None:
    """What 'setItem' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setItem(QGraphicsItem *item)
    item = QGraphicsRectItem(QRectF(1.5, -2.0, 40.0, 30.5))
    one.setItem(item)
    item2 = QGraphicsRectItem(QRectF(0.0, 0.0, 9.0, 1.0))
    other.setItem(item2)

  def test_set_time_line(self) -> None:
    """What 'setTimeLine' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setTimeLine(QTimeLine *timeLine)
    timeLine = QTimeLine()
    one.setTimeLine(timeLine)
    timeLine2 = QTimeLine()
    other.setTimeLine(timeLine2)

  def test_set_pos_at(self) -> None:
    """What 'setPosAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setPosAt(qreal step, const QPointF &pos)
    one.setPosAt(1.5, QPointF(1.5, -2.0))
    other.setPosAt(0.25, QPointF(-0.75, 3.25))
    self.assertAnswer(other.posList(), [(0.25, QPointF(-0.75, 3.25))])

  def test_set_rotation_at(self) -> None:
    """What 'setRotationAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setRotationAt(qreal step, qreal angle)
    one.setRotationAt(1.5, 0.25)
    other.setRotationAt(0.25, 3.0)
    self.assertAnswer(other.rotationList(), [(0.25, 3.0)])

  def test_set_translation_at(self) -> None:
    """What 'setTranslationAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setTranslationAt(qreal step, qreal dx,
    #      qreal dy)
    one.setTranslationAt(1.5, 0.25, 3.0)
    other.setTranslationAt(0.25, 3.0, -2.5)
    self.assertAnswer(other.translationList(), [(0.25, QPointF(3.0, -2.5))])

  def test_set_scale_at(self) -> None:
    """What 'setScaleAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setScaleAt(qreal step, qreal sx, qreal
    #      sy)
    one.setScaleAt(1.5, 0.25, 3.0)
    other.setScaleAt(0.25, 3.0, -2.5)
    self.assertAnswer(other.scaleList(), [(0.25, QPointF(3.0, -2.5))])

  def test_set_shear_at(self) -> None:
    """What 'setShearAt' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setShearAt(qreal step, qreal sh, qreal
    #      sv)
    one.setShearAt(1.5, 0.25, 3.0)
    other.setShearAt(0.25, 3.0, -2.5)
    self.assertAnswer(other.shearList(), [(0.25, QPointF(3.0, -2.5))])

  def test_set_step(self) -> None:
    """What 'setStep' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::setStep(qreal x)
    one.setStep(1.5)
    other.setStep(0.25)

  def test_made(self) -> None:
    """What a new QGraphicsItemAnimation answers."""
    #  QGraphicsItemAnimation::QGraphicsItemAnimation(QObject *parent)
    parent = QObject()
    made = QGraphicsItemAnimation(parent)
    parent2 = QObject()
    made = QGraphicsItemAnimation(parent2)
    made = QGraphicsItemAnimation()

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::clear()
    one.clear()
    other.clear()

  def test_before_animation_step(self) -> None:
    """What 'beforeAnimationStep' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::beforeAnimationStep(qreal step)
    one.beforeAnimationStep(1.5)
    other.beforeAnimationStep(0.25)

  def test_after_animation_step(self) -> None:
    """What 'afterAnimationStep' answers."""
    one, other = self.one, self.other
    #  void QGraphicsItemAnimation::afterAnimationStep(qreal step)
    one.afterAnimationStep(1.5)
    other.afterAnimationStep(0.25)

  def test_pos_list(self) -> None:
    """What 'posList' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::posList()
    #      const
    self.assertAnswer(one.posList(), [])
    self.assertAnswer(other.posList(), [])

  def test_rotation_list(self) -> None:
    """What 'rotationList' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<qreal, qreal>> QGraphicsItemAnimation::rotationList()
    #      const
    self.assertAnswer(one.rotationList(), [])
    self.assertAnswer(other.rotationList(), [])

  def test_scale_list(self) -> None:
    """What 'scaleList' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::scaleList()
    #      const
    self.assertAnswer(one.scaleList(), [])
    self.assertAnswer(other.scaleList(), [])

  def test_shear_list(self) -> None:
    """What 'shearList' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<qreal, QPointF>> QGraphicsItemAnimation::shearList()
    #      const
    self.assertAnswer(one.shearList(), [])
    self.assertAnswer(other.shearList(), [])

  def test_translation_list(self) -> None:
    """What 'translationList' answers."""
    one, other = self.one, self.other
    #  QList<std::pair<qreal, QPointF>>
    #      QGraphicsItemAnimation::translationList() const
    self.assertAnswer(one.translationList(), [])
    self.assertAnswer(other.translationList(), [])

class TestQGraphicsItemAnimationOfQt(TestQGraphicsItemAnimation):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
