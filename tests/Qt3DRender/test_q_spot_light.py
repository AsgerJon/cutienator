"""
TestQSpotLight asks each function of QSpotLight what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSpotLight
from cutienator.QtGui import QGuiApplication, QVector3D

from tests.charon_test import CharonTest


class TestQSpotLight(CharonTest):
  """The functions of QSpotLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpotLight()
    self.other = QSpotLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSpotLight::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSpotLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSpotLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpotLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpotLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSpotLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_local_direction(self) -> None:
    """What 'localDirection' answers."""
    one, other = self.one, self.other
    #  QVector3D Qt3DRender::QSpotLight::localDirection() const
    self.assertAnswer(one.localDirection(), QVector3D(0.0, -1.0, 0.0))
    self.assertAnswer(other.localDirection(), QVector3D(0.0, -1.0, 0.0))

  def test_cut_off_angle(self) -> None:
    """What 'cutOffAngle' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QSpotLight::cutOffAngle() const
    self.assertAnswer(one.cutOffAngle(), 45.0)
    self.assertAnswer(other.cutOffAngle(), 45.0)

  def test_constant_attenuation(self) -> None:
    """What 'constantAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QSpotLight::constantAttenuation() const
    self.assertAnswer(one.constantAttenuation(), 1.0)
    self.assertAnswer(other.constantAttenuation(), 1.0)

  def test_linear_attenuation(self) -> None:
    """What 'linearAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QSpotLight::linearAttenuation() const
    self.assertAnswer(one.linearAttenuation(), 0.0)
    self.assertAnswer(other.linearAttenuation(), 0.0)

  def test_quadratic_attenuation(self) -> None:
    """What 'quadraticAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QSpotLight::quadraticAttenuation() const
    self.assertAnswer(one.quadraticAttenuation(), 0.0)
    self.assertAnswer(other.quadraticAttenuation(), 0.0)

  def test_set_constant_attenuation(self) -> None:
    """What 'setConstantAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::setConstantAttenuation(float value)
    one.setConstantAttenuation(1.5)
    self.assertAnswer(one.constantAttenuation(), 1.5)
    other.setConstantAttenuation(0.25)
    self.assertAnswer(other.constantAttenuation(), 0.25)

  def test_set_linear_attenuation(self) -> None:
    """What 'setLinearAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::setLinearAttenuation(float value)
    one.setLinearAttenuation(1.5)
    self.assertAnswer(one.linearAttenuation(), 1.5)
    other.setLinearAttenuation(0.25)
    self.assertAnswer(other.linearAttenuation(), 0.25)

  def test_set_quadratic_attenuation(self) -> None:
    """What 'setQuadraticAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::setQuadraticAttenuation(float value)
    one.setQuadraticAttenuation(1.5)
    self.assertAnswer(one.quadraticAttenuation(), 1.5)
    other.setQuadraticAttenuation(0.25)
    self.assertAnswer(other.quadraticAttenuation(), 0.25)

  def test_set_local_direction(self) -> None:
    """What 'setLocalDirection' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::setLocalDirection(const QVector3D
    #      &localDirection)
    one.setLocalDirection(QVector3D(1.5, -2.0, 0.5))
    self.assertAnswer(
        one.localDirection(), QVector3D(0.5883484, -0.78446454, 0.19611613))
    other.setLocalDirection(QVector3D(0.25, 3.0, 1.0))
    self.assertAnswer(
        other.localDirection(), QVector3D(0.07881104, 0.9457325, 0.31524417))

  def test_set_cut_off_angle(self) -> None:
    """What 'setCutOffAngle' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::setCutOffAngle(float cutOffAngle)
    one.setCutOffAngle(1.5)
    self.assertAnswer(one.cutOffAngle(), 1.5)
    other.setCutOffAngle(0.25)
    self.assertAnswer(other.cutOffAngle(), 0.25)

  def test_made(self) -> None:
    """What a new QSpotLight answers."""
    #  Qt3DRender::QSpotLight::QSpotLight(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSpotLight(parent)
    parent2 = QNode()
    made = QSpotLight(parent2)
    made = QSpotLight()

  def test_constant_attenuation_changed(self) -> None:
    """What 'constantAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::constantAttenuationChanged(float
    #      constantAttenuation)
    self.assertEmits(one.constantAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.constantAttenuationChanged, (0.25,), (0.25,))

  def test_linear_attenuation_changed(self) -> None:
    """What 'linearAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::linearAttenuationChanged(float
    #      linearAttenuation)
    self.assertEmits(one.linearAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.linearAttenuationChanged, (0.25,), (0.25,))

  def test_quadratic_attenuation_changed(self) -> None:
    """What 'quadraticAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::quadraticAttenuationChanged(float
    #      quadraticAttenuation)
    self.assertEmits(one.quadraticAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.quadraticAttenuationChanged, (0.25,), (0.25,))

  def test_local_direction_changed(self) -> None:
    """What 'localDirectionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::localDirectionChanged(const QVector3D
    #      &localDirection)
    self.assertEmits(
        one.localDirectionChanged,
        (QVector3D(1.5, -2.0, 0.5),),
        (QVector3D(1.5, -2.0, 0.5),))
    self.assertEmits(
        other.localDirectionChanged,
        (QVector3D(0.25, 3.0, 1.0),),
        (QVector3D(0.25, 3.0, 1.0),))

  def test_cut_off_angle_changed(self) -> None:
    """What 'cutOffAngleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSpotLight::cutOffAngleChanged(float cutOffAngle)
    self.assertEmits(one.cutOffAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.cutOffAngleChanged, (0.25,), (0.25,))
