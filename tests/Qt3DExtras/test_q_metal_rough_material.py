"""
TestQMetalRoughMaterial asks each function of QMetalRoughMaterial what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QMetalRoughMaterial
from cutienator.QtCore import QVariant
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMetalRoughMaterial(CharonTest):
  """The functions of QMetalRoughMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMetalRoughMaterial()
    self.other = QMetalRoughMaterial()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QMetalRoughMaterial::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QMetalRoughMaterial.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QMetalRoughMaterial.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMetalRoughMaterial.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QMetalRoughMaterial.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QMetalRoughMaterial::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_ambient_occlusion(self) -> None:
    """What 'ambientOcclusion' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DExtras::QMetalRoughMaterial::ambientOcclusion() const
    self.assertAnswer(one.ambientOcclusion(), QVariant())
    self.assertAnswer(other.ambientOcclusion(), QVariant())

  def test_normal(self) -> None:
    """What 'normal' answers."""
    one, other = self.one, self.other
    #  QVariant Qt3DExtras::QMetalRoughMaterial::normal() const
    self.assertAnswer(one.normal(), QVariant())
    self.assertAnswer(other.normal(), QVariant())

  def test_texture_scale(self) -> None:
    """What 'textureScale' answers."""
    one, other = self.one, self.other
    #  float Qt3DExtras::QMetalRoughMaterial::textureScale() const
    self.assertAnswer(one.textureScale(), 1.0)
    self.assertAnswer(other.textureScale(), 1.0)

  def test_set_base_color(self) -> None:
    """What 'setBaseColor' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setBaseColor(const QVariant
    #      &baseColor)
    one.setBaseColor(QVariant(5))
    self.assertAnswer(one.baseColor(), QVariant(5))
    other.setBaseColor(QVariant('12'))
    self.assertAnswer(other.baseColor(), QVariant('12'))

  def test_set_metalness(self) -> None:
    """What 'setMetalness' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setMetalness(const QVariant
    #      &metalness)
    one.setMetalness(QVariant(5))
    self.assertAnswer(one.metalness(), QVariant(5))
    other.setMetalness(QVariant('12'))
    self.assertAnswer(other.metalness(), QVariant('12'))

  def test_set_roughness(self) -> None:
    """What 'setRoughness' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setRoughness(const QVariant
    #      &roughness)
    one.setRoughness(QVariant(5))
    self.assertAnswer(one.roughness(), QVariant(5))
    other.setRoughness(QVariant('12'))
    self.assertAnswer(other.roughness(), QVariant('12'))

  def test_set_ambient_occlusion(self) -> None:
    """What 'setAmbientOcclusion' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setAmbientOcclusion(const
    #      QVariant &ambientOcclusion)
    one.setAmbientOcclusion(QVariant(5))
    self.assertAnswer(one.ambientOcclusion(), QVariant(5))
    other.setAmbientOcclusion(QVariant('12'))
    self.assertAnswer(other.ambientOcclusion(), QVariant('12'))

  def test_set_normal(self) -> None:
    """What 'setNormal' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setNormal(const QVariant
    #      &normal)
    one.setNormal(QVariant(5))
    self.assertAnswer(one.normal(), QVariant(5))
    other.setNormal(QVariant('12'))
    self.assertAnswer(other.normal(), QVariant('12'))

  def test_set_texture_scale(self) -> None:
    """What 'setTextureScale' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::setTextureScale(float
    #      textureScale)
    one.setTextureScale(1.5)
    self.assertAnswer(one.textureScale(), 1.5)
    other.setTextureScale(0.25)
    self.assertAnswer(other.textureScale(), 0.25)

  def test_made(self) -> None:
    """What a new QMetalRoughMaterial answers."""
    #  Qt3DExtras::QMetalRoughMaterial::QMetalRoughMaterial(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QMetalRoughMaterial(parent)
    parent2 = QNode()
    made = QMetalRoughMaterial(parent2)
    made = QMetalRoughMaterial()

  def test_base_color_changed(self) -> None:
    """What 'baseColorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::baseColorChanged(const QVariant
    #      &baseColor)
    self.assertEmits(one.baseColorChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.baseColorChanged, (QVariant('12'),), (QVariant('12'),))

  def test_metalness_changed(self) -> None:
    """What 'metalnessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::metalnessChanged(const QVariant
    #      &metalness)
    self.assertEmits(one.metalnessChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.metalnessChanged, (QVariant('12'),), (QVariant('12'),))

  def test_roughness_changed(self) -> None:
    """What 'roughnessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::roughnessChanged(const QVariant
    #      &roughness)
    self.assertEmits(one.roughnessChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.roughnessChanged, (QVariant('12'),), (QVariant('12'),))

  def test_ambient_occlusion_changed(self) -> None:
    """What 'ambientOcclusionChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::ambientOcclusionChanged(const
    #      QVariant &ambientOcclusion)
    self.assertEmits(
        one.ambientOcclusionChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.ambientOcclusionChanged, (QVariant('12'),), (QVariant('12'),))

  def test_normal_changed(self) -> None:
    """What 'normalChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::normalChanged(const QVariant
    #      &normal)
    self.assertEmits(one.normalChanged, (QVariant(5),), (QVariant(5),))
    self.assertEmits(
        other.normalChanged, (QVariant('12'),), (QVariant('12'),))

  def test_texture_scale_changed(self) -> None:
    """What 'textureScaleChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QMetalRoughMaterial::textureScaleChanged(float
    #      textureScale)
    self.assertEmits(one.textureScaleChanged, (1.5,), (1.5,))
    self.assertEmits(other.textureScaleChanged, (0.25,), (0.25,))
