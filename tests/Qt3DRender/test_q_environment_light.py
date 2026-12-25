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
from cutienator.Qt3DRender import QEnvironmentLight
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

  def test_made(self) -> None:
    """What a new QEnvironmentLight answers."""
    #  Qt3DRender::QEnvironmentLight::QEnvironmentLight(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QEnvironmentLight(parent)
    parent2 = QNode()
    made = QEnvironmentLight(parent2)
    made = QEnvironmentLight()
