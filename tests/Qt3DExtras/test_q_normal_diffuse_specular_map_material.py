"""
TestQNormalDiffuseSpecularMapMaterial asks each function of
QNormalDiffuseSpecularMapMaterial what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QNormalDiffuseSpecularMapMaterial
from cutienator.Qt3DRender import QAbstractTexture, QTexture2D
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQNormalDiffuseSpecularMapMaterial(CharonTest):
  """The functions of QNormalDiffuseSpecularMapMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNormalDiffuseSpecularMapMaterial()
    self.other = QNormalDiffuseSpecularMapMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QNormalDiffuseSpecularMapMaterial::tr(const char
    #      *s, const char *c, int n)
    self.assertAnswer(
        QNormalDiffuseSpecularMapMaterial.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QNormalDiffuseSpecularMapMaterial.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QNormalDiffuseSpecularMapMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QNormalDiffuseSpecularMapMaterial.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject
    #      *Qt3DExtras::QNormalDiffuseSpecularMapMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_ambient(self) -> None:
    """What 'ambient' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DExtras::QNormalDiffuseSpecularMapMaterial::ambient() const
    self.assertAnswer(
        one.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))
    self.assertAnswer(
        other.ambient(), QColor.fromRgba64(3277, 3277, 3277, 65535))

  def test_diffuse(self) -> None:
    """What 'diffuse' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QNormalDiffuseSpecularMapMaterial::diffuse() const
    self.assertIs(type(one.diffuse()), QTexture2D)
    self.assertIs(type(other.diffuse()), QTexture2D)

  def test_normal(self) -> None:
    """What 'normal' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QNormalDiffuseSpecularMapMaterial::normal() const
    self.assertIs(type(one.normal()), QTexture2D)
    self.assertIs(type(other.normal()), QTexture2D)

  def test_specular(self) -> None:
    """What 'specular' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture
    #      *Qt3DExtras::QNormalDiffuseSpecularMapMaterial::specular() const
    self.assertIs(type(one.specular()), QTexture2D)
    self.assertIs(type(other.specular()), QTexture2D)

  def test_shininess(self) -> None:
    """What 'shininess' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QNormalDiffuseSpecularMapMaterial::shininess() const
    self.assertAnswer(one.shininess(), 150.0)
    self.assertAnswer(other.shininess(), 150.0)

  def test_texture_scale(self) -> None:
    """What 'textureScale' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QNormalDiffuseSpecularMapMaterial::textureScale()
    #      const
    self.assertAnswer(one.textureScale(), 1.0)
    self.assertAnswer(other.textureScale(), 1.0)

  def test_set_ambient(self) -> None:
    """What 'setAmbient' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setAmbient(const
    #      QColor &ambient)
    one.setAmbient(QColor(12, 34, 56))
    self.assertAnswer(one.ambient(), QColor(12, 34, 56, 255))
    other.setAmbient(QColor(200, 100, 50, 128))
    self.assertAnswer(other.ambient(), QColor(200, 100, 50, 128))

  def test_set_diffuse(self) -> None:
    """What 'setDiffuse' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setDiffuse(
    #      Qt3DRender::QAbstractTexture *diffuse)
    diffuse = QAbstractTexture()
    one.setDiffuse(diffuse)
    diffuse2 = QAbstractTexture()
    other.setDiffuse(diffuse2)

  def test_set_normal(self) -> None:
    """What 'setNormal' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setNormal(
    #      Qt3DRender::QAbstractTexture *normal)
    normal = QAbstractTexture()
    one.setNormal(normal)
    normal2 = QAbstractTexture()
    other.setNormal(normal2)

  def test_set_specular(self) -> None:
    """What 'setSpecular' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setSpecular(
    #      Qt3DRender::QAbstractTexture *specular)
    specular = QAbstractTexture()
    one.setSpecular(specular)
    specular2 = QAbstractTexture()
    other.setSpecular(specular2)

  def test_set_shininess(self) -> None:
    """What 'setShininess' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setShininess(float
    #      shininess)
    one.setShininess(1.5)
    self.assertAnswer(one.shininess(), 1.5)
    other.setShininess(0.25)
    self.assertAnswer(other.shininess(), 0.25)

  def test_set_texture_scale(self) -> None:
    """What 'setTextureScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::setTextureScale(
    #      float textureScale)
    one.setTextureScale(1.5)
    self.assertAnswer(one.textureScale(), 1.5)
    other.setTextureScale(0.25)
    self.assertAnswer(other.textureScale(), 0.25)

  def test_made(self) -> None:
    """What a new QNormalDiffuseSpecularMapMaterial answers."""
    #  Qt3DExtras::QNormalDiffuseSpecularMapMaterial::QNormalDiffuseSpecularM
    #      apMaterial(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QNormalDiffuseSpecularMapMaterial(parent)
    parent2 = QNode()
    made = QNormalDiffuseSpecularMapMaterial(parent2)
    made = QNormalDiffuseSpecularMapMaterial()

  def test_ambient_changed(self) -> None:
    """What 'ambientChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::ambientChanged(
    #      const QColor &ambient)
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
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::diffuseChanged(
    #      Qt3DRender::QAbstractTexture *diffuse)
    diffuse = QAbstractTexture()
    self.assertEmits(one.diffuseChanged, (diffuse,), (diffuse,))
    diffuse2 = QAbstractTexture()
    self.assertEmits(other.diffuseChanged, (diffuse2,), (diffuse2,))

  def test_normal_changed(self) -> None:
    """What 'normalChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::normalChanged(
    #      Qt3DRender::QAbstractTexture *normal)
    normal = QAbstractTexture()
    self.assertEmits(one.normalChanged, (normal,), (normal,))
    normal2 = QAbstractTexture()
    self.assertEmits(other.normalChanged, (normal2,), (normal2,))

  def test_specular_changed(self) -> None:
    """What 'specularChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::specularChanged(
    #      Qt3DRender::QAbstractTexture *specular)
    specular = QAbstractTexture()
    self.assertEmits(one.specularChanged, (specular,), (specular,))
    specular2 = QAbstractTexture()
    self.assertEmits(other.specularChanged, (specular2,), (specular2,))

  def test_shininess_changed(self) -> None:
    """What 'shininessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::shininessChanged(
    #      float shininess)
    self.assertEmits(one.shininessChanged, (1.5,), (1.5,))
    self.assertEmits(other.shininessChanged, (0.25,), (0.25,))

  def test_texture_scale_changed(self) -> None:
    """What 'textureScaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QNormalDiffuseSpecularMapMaterial::textureScaleChange
    #      d(float textureScale)
    self.assertEmits(one.textureScaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.textureScaleChanged, (0.25,), (0.25,))
