"""
TestQDiffuseSpecularMapMaterial asks each function of
QDiffuseSpecularMapMaterial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QDiffuseSpecularMapMaterial
from cutienator.Qt3DRender import QAbstractTexture, QTexture2D
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQDiffuseSpecularMapMaterial(CharonTest):
  """The functions of QDiffuseSpecularMapMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QDiffuseSpecularMapMaterial()
    self.other = QDiffuseSpecularMapMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QDiffuseSpecularMapMaterial::tr(const char *s,
    #      const char *c, int n)
    self.assertAnswer(
        QDiffuseSpecularMapMaterial.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDiffuseSpecularMapMaterial.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QDiffuseSpecularMapMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDiffuseSpecularMapMaterial.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject
    #      *Qt3DExtras::QDiffuseSpecularMapMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_ambient(self) -> None:
    """What 'ambient' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QDiffuseSpecularMapMaterial::ambient() const
    self.assertAnswer(
        one.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))
    self.assertAnswer(
        other.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))

  def test_diffuse(self) -> None:
    """What 'diffuse' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QDiffuseSpecularMapMaterial::diffuse() const
    self.assertIs(type(one.diffuse()), QTexture2D)
    self.assertIs(type(other.diffuse()), QTexture2D)

  def test_specular(self) -> None:
    """What 'specular' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QDiffuseSpecularMapMaterial::specular() const
    self.assertIs(type(one.specular()), QTexture2D)
    self.assertIs(type(other.specular()), QTexture2D)

  def test_shininess(self) -> None:
    """What 'shininess' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QDiffuseSpecularMapMaterial::shininess() const
    self.assertAnswer(one.shininess(), 150.0)
    self.assertAnswer(other.shininess(), 150.0)

  def test_texture_scale(self) -> None:
    """What 'textureScale' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QDiffuseSpecularMapMaterial::textureScale() const
    self.assertAnswer(one.textureScale(), 1.0)
    self.assertAnswer(other.textureScale(), 1.0)

  def test_set_ambient(self) -> None:
    """What 'setAmbient' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::setAmbient(const QColor
    #      &ambient)
    one.setAmbient(QColor(12, 34, 56))
    self.assertAnswer(one.ambient(), QColor(12, 34, 56, 255))
    other.setAmbient(QColor(200, 100, 50, 128))
    self.assertAnswer(other.ambient(), QColor(200, 100, 50, 128))

  def test_set_diffuse(self) -> None:
    """What 'setDiffuse' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::setDiffuse(Qt3DRender::Q
    #      AbstractTexture *diffuse)
    diffuse = QAbstractTexture()
    one.setDiffuse(diffuse)
    diffuse2 = QAbstractTexture()
    other.setDiffuse(diffuse2)

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::setSpecular(Qt3DRender::
    #      QAbstractTexture *specular)
    specular = QAbstractTexture()
    one.setSpecular(specular)
    specular2 = QAbstractTexture()
    other.setSpecular(specular2)

  def test_set_shininess(self) -> None:
    """What 'setShininess' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::setShininess(float
    #      shininess)
    one.setShininess(1.5)
    self.assertAnswer(one.shininess(), 1.5)
    other.setShininess(0.25)
    self.assertAnswer(other.shininess(), 0.25)

  def test_set_texture_scale(self) -> None:
    """What 'setTextureScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::setTextureScale(float
    #      textureScale)
    one.setTextureScale(1.5)
    self.assertAnswer(one.textureScale(), 1.5)
    other.setTextureScale(0.25)
    self.assertAnswer(other.textureScale(), 0.25)

  def test_made(self) -> None:
    """What a new QDiffuseSpecularMapMaterial answers."""
    #  Qt3DExtras::QDiffuseSpecularMapMaterial::QDiffuseSpecularMapMaterial(Q
    #      t3DCore::QNode *parent)
    parent = QNode()
    made = QDiffuseSpecularMapMaterial(parent)
    parent2 = QNode()
    made = QDiffuseSpecularMapMaterial(parent2)
    made = QDiffuseSpecularMapMaterial()

  def test_ambient_changed(self) -> None:
    """What 'ambientChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::ambientChanged(const
    #      QColor &ambient)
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
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::diffuseChanged(
    #      Qt3DRender::QAbstractTexture *diffuse)
    diffuse = QAbstractTexture()
    self.assertEmits(one.diffuseChanged, (diffuse,), (diffuse,))
    diffuse2 = QAbstractTexture()
    self.assertEmits(other.diffuseChanged, (diffuse2,), (diffuse2,))

  def test_specular_changed(self) -> None:
    """What 'specularChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::specularChanged(
    #      Qt3DRender::QAbstractTexture *specular)
    specular = QAbstractTexture()
    self.assertEmits(one.specularChanged, (specular,), (specular,))
    specular2 = QAbstractTexture()
    self.assertEmits(other.specularChanged, (specular2,), (specular2,))

  def test_shininess_changed(self) -> None:
    """What 'shininessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QDiffuseSpecularMapMaterial::shininessChanged(float
    #      shininess)
    self.assertEmits(one.shininessChanged, (1.5,), (1.5,))
    self.assertEmits(other.shininessChanged, (0.25,), (0.25,))

  def test_texture_scale_changed(self) -> None:
    """What 'textureScaleChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DExtras::QDiffuseSpecularMapMaterial::textureScaleChanged(float
    #      textureScale)
    self.assertEmits(one.textureScaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.textureScaleChanged, (0.25,), (0.25,))
