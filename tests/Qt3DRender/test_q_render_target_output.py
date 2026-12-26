"""
TestQRenderTargetOutput asks each function of QRenderTargetOutput what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QRenderTargetOutput
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderTargetOutput(CharonTest):
  """The functions of QRenderTargetOutput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderTargetOutput()
    self.other = QRenderTargetOutput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderTargetOutput::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QRenderTargetOutput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderTargetOutput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderTargetOutput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderTargetOutput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderTargetOutput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_attachment_point(self) -> None:
    """What 'attachmentPoint' answers."""
    one, other = self.one, self.other
    #  AttachmentPoint Qt3DRender::QRenderTargetOutput::attachmentPoint()
    #      const
    self.assertAnswer(
        one.attachmentPoint(), QRenderTargetOutput.AttachmentPoint.Color0)
    self.assertAnswer(
        other.attachmentPoint(), QRenderTargetOutput.AttachmentPoint.Color0)

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QAbstractTexture *Qt3DRender::QRenderTargetOutput::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_mip_level(self) -> None:
    """What 'mipLevel' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QRenderTargetOutput::mipLevel() const
    self.assertAnswer(one.mipLevel(), 0)
    self.assertAnswer(other.mipLevel(), 0)

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QRenderTargetOutput::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_set_attachment_point(self) -> None:
    """What 'setAttachmentPoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::setAttachmentPoint(
    #      AttachmentPoint attachmentPoint)
    one.setAttachmentPoint(QRenderTargetOutput.AttachmentPoint.Color1)
    self.assertAnswer(
        one.attachmentPoint(), QRenderTargetOutput.AttachmentPoint.Color1)
    other.setAttachmentPoint(QRenderTargetOutput.AttachmentPoint.Right)
    self.assertAnswer(
        other.attachmentPoint(), QRenderTargetOutput.AttachmentPoint.Right)

  def test_set_texture(self) -> None:
    """What 'setTexture' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::setTexture(QAbstractTexture
    #      *texture)
    texture = QAbstractTexture()
    one.setTexture(texture)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    texture2 = QAbstractTexture()
    other.setTexture(texture2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_mip_level(self) -> None:
    """What 'setMipLevel' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::setMipLevel(int level)
    one.setMipLevel(2)
    self.assertAnswer(one.mipLevel(), 2)
    other.setMipLevel(3)
    self.assertAnswer(other.mipLevel(), 3)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_made(self) -> None:
    """What a new QRenderTargetOutput answers."""
    #  Qt3DRender::QRenderTargetOutput::QRenderTargetOutput(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QRenderTargetOutput(parent)
    parent2 = QNode()
    made = QRenderTargetOutput(parent2)
    made = QRenderTargetOutput()

  def test_attachment_point_changed(self) -> None:
    """What 'attachmentPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::attachmentPointChanged(
    #      AttachmentPoint attachmentPoint)
    self.assertEmits(
        one.attachmentPointChanged,
        (QRenderTargetOutput.AttachmentPoint.Color1,),
        (QRenderTargetOutput.AttachmentPoint.Color1,))
    self.assertEmits(
        other.attachmentPointChanged,
        (QRenderTargetOutput.AttachmentPoint.Right,),
        (QRenderTargetOutput.AttachmentPoint.Right,))

  def test_texture_changed(self) -> None:
    """What 'textureChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::textureChanged(QAbstractTexture
    #      *texture)
    texture = QAbstractTexture()
    self.assertEmits(one.textureChanged, (texture,), (texture,))
    texture2 = QAbstractTexture()
    self.assertEmits(other.textureChanged, (texture2,), (texture2,))

  def test_mip_level_changed(self) -> None:
    """What 'mipLevelChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::mipLevelChanged(int mipLevel)
    self.assertEmits(one.mipLevelChanged, (2,), (2,))
    self.assertEmits(other.mipLevelChanged, (3,), (3,))

  def test_layer_changed(self) -> None:
    """What 'layerChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderTargetOutput::layerChanged(int layer)
    self.assertEmits(one.layerChanged, (2,), (2,))
    self.assertEmits(other.layerChanged, (3,), (3,))
