"""
TestQSGSimpleTextureNode asks each function of QSGSimpleTextureNode what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGSimpleTextureNode, QSGTexture

from tests.charon_test import CharonTest


class TestQSGSimpleTextureNode(CharonTest):
  """The functions of QSGSimpleTextureNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGSimpleTextureNode()
    self.other = QSGSimpleTextureNode()

  def test_rect(self) -> None:
    """What 'rect' answers."""
    one, other = self.one, self.other
    #  QRectF QSGSimpleTextureNode::rect() const
    self.assertAnswer(one.rect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.rect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_source_rect(self) -> None:
    """What 'sourceRect' answers."""
    one, other = self.one, self.other
    #  QRectF QSGSimpleTextureNode::sourceRect() const
    self.assertAnswer(one.sourceRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.sourceRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QSGTexture *QSGSimpleTextureNode::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_filtering(self) -> None:
    """What 'filtering' answers."""
    one, other = self.one, self.other
    #  QSGTexture::Filtering QSGSimpleTextureNode::filtering() const
    self.assertAnswer(one.filtering(), QSGTexture.Filtering.Nearest)
    self.assertAnswer(other.filtering(), QSGTexture.Filtering.Nearest)

  def test_texture_coordinates_transform(self) -> None:
    """What 'textureCoordinatesTransform' answers."""
    one, other = self.one, self.other
    #  TextureCoordinatesTransformMode
    #      QSGSimpleTextureNode::textureCoordinatesTransform() const
    self.assertAnswer(
        one.textureCoordinatesTransform(),
        QSGSimpleTextureNode.TextureCoordinatesTransformMode.NoTransform)
    self.assertAnswer(
        other.textureCoordinatesTransform(),
        QSGSimpleTextureNode.TextureCoordinatesTransformMode.NoTransform)

  def test_owns_texture(self) -> None:
    """What 'ownsTexture' answers."""
    one, other = self.one, self.other
    #  bool QSGSimpleTextureNode::ownsTexture() const
    self.assertAnswer(one.ownsTexture(), False)
    self.assertAnswer(other.ownsTexture(), False)

  def test_set_rect(self) -> None:
    """What 'setRect' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleTextureNode::setRect(const QRectF &rect)
    one.setRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.rect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.rect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QSGSimpleTextureNode::setRect(qreal x, qreal y, qreal w, qreal h)
    one.setRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.rect(), QRectF(1.5, 0.25, 3.0, -2.5))
    other.setRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.rect(), QRectF(0.25, 3.0, -2.5, 1.5))

  def test_set_source_rect(self) -> None:
    """What 'setSourceRect' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleTextureNode::setSourceRect(const QRectF &r)
    one.setSourceRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.sourceRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setSourceRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.sourceRect(), QRectF(-5.25, 10.0, 25.0, 15.0))
    #  void QSGSimpleTextureNode::setSourceRect(qreal x, qreal y, qreal w,
    #      qreal h)
    one.setSourceRect(1.5, 0.25, 3.0, -2.5)
    self.assertAnswer(one.sourceRect(), QRectF(1.5, 0.25, 3.0, -2.5))
    other.setSourceRect(0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(other.sourceRect(), QRectF(0.25, 3.0, -2.5, 1.5))

  def test_set_filtering(self) -> None:
    """What 'setFiltering' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleTextureNode::setFiltering(QSGTexture::Filtering
    #      filtering)
    one.setFiltering(QSGTexture.Filtering.Nearest)
    other.setFiltering(QSGTexture.Filtering.Linear)
    self.assertAnswer(other.filtering(), QSGTexture.Filtering.Linear)

  def test_set_texture_coordinates_transform(self) -> None:
    """What 'setTextureCoordinatesTransform' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleTextureNode::setTextureCoordinatesTransform(
    #      TextureCoordinatesTransformMode mode)
    one.setTextureCoordinatesTransform(
        QSGSimpleTextureNode.TextureCoordinatesTransformMode
        .MirrorHorizontally)
    self.assertAnswer(
        one.textureCoordinatesTransform(),
        QSGSimpleTextureNode.TextureCoordinatesTransformMode
        .MirrorHorizontally)
    other.setTextureCoordinatesTransform(
        QSGSimpleTextureNode.TextureCoordinatesTransformMode
        .MirrorVertically)
    self.assertAnswer(
        other.textureCoordinatesTransform(),
        QSGSimpleTextureNode.TextureCoordinatesTransformMode
        .MirrorVertically)

  def test_set_owns_texture(self) -> None:
    """What 'setOwnsTexture' answers."""
    one, other = self.one, self.other
    #  void QSGSimpleTextureNode::setOwnsTexture(bool owns)
    one.setOwnsTexture(True)
    self.assertAnswer(one.ownsTexture(), True)
    other.setOwnsTexture(False)

  def test_made(self) -> None:
    """What a new QSGSimpleTextureNode answers."""
    #  QSGSimpleTextureNode::QSGSimpleTextureNode()
    made = QSGSimpleTextureNode()
