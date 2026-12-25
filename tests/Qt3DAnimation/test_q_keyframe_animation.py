"""
TestQKeyframeAnimation asks each function of QKeyframeAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QKeyframeAnimation
from cutienator.QtCore import QEasingCurve, QList, QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQKeyframeAnimation(CharonTest):
  """The functions of QKeyframeAnimation."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QKeyframeAnimation()
    self.other = QKeyframeAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QKeyframeAnimation::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QKeyframeAnimation.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QKeyframeAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QKeyframeAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QKeyframeAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QKeyframeAnimation::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_frame_positions(self) -> None:
    """What 'framePositions' answers."""
    one, other = self.one, self.other
    #  QList<float> Qt3DAnimation::QKeyframeAnimation::framePositions() const
    self.assertAnswer(one.framePositions(), QList['float']([]))
    self.assertAnswer(other.framePositions(), QList['float']([]))

  def test_keyframe_list(self) -> None:
    """What 'keyframeList' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DCore::QTransform *>
    #      Qt3DAnimation::QKeyframeAnimation::keyframeList() const
    self.assertEqual(len(one.keyframeList()), 0)
    self.assertEqual(len(other.keyframeList()), 0)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QTransform *Qt3DAnimation::QKeyframeAnimation::target()
    #      const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_easing(self) -> None:
    """What 'easing' answers."""
    one, other = self.one, self.other
    #  QEasingCurve Qt3DAnimation::QKeyframeAnimation::easing() const
    self.assertAnswer(one.easing(), QEasingCurve(QEasingCurve.Type(0)))
    self.assertAnswer(other.easing(), QEasingCurve(QEasingCurve.Type(0)))

  def test_target_name(self) -> None:
    """What 'targetName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QKeyframeAnimation::targetName() const
    self.assertAnswer(one.targetName(), '')
    self.assertAnswer(other.targetName(), '')

  def test_start_mode(self) -> None:
    """What 'startMode' answers."""
    one, other = self.one, self.other
    #  RepeatMode Qt3DAnimation::QKeyframeAnimation::startMode() const
    self.assertAnswer(
        one.startMode(), QKeyframeAnimation.RepeatMode.Constant)
    self.assertAnswer(
        other.startMode(), QKeyframeAnimation.RepeatMode.Constant)

  def test_end_mode(self) -> None:
    """What 'endMode' answers."""
    one, other = self.one, self.other
    #  RepeatMode Qt3DAnimation::QKeyframeAnimation::endMode() const
    self.assertAnswer(one.endMode(), QKeyframeAnimation.RepeatMode.Constant)
    self.assertAnswer(
        other.endMode(), QKeyframeAnimation.RepeatMode.Constant)

  def test_set_frame_positions(self) -> None:
    """What 'setFramePositions' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::setFramePositions(const
    #      QList<float> &positions)
    one.setFramePositions(
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(
        one.framePositions(),
        QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]))
    self.assertAnswer(one.position(), -1.0)
    self.assertAnswer(one.duration(), -2.5)
    other.setFramePositions(
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(
        other.framePositions(),
        QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]))
    self.assertAnswer(other.position(), -1.0)
    self.assertAnswer(other.duration(), 1.5)

  def test_set_easing(self) -> None:
    """What 'setEasing' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::setEasing(const QEasingCurve
    #      &easing)
    one.setEasing(QEasingCurve(QEasingCurve.Type.InQuad))
    self.assertAnswer(one.easing(), QEasingCurve(QEasingCurve.Type(1)))
    other.setEasing(QEasingCurve(QEasingCurve.Type.OutBounce))
    self.assertAnswer(other.easing(), QEasingCurve(QEasingCurve.Type(38)))

  def test_set_target_name(self) -> None:
    """What 'setTargetName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::setTargetName(const QString
    #      &name)
    one.setTargetName('Hello World')
    self.assertAnswer(one.targetName(), 'Hello World')
    other.setTargetName('abcdefgh')
    self.assertAnswer(other.targetName(), 'abcdefgh')

  def test_set_start_mode(self) -> None:
    """What 'setStartMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::setStartMode(RepeatMode mode)
    one.setStartMode(QKeyframeAnimation.RepeatMode.Constant)
    other.setStartMode(QKeyframeAnimation.RepeatMode.Repeat)
    self.assertAnswer(
        other.startMode(), QKeyframeAnimation.RepeatMode.Repeat)

  def test_set_end_mode(self) -> None:
    """What 'setEndMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::setEndMode(RepeatMode mode)
    one.setEndMode(QKeyframeAnimation.RepeatMode.Constant)
    other.setEndMode(QKeyframeAnimation.RepeatMode.Repeat)
    self.assertAnswer(other.endMode(), QKeyframeAnimation.RepeatMode.Repeat)

  def test_made(self) -> None:
    """What a new QKeyframeAnimation answers."""
    #  Qt3DAnimation::QKeyframeAnimation::QKeyframeAnimation(QObject *parent)
    parent = QObject()
    made = QKeyframeAnimation(parent)
    parent2 = QObject()
    made = QKeyframeAnimation(parent2)
    made = QKeyframeAnimation()

  def test_frame_positions_changed(self) -> None:
    """What 'framePositionsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::framePositionsChanged(const
    #      QList<float> &positions)
    self.assertEmits(
        one.framePositionsChanged,
        (QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),),
        (QList['float']([1.5, 0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5]),))
    self.assertEmits(
        other.framePositionsChanged,
        (QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),),
        (QList['float']([0.25, 3.0, -2.5, 1.5, 0.25, 3.0, -2.5, 1.5]),))

  def test_easing_changed(self) -> None:
    """What 'easingChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::easingChanged(const
    #      QEasingCurve &easing)
    self.assertEmits(
        one.easingChanged,
        (QEasingCurve(QEasingCurve.Type.InQuad),),
        (QEasingCurve(QEasingCurve.Type(1)),))
    self.assertEmits(
        other.easingChanged,
        (QEasingCurve(QEasingCurve.Type.OutBounce),),
        (QEasingCurve(QEasingCurve.Type(38)),))

  def test_target_name_changed(self) -> None:
    """What 'targetNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QKeyframeAnimation::targetNameChanged(const
    #      QString &name)
    self.assertEmits(
        one.targetNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.targetNameChanged, ('abcdefgh',), ('abcdefgh',))
