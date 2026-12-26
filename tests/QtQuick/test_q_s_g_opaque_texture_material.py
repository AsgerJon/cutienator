"""
TestQSGOpaqueTextureMaterial asks each function of QSGOpaqueTextureMaterial
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGOpaqueTextureMaterial, QSGRendererInterface
from cutienator.QtQuick import QSGTexture

from tests.charon_test import CharonTest


class TestQSGOpaqueTextureMaterial(CharonTest):
  """The functions of QSGOpaqueTextureMaterial."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGOpaqueTextureMaterial()
    self.other = QSGOpaqueTextureMaterial()

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QSGMaterialType *QSGOpaqueTextureMaterial::type() const
    self.assertIsNotNone(one.type())
    self.assertIsNotNone(other.type())

  def test_create_shader(self) -> None:
    """What 'createShader' answers."""
    one, other = self.one, self.other
    #  QSGMaterialShader *QSGOpaqueTextureMaterial::createShader(QSGRendererI
    #      nterface::RenderMode renderMode) const
    self.assertIsNotNone(
        one.createShader(
            QSGRendererInterface.RenderMode.RenderMode2DNoDepthBuffer))
    self.assertIsNotNone(
        other.createShader(QSGRendererInterface.RenderMode.RenderMode3D))

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QSGTexture *QSGOpaqueTextureMaterial::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_mipmap_filtering(self) -> None:
    """What 'mipmapFiltering' answers."""
    one, other = self.one, self.other
    #  QSGTexture::Filtering QSGOpaqueTextureMaterial::mipmapFiltering()
    #      const
    self.assertAnswer(one.mipmapFiltering(), QSGTexture.Filtering.NULL)
    self.assertAnswer(other.mipmapFiltering(), QSGTexture.Filtering.NULL)

  def test_filtering(self) -> None:
    """What 'filtering' answers."""
    one, other = self.one, self.other
    #  QSGTexture::Filtering QSGOpaqueTextureMaterial::filtering() const
    self.assertAnswer(one.filtering(), QSGTexture.Filtering.Nearest)
    self.assertAnswer(other.filtering(), QSGTexture.Filtering.Nearest)

  def test_horizontal_wrap_mode(self) -> None:
    """What 'horizontalWrapMode' answers."""
    one, other = self.one, self.other
    #  QSGTexture::WrapMode QSGOpaqueTextureMaterial::horizontalWrapMode()
    #      const
    self.assertAnswer(
        one.horizontalWrapMode(), QSGTexture.WrapMode.ClampToEdge)
    self.assertAnswer(
        other.horizontalWrapMode(), QSGTexture.WrapMode.ClampToEdge)

  def test_vertical_wrap_mode(self) -> None:
    """What 'verticalWrapMode' answers."""
    one, other = self.one, self.other
    #  QSGTexture::WrapMode QSGOpaqueTextureMaterial::verticalWrapMode()
    #      const
    self.assertAnswer(
        one.verticalWrapMode(), QSGTexture.WrapMode.ClampToEdge)
    self.assertAnswer(
        other.verticalWrapMode(), QSGTexture.WrapMode.ClampToEdge)

  def test_anisotropy_level(self) -> None:
    """What 'anisotropyLevel' answers."""
    one, other = self.one, self.other
    #  QSGTexture::AnisotropyLevel
    #      QSGOpaqueTextureMaterial::anisotropyLevel() const
    self.assertAnswer(
        one.anisotropyLevel(), QSGTexture.AnisotropyLevel.AnisotropyNone)
    self.assertAnswer(
        other.anisotropyLevel(), QSGTexture.AnisotropyLevel.AnisotropyNone)

  def test_set_mipmap_filtering(self) -> None:
    """What 'setMipmapFiltering' answers."""
    one, other = self.one, self.other
    #  void
    #      QSGOpaqueTextureMaterial::setMipmapFiltering(QSGTexture::Filtering
    #      filteringType)
    one.setMipmapFiltering(QSGTexture.Filtering.Nearest)
    self.assertAnswer(one.mipmapFiltering(), QSGTexture.Filtering.Nearest)
    other.setMipmapFiltering(QSGTexture.Filtering.Linear)
    self.assertAnswer(other.mipmapFiltering(), QSGTexture.Filtering.Linear)

  def test_set_filtering(self) -> None:
    """What 'setFiltering' answers."""
    one, other = self.one, self.other
    #  void QSGOpaqueTextureMaterial::setFiltering(QSGTexture::Filtering
    #      filteringType)
    one.setFiltering(QSGTexture.Filtering.Nearest)
    other.setFiltering(QSGTexture.Filtering.Linear)
    self.assertAnswer(other.filtering(), QSGTexture.Filtering.Linear)

  def test_set_horizontal_wrap_mode(self) -> None:
    """What 'setHorizontalWrapMode' answers."""
    one, other = self.one, self.other
    #  void
    #      QSGOpaqueTextureMaterial::setHorizontalWrapMode(QSGTexture::WrapMo
    #      de mode)
    one.setHorizontalWrapMode(QSGTexture.WrapMode.ClampToEdge)
    other.setHorizontalWrapMode(QSGTexture.WrapMode.MirroredRepeat)
    self.assertAnswer(other.horizontalWrapMode(), QSGTexture.WrapMode.Repeat)

  def test_set_vertical_wrap_mode(self) -> None:
    """What 'setVerticalWrapMode' answers."""
    one, other = self.one, self.other
    #  void
    #      QSGOpaqueTextureMaterial::setVerticalWrapMode(QSGTexture::WrapMode
    #      mode)
    one.setVerticalWrapMode(QSGTexture.WrapMode.ClampToEdge)
    other.setVerticalWrapMode(QSGTexture.WrapMode.MirroredRepeat)
    self.assertAnswer(other.verticalWrapMode(), QSGTexture.WrapMode.Repeat)

  def test_set_anisotropy_level(self) -> None:
    """What 'setAnisotropyLevel' answers."""
    one, other = self.one, self.other
    #  void QSGOpaqueTextureMaterial::setAnisotropyLevel(QSGTexture::Anisotro
    #      pyLevel level)
    one.setAnisotropyLevel(QSGTexture.AnisotropyLevel.Anisotropy2x)
    self.assertAnswer(
        one.anisotropyLevel(), QSGTexture.AnisotropyLevel.Anisotropy2x)
    other.setAnisotropyLevel(QSGTexture.AnisotropyLevel.Anisotropy16x)
    self.assertAnswer(
        other.anisotropyLevel(), QSGTexture.AnisotropyLevel.Anisotropy16x)

  def test_made(self) -> None:
    """What a new QSGOpaqueTextureMaterial answers."""
    #  QSGOpaqueTextureMaterial::QSGOpaqueTextureMaterial()
    made = QSGOpaqueTextureMaterial()

class TestQSGOpaqueTextureMaterialOfQt(TestQSGOpaqueTextureMaterial):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
