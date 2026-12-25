"""
TestQPointLight asks each function of QPointLight what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QPointLight
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPointLight(CharonTest):
  """The functions of QPointLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPointLight()
    self.other = QPointLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QPointLight::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QPointLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPointLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPointLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPointLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QPointLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_constant_attenuation(self) -> None:
    """What 'constantAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPointLight::constantAttenuation() const
    self.assertAnswer(one.constantAttenuation(), 1.0)
    self.assertAnswer(other.constantAttenuation(), 1.0)

  def test_linear_attenuation(self) -> None:
    """What 'linearAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPointLight::linearAttenuation() const
    self.assertAnswer(one.linearAttenuation(), 0.0)
    self.assertAnswer(other.linearAttenuation(), 0.0)

  def test_quadratic_attenuation(self) -> None:
    """What 'quadraticAttenuation' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QPointLight::quadraticAttenuation() const
    self.assertAnswer(one.quadraticAttenuation(), 0.0)
    self.assertAnswer(other.quadraticAttenuation(), 0.0)

  def test_set_constant_attenuation(self) -> None:
    """What 'setConstantAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::setConstantAttenuation(float value)
    one.setConstantAttenuation(1.5)
    self.assertAnswer(one.constantAttenuation(), 1.5)
    other.setConstantAttenuation(0.25)
    self.assertAnswer(other.constantAttenuation(), 0.25)

  def test_set_linear_attenuation(self) -> None:
    """What 'setLinearAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::setLinearAttenuation(float value)
    one.setLinearAttenuation(1.5)
    self.assertAnswer(one.linearAttenuation(), 1.5)
    other.setLinearAttenuation(0.25)
    self.assertAnswer(other.linearAttenuation(), 0.25)

  def test_set_quadratic_attenuation(self) -> None:
    """What 'setQuadraticAttenuation' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::setQuadraticAttenuation(float value)
    one.setQuadraticAttenuation(1.5)
    self.assertAnswer(one.quadraticAttenuation(), 1.5)
    other.setQuadraticAttenuation(0.25)
    self.assertAnswer(other.quadraticAttenuation(), 0.25)

  def test_made(self) -> None:
    """What a new QPointLight answers."""
    #  Qt3DRender::QPointLight::QPointLight(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QPointLight(parent)
    parent2 = QNode()
    made = QPointLight(parent2)
    made = QPointLight()

  def test_constant_attenuation_changed(self) -> None:
    """What 'constantAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::constantAttenuationChanged(float
    #      constantAttenuation)
    self.assertEmits(one.constantAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.constantAttenuationChanged, (0.25,), (0.25,))

  def test_linear_attenuation_changed(self) -> None:
    """What 'linearAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::linearAttenuationChanged(float
    #      linearAttenuation)
    self.assertEmits(one.linearAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.linearAttenuationChanged, (0.25,), (0.25,))

  def test_quadratic_attenuation_changed(self) -> None:
    """What 'quadraticAttenuationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QPointLight::quadraticAttenuationChanged(float
    #      quadraticAttenuation)
    self.assertEmits(one.quadraticAttenuationChanged, (1.5,), (1.5,))
    self.assertEmits(other.quadraticAttenuationChanged, (0.25,), (0.25,))
