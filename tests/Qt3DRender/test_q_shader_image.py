"""
TestQShaderImage asks each function of QShaderImage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QShaderImage
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQShaderImage(CharonTest):
  """The functions of QShaderImage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QShaderImage()
    self.other = QShaderImage()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QShaderImage::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QShaderImage.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QShaderImage.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QShaderImage.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QShaderImage.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QShaderImage::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QAbstractTexture *Qt3DRender::QShaderImage::texture()
    #      const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_layered(self) -> None:
    """What 'layered' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QShaderImage::layered() const
    self.assertAnswer(one.layered(), False)
    self.assertAnswer(other.layered(), False)

  def test_mip_level(self) -> None:
    """What 'mipLevel' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QShaderImage::mipLevel() const
    self.assertAnswer(one.mipLevel(), 0)
    self.assertAnswer(other.mipLevel(), 0)

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QShaderImage::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_access(self) -> None:
    """What 'access' answers."""
    one, other = self.one, self.other
    #  Access Qt3DRender::QShaderImage::access() const
    self.assertAnswer(one.access(), QShaderImage.Access.ReadWrite)
    self.assertAnswer(other.access(), QShaderImage.Access.ReadWrite)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  ImageFormat Qt3DRender::QShaderImage::format() const
    self.assertAnswer(one.format(), QShaderImage.ImageFormat.Automatic)
    self.assertAnswer(other.format(), QShaderImage.ImageFormat.Automatic)

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setTexture(Qt3DRender::QAbstractTexture
    #      *texture)
    texture = QAbstractTexture()
    one.setTexture(texture)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    texture2 = QAbstractTexture()
    other.setTexture(texture2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_layered(self) -> None:
    """What 'setLayered' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setLayered(bool layered)
    one.setLayered(True)
    self.assertAnswer(one.layered(), True)
    other.setLayered(False)

  def test_set_mip_level(self) -> None:
    """What 'setMipLevel' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setMipLevel(int mipLevel)
    one.setMipLevel(2)
    self.assertAnswer(one.mipLevel(), 2)
    other.setMipLevel(3)
    self.assertAnswer(other.mipLevel(), 3)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_set_access(self) -> None:
    """What 'setAccess' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setAccess(Access access)
    one.setAccess(QShaderImage.Access.WriteOnly)
    self.assertAnswer(one.access(), QShaderImage.Access.WriteOnly)
    other.setAccess(QShaderImage.Access.ReadWrite)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::setFormat(ImageFormat format)
    one.setFormat(QShaderImage.ImageFormat.Automatic)
    other.setFormat(QShaderImage.ImageFormat.RGB10A2U)
    self.assertAnswer(other.format(), QShaderImage.ImageFormat.RGB10A2U)

  def test_made(self) -> None:
    """What a new QShaderImage answers."""
    #  Qt3DRender::QShaderImage::QShaderImage(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QShaderImage(parent)
    parent2 = QNode()
    made = QShaderImage(parent2)
    made = QShaderImage()

  def test_texture_changed(self) -> None:
    """What 'textureChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      Qt3DRender::QShaderImage::textureChanged(Qt3DRender::QAbstractText
    #      ure *texture)
    texture = QAbstractTexture()
    self.assertEmits(one.textureChanged, (texture,), (texture,))
    texture2 = QAbstractTexture()
    self.assertEmits(other.textureChanged, (texture2,), (texture2,))

  def test_layered_changed(self) -> None:
    """What 'layeredChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::layeredChanged(bool layered)
    self.assertEmits(one.layeredChanged, (True,), (True,))
    self.assertEmits(other.layeredChanged, (False,), (False,))

  def test_mip_level_changed(self) -> None:
    """What 'mipLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::mipLevelChanged(int mipLevel)
    self.assertEmits(one.mipLevelChanged, (2,), (2,))
    self.assertEmits(other.mipLevelChanged, (3,), (3,))

  def test_layer_changed(self) -> None:
    """What 'layerChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::layerChanged(int layer)
    self.assertEmits(one.layerChanged, (2,), (2,))
    self.assertEmits(other.layerChanged, (3,), (3,))

  def test_access_changed(self) -> None:
    """What 'accessChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::accessChanged(Access access)
    self.assertEmits(
        one.accessChanged,
        (QShaderImage.Access.WriteOnly,),
        (QShaderImage.Access.WriteOnly,))
    self.assertEmits(
        other.accessChanged,
        (QShaderImage.Access.ReadWrite,),
        (QShaderImage.Access.ReadWrite,))

  def test_format_changed(self) -> None:
    """What 'formatChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QShaderImage::formatChanged(ImageFormat format)
    self.assertEmits(
        one.formatChanged,
        (QShaderImage.ImageFormat.Automatic,),
        (QShaderImage.ImageFormat.Automatic,))
    self.assertEmits(
        other.formatChanged,
        (QShaderImage.ImageFormat.RGB10A2U,),
        (QShaderImage.ImageFormat.RGB10A2U,))
