"""
TestQTextureData asks each function of QTextureData what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QTextureData
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureData(CharonTest):
  """The functions of QTextureData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureData()
    self.other = QTextureData()

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureData::width() const
    self.assertAnswer(one.width(), 0)
    self.assertAnswer(other.width(), 0)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureData::height() const
    self.assertAnswer(one.height(), 0)
    self.assertAnswer(other.height(), 0)

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureData::depth() const
    self.assertAnswer(one.depth(), 0)
    self.assertAnswer(other.depth(), 0)

  def test_layers(self) -> None:
    """What 'layers' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureData::layers() const
    self.assertAnswer(one.layers(), 0)
    self.assertAnswer(other.layers(), 0)

  def test_is_auto_mip_map_generation_enabled(self) -> None:
    """What 'isAutoMipMapGenerationEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QTextureData::isAutoMipMapGenerationEnabled() const
    self.assertAnswer(one.isAutoMipMapGenerationEnabled(), False)
    self.assertAnswer(other.isAutoMipMapGenerationEnabled(), False)

  def test_maximum_anisotropy(self) -> None:
    """What 'maximumAnisotropy' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QTextureData::maximumAnisotropy() const
    self.assertAnswer(one.maximumAnisotropy(), 0.0)
    self.assertAnswer(other.maximumAnisotropy(), 0.0)

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setHeight(int height)
    one.setHeight(2)
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.height(), 3)

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setDepth(int depth)
    one.setDepth(2)
    self.assertAnswer(one.depth(), 2)
    other.setDepth(3)
    self.assertAnswer(other.depth(), 3)

  def test_set_layers(self) -> None:
    """What 'setLayers' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setLayers(int layers)
    one.setLayers(2)
    self.assertAnswer(one.layers(), 2)
    other.setLayers(3)
    self.assertAnswer(other.layers(), 3)

  def test_set_auto_mip_map_generation_enabled(self) -> None:
    """What 'setAutoMipMapGenerationEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setAutoMipMapGenerationEnabled(bool
    #      isAutoMipMapGenerationEnabled)
    one.setAutoMipMapGenerationEnabled(True)
    self.assertAnswer(one.isAutoMipMapGenerationEnabled(), True)
    other.setAutoMipMapGenerationEnabled(False)

  def test_set_maximum_anisotropy(self) -> None:
    """What 'setMaximumAnisotropy' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureData::setMaximumAnisotropy(float
    #      maximumAnisotropy)
    one.setMaximumAnisotropy(1.5)
    self.assertAnswer(one.maximumAnisotropy(), 1.5)
    other.setMaximumAnisotropy(0.25)
    self.assertAnswer(other.maximumAnisotropy(), 0.25)

  def test_made(self) -> None:
    """What a new QTextureData answers."""
    #  Qt3DRender::QTextureData::QTextureData()
    made = QTextureData()

  def test_image_data(self) -> None:
    """What 'imageData' answers."""
    one, other = self.one, self.other
    #  QList<QTextureImageDataPtr> Qt3DRender::QTextureData::imageData()
    #      const
    self.assertEqual(len(one.imageData()), 0)
    self.assertEqual(len(other.imageData()), 0)
