"""
TestQDiffuseSpecularMaterial asks each function of QDiffuseSpecularMaterial
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QDiffuseSpecularMaterial
from cutienator.QtCore import QVariant
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQDiffuseSpecularMaterial(CharonTest):
  """The functions of QDiffuseSpecularMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDiffuseSpecularMaterial()
    self.other = QDiffuseSpecularMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QDiffuseSpecularMaterial::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QDiffuseSpecularMaterial.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDiffuseSpecularMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QDiffuseSpecularMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDiffuseSpecularMaterial.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QDiffuseSpecularMaterial::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_ambient(self) -> None:
    """What 'ambient' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QDiffuseSpecularMaterial::ambient() const
    self.assertAnswer(
        one.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))
    self.assertAnswer(
        other.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))

  def test_shininess(self) -> None:
    """What 'shininess' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QDiffuseSpecularMaterial::shininess() const
    self.assertAnswer(one.shininess(), 150.0)
    self.assertAnswer(other.shininess(), 150.0)

  def test_normal(self) -> None:
    """What 'normal' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DExtras::QDiffuseSpecularMaterial::normal() const
    self.assertAnswer(one.normal(), QVariant())
    self.assertAnswer(other.normal(), QVariant())

  def test_texture_scale(self) -> None:
    """What 'textureScale' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QDiffuseSpecularMaterial::textureScale() const
    self.assertAnswer(one.textureScale(), 1.0)
    self.assertAnswer(other.textureScale(), 1.0)

  def test_is_alpha_blending_enabled(self) -> None:
    """What 'isAlphaBlendingEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DExtras::QDiffuseSpecularMaterial::isAlphaBlendingEnabled()
    #      const
    self.assertAnswer(one.isAlphaBlendingEnabled(), False)
    self.assertAnswer(other.isAlphaBlendingEnabled(), False)

  def test_set_ambient(self) -> None:
    """What 'setAmbient' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setAmbient(const QColor
    #      &ambient)
    one.setAmbient(QColor(12, 34, 56))
    self.assertAnswer(one.ambient(), QColor(12, 34, 56, 255))
    other.setAmbient(QColor(200, 100, 50, 128))
    self.assertAnswer(other.ambient(), QColor(200, 100, 50, 128))

  def test_set_diffuse(self) -> None:
    """What 'setDiffuse' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setDiffuse(const QVariant
    #      &diffuse)
    one.setDiffuse(QVariant(5))
    self.assertAnswer(one.diffuse(), QVariant(5))
    other.setDiffuse(QVariant('12'))
    self.assertAnswer(other.diffuse(), QVariant('12'))

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setSpecular(const QVariant
    #      &specular)
    one.setSpecular(QVariant(5))
    self.assertAnswer(one.specular(), QVariant(5))
    other.setSpecular(QVariant('12'))
    self.assertAnswer(other.specular(), QVariant('12'))

  def test_set_shininess(self) -> None:
    """What 'setShininess' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setShininess(float
    #      shininess)
    one.setShininess(1.5)
    self.assertAnswer(one.shininess(), 1.5)
    other.setShininess(0.25)
    self.assertAnswer(other.shininess(), 0.25)

  def test_set_normal(self) -> None:
    """What 'setNormal' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setNormal(const QVariant
    #      &normal)
    one.setNormal(QVariant(5))
    self.assertAnswer(one.normal(), QVariant(5))
    other.setNormal(QVariant('12'))
    self.assertAnswer(other.normal(), QVariant('12'))

  def test_set_texture_scale(self) -> None:
    """What 'setTextureScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::setTextureScale(float
    #      textureScale)
    one.setTextureScale(1.5)
    self.assertAnswer(one.textureScale(), 1.5)
    other.setTextureScale(0.25)
    self.assertAnswer(other.textureScale(), 0.25)

  def test_set_alpha_blending_enabled(self) -> None:
    """What 'setAlphaBlendingEnabled' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DExtras::QDiffuseSpecularMaterial::setAlphaBlendingEnabled(bool
    #      enabled)
    one.setAlphaBlendingEnabled(True)
    self.assertAnswer(one.isAlphaBlendingEnabled(), True)
    other.setAlphaBlendingEnabled(False)

  def test_made(self) -> None:
    """What a new QDiffuseSpecularMaterial answers."""
    #  Qt3DExtras::QDiffuseSpecularMaterial::QDiffuseSpecularMaterial(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QDiffuseSpecularMaterial(parent)
    parent2 = QNode()
    made = QDiffuseSpecularMaterial(parent2)
    made = QDiffuseSpecularMaterial()

  def test_ambient_changed(self) -> None:
    """What 'ambientChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::ambientChanged(const QColor
    #      &ambient)
    self.assertEmits(
        one.ambientChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.ambientChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_diffuse_changed(self) -> None:
    """What 'diffuseChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::diffuseChanged(const
    #      QVariant &diffuse)
    self.assertEmits(one.diffuseChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.diffuseChanged, (QVariant('12'),), (QVariant('12'),))

  def test_specular_changed(self) -> None:
    """What 'specularChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::specularChanged(const
    #      QVariant &specular)
    self.assertEmits(one.specularChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.specularChanged, (QVariant('12'),), (QVariant('12'),))

  def test_shininess_changed(self) -> None:
    """What 'shininessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::shininessChanged(float
    #      shininess)
    self.assertEmits(one.shininessChanged, (1.5,), (1.5,))
    self.assertEmits(other.shininessChanged, (0.25,), (0.25,))

  def test_normal_changed(self) -> None:
    """What 'normalChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::normalChanged(const
    #      QVariant &normal)
    self.assertEmits(one.normalChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.normalChanged, (QVariant('12'),), (QVariant('12'),))

  def test_texture_scale_changed(self) -> None:
    """What 'textureScaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMaterial::textureScaleChanged(float
    #      textureScale)
    self.assertEmits(one.textureScaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.textureScaleChanged, (0.25,), (0.25,))

  def test_alpha_blending_enabled_changed(self) -> None:
    """What 'alphaBlendingEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DExtras::QDiffuseSpecularMaterial::alphaBlendingEnabledChanged(
    #      bool enabled)
    self.assertEmits(one.alphaBlendingEnabledChanged, (True,), (True,))
    self.assertEmits(other.alphaBlendingEnabledChanged, (False,), (False,))
