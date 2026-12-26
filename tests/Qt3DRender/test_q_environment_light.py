"""
TestQEnvironmentLight asks each function of QEnvironmentLight what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QEnvironmentLight
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQEnvironmentLight(CharonTest):
  """The functions of QEnvironmentLight."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QEnvironmentLight()
    self.other = QEnvironmentLight()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QEnvironmentLight::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QEnvironmentLight.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QEnvironmentLight.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QEnvironmentLight.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QEnvironmentLight.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QEnvironmentLight::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_irradiance(self) -> None:
    """What 'irradiance' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DRender::QEnvironmentLight::irradiance() const
    self.assertIsNone(one.irradiance())
    self.assertIsNone(other.irradiance())

  def test_specular(self) -> None:
    """What 'specular' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DRender::QEnvironmentLight::specular() const
    self.assertIsNone(one.specular())
    self.assertIsNone(other.specular())

  def test_set_irradiance(self) -> None:
    """What 'setIrradiance' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEnvironmentLight::setIrradiance(Qt3DRender::QAbstrac
    #      tTexture *irradiance)
    irradiance = QAbstractTexture()
    one.setIrradiance(irradiance)
    self.assertEqual(len(one.childNodes()), 2)
    self.assertEqual(len(one.children()), 2)
    irradiance2 = QAbstractTexture()
    other.setIrradiance(irradiance2)
    self.assertEqual(len(other.childNodes()), 2)
    self.assertEqual(len(other.children()), 2)

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEnvironmentLight::setSpecular(Qt3DRender::QAbstractT
    #      exture *specular)
    specular = QAbstractTexture()
    one.setSpecular(specular)
    self.assertEqual(len(one.childNodes()), 2)
    self.assertEqual(len(one.children()), 2)
    specular2 = QAbstractTexture()
    other.setSpecular(specular2)
    self.assertEqual(len(other.childNodes()), 2)
    self.assertEqual(len(other.children()), 2)

  def test_made(self) -> None:
    """What a new QEnvironmentLight answers."""
    #  Qt3DRender::QEnvironmentLight::QEnvironmentLight(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QEnvironmentLight(parent)
    parent2 = QNode()
    made = QEnvironmentLight(parent2)
    made = QEnvironmentLight()

  def test_irradiance_changed(self) -> None:
    """What 'irradianceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEnvironmentLight::irradianceChanged(Qt3DRender::QAbs
    #      tractTexture *environmentIrradiance)
    environmentIrradiance = QAbstractTexture()
    self.assertEmits(
        one.irradianceChanged,
        (environmentIrradiance,),
        (environmentIrradiance,))
    environmentIrradiance2 = QAbstractTexture()
    self.assertEmits(
        other.irradianceChanged,
        (environmentIrradiance2,),
        (environmentIrradiance2,))

  def test_specular_changed(self) -> None:
    """What 'specularChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QEnvironmentLight::specularChanged(Qt3DRender::QAbstr
    #      actTexture *environmentSpecular)
    environmentSpecular = QAbstractTexture()
    self.assertEmits(
        one.specularChanged, (environmentSpecular,), (environmentSpecular,))
    environmentSpecular2 = QAbstractTexture()
    self.assertEmits(
        other.specularChanged,
        (environmentSpecular2,),
        (environmentSpecular2,))
