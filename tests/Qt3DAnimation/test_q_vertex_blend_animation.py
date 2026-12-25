"""
TestQVertexBlendAnimation asks each function of QVertexBlendAnimation what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QVertexBlendAnimation
from cutienator.QtCore import QList, QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQVertexBlendAnimation(CharonTest):
  """The functions of QVertexBlendAnimation."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVertexBlendAnimation()
    self.other = QVertexBlendAnimation()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QVertexBlendAnimation::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QVertexBlendAnimation.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QVertexBlendAnimation.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVertexBlendAnimation.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVertexBlendAnimation.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QVertexBlendAnimation::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_target_positions(self) -> None:
    """What 'targetPositions' answers."""
    one, other = self.one, self.other
    #  QList<float> Qt3DAnimation::QVertexBlendAnimation::targetPositions()
    #      const
    self.assertAnswer(one.targetPositions(), QList['float']([]))
    self.assertAnswer(other.targetPositions(), QList['float']([]))

  def test_interpolator(self) -> None:
    """What 'interpolator' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QVertexBlendAnimation::interpolator() const
    self.assertAnswer(one.interpolator(), 0.0)
    self.assertAnswer(other.interpolator(), 0.0)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QGeometryRenderer
    #      *Qt3DAnimation::QVertexBlendAnimation::target() const
    self.assertIsNone(one.target())
    self.assertIsNone(other.target())

  def test_target_name(self) -> None:
    """What 'targetName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QVertexBlendAnimation::targetName() const
    self.assertAnswer(one.targetName(), '')
    self.assertAnswer(other.targetName(), '')

  def test_set_target_name(self) -> None:
    """What 'setTargetName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QVertexBlendAnimation::setTargetName(const QString
    #      name)
    one.setTargetName('Hello World')
    self.assertAnswer(one.targetName(), 'Hello World')
    other.setTargetName('abcdefgh')
    self.assertAnswer(other.targetName(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QVertexBlendAnimation answers."""
    #  Qt3DAnimation::QVertexBlendAnimation::QVertexBlendAnimation(QObject
    #      *parent)
    parent = QObject()
    made = QVertexBlendAnimation(parent)
    parent2 = QObject()
    made = QVertexBlendAnimation(parent2)
    made = QVertexBlendAnimation()

  def test_morph_target_list(self) -> None:
    """What 'morphTargetList' answers."""
    one, other = self.one, self.other
    #  QList<Qt3DAnimation::QMorphTarget *>
    #      Qt3DAnimation::QVertexBlendAnimation::morphTargetList()
    one.morphTargetList()
    other.morphTargetList()

  def test_interpolator_changed(self) -> None:
    """What 'interpolatorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QVertexBlendAnimation::interpolatorChanged(float
    #      interpolator)
    self.assertEmits(one.interpolatorChanged, (1.5,), (1.5,))
    self.assertEmits(other.interpolatorChanged, (0.25,), (0.25,))

  def test_target_name_changed(self) -> None:
    """What 'targetNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QVertexBlendAnimation::targetNameChanged(const
    #      QString &name)
    self.assertEmits(
        one.targetNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.targetNameChanged, ('abcdefgh',), ('abcdefgh',))
