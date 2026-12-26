"""
TestQAbstractTextureImage asks each function of QAbstractTextureImage what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QAbstractTextureImage, QTextureImage
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractTextureImage(CharonTest):
  """The functions of QAbstractTextureImage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureImage()
    self.other = QTextureImage()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QAbstractTextureImage::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractTextureImage.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractTextureImage.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractTextureImage.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractTextureImage.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QAbstractTextureImage::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_mip_level(self) -> None:
    """What 'mipLevel' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTextureImage::mipLevel() const
    self.assertAnswer(one.mipLevel(), 0)
    self.assertAnswer(other.mipLevel(), 0)

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QAbstractTextureImage::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_set_mip_level(self) -> None:
    """What 'setMipLevel' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTextureImage::setMipLevel(int level)
    one.setMipLevel(2)
    self.assertAnswer(one.mipLevel(), 2)
    other.setMipLevel(3)
    self.assertAnswer(other.mipLevel(), 3)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTextureImage::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_mip_level_changed(self) -> None:
    """What 'mipLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTextureImage::mipLevelChanged(int mipLevel)
    self.assertEmits(one.mipLevelChanged, (2,), (2,))
    self.assertEmits(other.mipLevelChanged, (3,), (3,))

  def test_layer_changed(self) -> None:
    """What 'layerChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTextureImage::layerChanged(int layer)
    self.assertEmits(one.layerChanged, (2,), (2,))
    self.assertEmits(other.layerChanged, (3,), (3,))

  def test_notify_data_generator_changed(self) -> None:
    """What 'notifyDataGeneratorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QAbstractTextureImage::notifyDataGeneratorChanged()
    one.notifyDataGeneratorChanged()
    other.notifyDataGeneratorChanged()

class TestQAbstractTextureImageOfQt(TestQAbstractTextureImage):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
