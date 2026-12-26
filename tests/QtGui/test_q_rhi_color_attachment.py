"""
TestQRhiColorAttachment asks each function of QRhiColorAttachment what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiColorAttachment

from tests.charon_test import CharonTest


class TestQRhiColorAttachment(CharonTest):
  """The functions of QRhiColorAttachment."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiColorAttachment()
    self.other = QRhiColorAttachment()

  def test_texture(self) -> None:
    """What 'texture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QRhiColorAttachment::texture() const
    self.assertIsNone(one.texture())
    self.assertIsNone(other.texture())

  def test_render_buffer(self) -> None:
    """What 'renderBuffer' answers."""
    one, other = self.one, self.other
    #  QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const
    self.assertIsNone(one.renderBuffer())
    self.assertIsNone(other.renderBuffer())

  def test_layer(self) -> None:
    """What 'layer' answers."""
    one, other = self.one, self.other
    #  int QRhiColorAttachment::layer() const
    self.assertAnswer(one.layer(), 0)
    self.assertAnswer(other.layer(), 0)

  def test_level(self) -> None:
    """What 'level' answers."""
    one, other = self.one, self.other
    #  int QRhiColorAttachment::level() const
    self.assertAnswer(one.level(), 0)
    self.assertAnswer(other.level(), 0)

  def test_resolve_texture(self) -> None:
    """What 'resolveTexture' answers."""
    one, other = self.one, self.other
    #  QRhiTexture *QRhiColorAttachment::resolveTexture() const
    self.assertIsNone(one.resolveTexture())
    self.assertIsNone(other.resolveTexture())

  def test_resolve_layer(self) -> None:
    """What 'resolveLayer' answers."""
    one, other = self.one, self.other
    #  int QRhiColorAttachment::resolveLayer() const
    self.assertAnswer(one.resolveLayer(), 0)
    self.assertAnswer(other.resolveLayer(), 0)

  def test_resolve_level(self) -> None:
    """What 'resolveLevel' answers."""
    one, other = self.one, self.other
    #  int QRhiColorAttachment::resolveLevel() const
    self.assertAnswer(one.resolveLevel(), 0)
    self.assertAnswer(other.resolveLevel(), 0)

  def test_multi_view_count(self) -> None:
    """What 'multiViewCount' answers."""
    one, other = self.one, self.other
    #  int QRhiColorAttachment::multiViewCount() const
    self.assertAnswer(one.multiViewCount(), 0)
    self.assertAnswer(other.multiViewCount(), 0)

  def test_set_layer(self) -> None:
    """What 'setLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiColorAttachment::setLayer(int layer)
    one.setLayer(2)
    self.assertAnswer(one.layer(), 2)
    other.setLayer(3)
    self.assertAnswer(other.layer(), 3)

  def test_set_level(self) -> None:
    """What 'setLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiColorAttachment::setLevel(int level)
    one.setLevel(2)
    self.assertAnswer(one.level(), 2)
    other.setLevel(3)
    self.assertAnswer(other.level(), 3)

  def test_set_resolve_layer(self) -> None:
    """What 'setResolveLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiColorAttachment::setResolveLayer(int layer)
    one.setResolveLayer(2)
    self.assertAnswer(one.resolveLayer(), 2)
    other.setResolveLayer(3)
    self.assertAnswer(other.resolveLayer(), 3)

  def test_set_resolve_level(self) -> None:
    """What 'setResolveLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiColorAttachment::setResolveLevel(int level)
    one.setResolveLevel(2)
    self.assertAnswer(one.resolveLevel(), 2)
    other.setResolveLevel(3)
    self.assertAnswer(other.resolveLevel(), 3)

  def test_set_multi_view_count(self) -> None:
    """What 'setMultiViewCount' answers."""
    one, other = self.one, self.other
    #  void QRhiColorAttachment::setMultiViewCount(int count)
    one.setMultiViewCount(2)
    self.assertAnswer(one.multiViewCount(), 2)
    other.setMultiViewCount(3)
    self.assertAnswer(other.multiViewCount(), 3)

  def test_made(self) -> None:
    """What a new QRhiColorAttachment answers."""
    one, other = self.one, self.other
    #  QRhiColorAttachment::QRhiColorAttachment()
    made = QRhiColorAttachment()
    #  QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
    #      &other)
    made = QRhiColorAttachment(other)
    made = QRhiColorAttachment(one)
