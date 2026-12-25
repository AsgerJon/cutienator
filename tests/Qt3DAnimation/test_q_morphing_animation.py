"""
TestQMorphingAnimation asks each function of QMorphingAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QMorphTarget, QMorphingAnimation
from cutienator.Qt3DRender import QGeometryRenderer
from cutienator.QtCore import QEasingCurve, QList, QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMorphingAnimation(CharonTest):
  """The functions of QMorphingAnimation."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMorphingAnimation()
    self.other = QMorphingAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QMorphingAnimation::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QMorphingAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMorphingAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMorphingAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMorphingAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QMorphingAnimation::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target_positions(self) -> None:
    """What 'targetPositions' answers."""
    one, other = self.one, self.other
    #  QVector<float> Qt3DAnimation::QMorphingAnimation::targetPositions()
    #      const
    self.assertAnswer(one.targetPositions(), QList['float']([]))
    self.assertAnswer(other.targetPositions(), QList['float']([]))

  def test_interpolator(self) -> None:
    """What 'interpolator' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QMorphingAnimation::interpolator() const
    self.assertAnswer(one.interpolator(), 0.0)
    self.assertAnswer(other.interpolator(), 0.0)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QGeometryRenderer
    #      *Qt3DAnimation::QMorphingAnimation::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_target_name(self) -> None:
    """What 'targetName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QMorphingAnimation::targetName() const
    self.assertAnswer(one.targetName(), '')
    self.assertAnswer(other.targetName(), '')

  def test_method(self) -> None:
    """What 'method' answers."""
    one, other = self.one, self.other
    #  QMorphingAnimation::Method Qt3DAnimation::QMorphingAnimation::method()
    #      const
    self.assertAnswer(one.method(), QMorphingAnimation.Method.Relative)
    self.assertAnswer(other.method(), QMorphingAnimation.Method.Relative)

  def test_easing(self) -> None:
    """What 'easing' answers."""
    one, other = self.one, self.other
    #  QEasingCurve Qt3DAnimation::QMorphingAnimation::easing() const
    self.assertAnswer(one.easing(), QEasingCurve(QEasingCurve.Type(0)))
    self.assertAnswer(other.easing(), QEasingCurve(QEasingCurve.Type(0)))

  def test_set_morph_targets(self) -> None:
    """What 'setMorphTargets' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::setMorphTargets(const
    #      QVector<Qt3DAnimation::QMorphTarget *> &targets)
    one.setMorphTargets(
        QList[QMorphTarget]([QMorphTarget(), QMorphTarget()]))
    self.assertAnswer(one.position(), -1.0)
    other.setMorphTargets(
        QList[QMorphTarget]([QMorphTarget(), QMorphTarget()]))
    self.assertAnswer(other.position(), -1.0)

  def test_set_target_positions(self) -> None:
    """What 'setTargetPositions' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::setTargetPositions(const
    #      QVector<float> &targetPositions)
    one.setTargetPositions(
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.targetPositions(),
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(one.position(), -1.0)
    self.assertAnswer(one.duration(), -2.5)
    other.setTargetPositions(
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.targetPositions(),
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(other.position(), -1.0)
    self.assertAnswer(other.duration(), 1.5)

  def test_set_target(self) -> None:
    """What 'setTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::setTarget(Qt3DRender::QGeometr
    #      yRenderer *target)
    target = QGeometryRenderer()
    one.setTarget(target)
    self.assertAnswer(one.position(), -1.0)
    target2 = QGeometryRenderer()
    other.setTarget(target2)
    self.assertAnswer(other.position(), -1.0)

  def test_set_target_name(self) -> None:
    """What 'setTargetName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::setTargetName(const QString
    #      name)
    one.setTargetName('Hello World')
    self.assertAnswer(one.targetName(), 'Hello World')
    other.setTargetName('abcdefgh')
    self.assertAnswer(other.targetName(), 'abcdefgh')

  def test_set_easing(self) -> None:
    """What 'setEasing' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::setEasing(const QEasingCurve
    #      &easing)
    one.setEasing(QEasingCurve(QEasingCurve.Type.InQuad))
    self.assertAnswer(one.easing(), QEasingCurve(QEasingCurve.Type(1)))
    self.assertAnswer(one.position(), -1.0)
    other.setEasing(QEasingCurve(QEasingCurve.Type.OutBounce))
    self.assertAnswer(other.easing(), QEasingCurve(QEasingCurve.Type(38)))
    self.assertAnswer(other.position(), -1.0)

  def test_made(self) -> None:
    """What a new QMorphingAnimation answers."""
    #  Qt3DAnimation::QMorphingAnimation::QMorphingAnimation(QObject *parent)
    parent = QObject()
    made = QMorphingAnimation(parent)
    parent2 = QObject()
    made = QMorphingAnimation(parent2)
    made = QMorphingAnimation()

  def test_add_morph_target(self) -> None:
    """What 'addMorphTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::addMorphTarget(Qt3DAnimation::
    #      QMorphTarget *target)
    target = QMorphTarget()
    one.addMorphTarget(target)
    self.assertAnswer(one.position(), -1.0)
    target2 = QMorphTarget()
    other.addMorphTarget(target2)
    self.assertAnswer(other.position(), -1.0)

  def test_remove_morph_target(self) -> None:
    """What 'removeMorphTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::removeMorphTarget(
    #      Qt3DAnimation::QMorphTarget *target)
    target = QMorphTarget()
    one.removeMorphTarget(target)
    self.assertAnswer(one.position(), -1.0)
    target2 = QMorphTarget()
    other.removeMorphTarget(target2)
    self.assertAnswer(other.position(), -1.0)

  def test_morph_target_list(self) -> None:
    """What 'morphTargetList' answers."""
    one, other = self.one, self.other
    #  QVector<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QMorphingAnimation::morphTargetList()
    self.assertEqual(len(one.morphTargetList()), 0)
    self.assertEqual(len(other.morphTargetList()), 0)

  def test_target_positions_changed(self) -> None:
    """What 'targetPositionsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::targetPositionsChanged(const
    #      QVector<float> &targetPositions)
    self.assertEmits(
        one.targetPositionsChanged,
        (QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),),
        (QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),))
    self.assertEmits(
        other.targetPositionsChanged,
        (QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),),
        (QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),))

  def test_interpolator_changed(self) -> None:
    """What 'interpolatorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::interpolatorChanged(float
    #      interpolator)
    self.assertEmits(one.interpolatorChanged, (1.5,), (1.5,))
    self.assertEmits(other.interpolatorChanged, (0.25,), (0.25,))

  def test_target_changed(self) -> None:
    """What 'targetChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::targetChanged(Qt3DRender::QGeo
    #      metryRenderer *target)
    target = QGeometryRenderer()
    self.assertEmits(one.targetChanged, (target,), (target,))
    target2 = QGeometryRenderer()
    self.assertEmits(other.targetChanged, (target2,), (target2,))

  def test_target_name_changed(self) -> None:
    """What 'targetNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::targetNameChanged(const
    #      QString &name)
    self.assertEmits(
        one.targetNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.targetNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_easing_changed(self) -> None:
    """What 'easingChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QMorphingAnimation::easingChanged(const
    #      QEasingCurve &easing)
    self.assertEmits(
        one.easingChanged,
        (QEasingCurve(QEasingCurve.Type.InQuad),),
        (QEasingCurve(QEasingCurve.Type(1)),))
    self.assertEmits(
        other.easingChanged,
        (QEasingCurve(QEasingCurve.Type.OutBounce),),
        (QEasingCurve(QEasingCurve.Type(38)),))
