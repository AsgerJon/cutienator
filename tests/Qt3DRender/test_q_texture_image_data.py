"""
TestQTextureImageData asks each function of QTextureImageData what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QTextureImageData
from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtOpenGL import QOpenGLTexture

from tests.charon_test import CharonTest


class TestQTextureImageData(CharonTest):
  """The functions of QTextureImageData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureImageData()
    self.other = QTextureImageData()

  def test_is_compressed(self) -> None:
    """What 'isCompressed' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QTextureImageData::isCompressed() const
    self.assertAnswer(one.isCompressed(), False)
    self.assertAnswer(other.isCompressed(), False)

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::width() const
    self.assertAnswer(one.width(), -1)
    self.assertAnswer(other.width(), -1)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::height() const
    self.assertAnswer(one.height(), -1)
    self.assertAnswer(other.height(), -1)

  def test_depth(self) -> None:
    """What 'depth' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::depth() const
    self.assertAnswer(one.depth(), -1)
    self.assertAnswer(other.depth(), -1)

  def test_layers(self) -> None:
    """What 'layers' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::layers() const
    self.assertAnswer(one.layers(), -1)
    self.assertAnswer(other.layers(), -1)

  def test_mip_levels(self) -> None:
    """What 'mipLevels' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::mipLevels() const
    self.assertAnswer(one.mipLevels(), -1)
    self.assertAnswer(other.mipLevels(), -1)

  def test_faces(self) -> None:
    """What 'faces' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::faces() const
    self.assertAnswer(one.faces(), -1)
    self.assertAnswer(other.faces(), -1)

  def test_alignment(self) -> None:
    """What 'alignment' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QTextureImageData::alignment() const
    self.assertAnswer(one.alignment(), 1)
    self.assertAnswer(other.alignment(), 1)

  def test_target(self) -> None:
    """What 'target' answers."""
    one, other = self.one, self.other
    #  QOpenGLTexture::Target Qt3DRender::QTextureImageData::target() const
    self.assertAnswer(one.target(), QOpenGLTexture.Target.Target2D)
    self.assertAnswer(other.target(), QOpenGLTexture.Target.Target2D)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QOpenGLTexture::TextureFormat Qt3DRender::QTextureImageData::format()
    #      const
    self.assertAnswer(one.format(), QOpenGLTexture.TextureFormat.NoFormat)
    self.assertAnswer(other.format(), QOpenGLTexture.TextureFormat.NoFormat)

  def test_pixel_format(self) -> None:
    """What 'pixelFormat' answers."""
    one, other = self.one, self.other
    #  QOpenGLTexture::PixelFormat
    #      Qt3DRender::QTextureImageData::pixelFormat() const
    self.assertAnswer(one.pixelFormat(), QOpenGLTexture.PixelFormat.RGBA)
    self.assertAnswer(other.pixelFormat(), QOpenGLTexture.PixelFormat.RGBA)

  def test_pixel_type(self) -> None:
    """What 'pixelType' answers."""
    one, other = self.one, self.other
    #  QOpenGLTexture::PixelType Qt3DRender::QTextureImageData::pixelType()
    #      const
    self.assertAnswer(one.pixelType(), QOpenGLTexture.PixelType.UInt8)
    self.assertAnswer(other.pixelType(), QOpenGLTexture.PixelType.UInt8)

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray Qt3DRender::QTextureImageData::data(int layer, int face,
    #      int mipmapLevel) const
    self.assertAnswer(one.data(2, 3, 5), QByteArray(b''))
    self.assertAnswer(other.data(3, 5, 7), QByteArray(b''))
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(one.data(2), QByteArray(b''))
    self.assertAnswer(one.data(2, 3), QByteArray(b''))

  def test_set_width(self) -> None:
    """What 'setWidth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setWidth(int width)
    one.setWidth(2)
    self.assertAnswer(one.width(), 2)
    other.setWidth(3)
    self.assertAnswer(other.width(), 3)

  def test_set_height(self) -> None:
    """What 'setHeight' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setHeight(int height)
    one.setHeight(2)
    self.assertAnswer(one.height(), 2)
    other.setHeight(3)
    self.assertAnswer(other.height(), 3)

  def test_set_depth(self) -> None:
    """What 'setDepth' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setDepth(int depth)
    one.setDepth(2)
    self.assertAnswer(one.depth(), 2)
    other.setDepth(3)
    self.assertAnswer(other.depth(), 3)

  def test_set_layers(self) -> None:
    """What 'setLayers' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setLayers(int layers)
    one.setLayers(2)
    self.assertAnswer(one.layers(), 2)
    other.setLayers(3)
    self.assertAnswer(other.layers(), 3)

  def test_set_mip_levels(self) -> None:
    """What 'setMipLevels' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setMipLevels(int mipLevels)
    one.setMipLevels(2)
    self.assertAnswer(one.mipLevels(), 2)
    other.setMipLevels(3)
    self.assertAnswer(other.mipLevels(), 3)

  def test_set_faces(self) -> None:
    """What 'setFaces' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setFaces(int faces)
    one.setFaces(2)
    self.assertAnswer(one.faces(), 2)
    other.setFaces(3)
    self.assertAnswer(other.faces(), 3)

  def test_set_alignment(self) -> None:
    """What 'setAlignment' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setAlignment(int alignment)
    one.setAlignment(2)
    self.assertAnswer(one.alignment(), 2)
    other.setAlignment(3)
    self.assertAnswer(other.alignment(), 3)

  def test_set_target(self) -> None:
    """What 'setTarget' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setTarget(QOpenGLTexture::Target
    #      target)
    one.setTarget(QOpenGLTexture.Target.Target1D)
    other.setTarget(QOpenGLTexture.Target.TargetBuffer)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QTextureImageData::setFormat(QOpenGLTexture::TextureFo
    #      rmat format)
    one.setFormat(QOpenGLTexture.TextureFormat.R8_UNorm)
    other.setFormat(QOpenGLTexture.TextureFormat.LuminanceAlphaFormat)

  def test_set_pixel_format(self) -> None:
    """What 'setPixelFormat' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setPixelFormat(QOpenGLTexture::Pix
    #      elFormat pixelFormat)
    one.setPixelFormat(QOpenGLTexture.PixelFormat.Red)
    other.setPixelFormat(QOpenGLTexture.PixelFormat.LuminanceAlpha)

  def test_set_pixel_type(self) -> None:
    """What 'setPixelType' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QTextureImageData::setPixelType(QOpenGLTexture::PixelT
    #      ype pixelType)
    one.setPixelType(QOpenGLTexture.PixelType.Int8)
    other.setPixelType(QOpenGLTexture.PixelType.Float32_D32_UInt32_S8_X24)

  def test_set_image(self) -> None:
    """What 'setImage' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setImage(const QImage &a0)
    one.setImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(one.depth(), 1)
    self.assertAnswer(one.layers(), 1)
    self.assertAnswer(one.mipLevels(), 1)
    self.assertAnswer(one.faces(), 1)
    other.setImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(other.width(), 2)
    self.assertAnswer(other.height(), 2)
    self.assertAnswer(other.depth(), 1)
    self.assertAnswer(other.layers(), 1)
    self.assertAnswer(other.mipLevels(), 1)
    self.assertAnswer(other.faces(), 1)

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImageData::setData(const QByteArray &data,
    #      int blockSize, bool isCompressed)
    one.setData(QByteArray(b'Hello World'), 2, True)
    self.assertAnswer(one.isCompressed(), True)
    other.setData(QByteArray(b'abcdefgh'), 3, False)
    one.setData(QByteArray(b'Hello World'), 2)
    self.assertAnswer(one.isCompressed(), False)

  def test_made(self) -> None:
    """What a new QTextureImageData answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QTextureImageData::QTextureImageData()
    made = QTextureImageData()
    #  Qt3DRender::QTextureImageData::QTextureImageData(const
    #      Qt3DRender::QTextureImageData &other)
    made = QTextureImageData(other)
    made = QTextureImageData(one)
