"""
TestQClearBuffers asks each function of QClearBuffers what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QClearBuffers, QRenderTargetOutput
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQClearBuffers(CharonTest):
  """The functions of QClearBuffers."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QClearBuffers()
    self.other = QClearBuffers()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QClearBuffers::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QClearBuffers.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QClearBuffers.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QClearBuffers.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QClearBuffers.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QClearBuffers::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_buffers(self) -> None:
    """What 'buffers' answers."""
    one, other = self.one, self.other
    #  BufferType Qt3DRender::QClearBuffers::buffers() const
    self.assertAnswer(one.buffers(), QClearBuffers.BufferType.NULL)
    self.assertAnswer(other.buffers(), QClearBuffers.BufferType.NULL)

  def test_clear_color(self) -> None:
    """What 'clearColor' answers."""
    one, other = self.one, self.other
    #  QColor Qt3DRender::QClearBuffers::clearColor() const
    self.assertAnswer(one.clearColor(), QColor())
    self.assertAnswer(other.clearColor(), QColor())

  def test_clear_depth_value(self) -> None:
    """What 'clearDepthValue' answers."""
    one, other = self.one, self.other
    #  float Qt3DRender::QClearBuffers::clearDepthValue() const
    self.assertAnswer(one.clearDepthValue(), 1.0)
    self.assertAnswer(other.clearDepthValue(), 1.0)

  def test_clear_stencil_value(self) -> None:
    """What 'clearStencilValue' answers."""
    one, other = self.one, self.other
    #  int Qt3DRender::QClearBuffers::clearStencilValue() const
    self.assertAnswer(one.clearStencilValue(), 0)
    self.assertAnswer(other.clearStencilValue(), 0)

  def test_color_buffer(self) -> None:
    """What 'colorBuffer' answers."""
    one, other = self.one, self.other
    #  QRenderTargetOutput *Qt3DRender::QClearBuffers::colorBuffer() const
    self.assertIsNone(one.colorBuffer())
    self.assertIsNone(other.colorBuffer())

  def test_set_buffers(self) -> None:
    """What 'setBuffers' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::setBuffers(BufferType buffers)
    one.setBuffers(QClearBuffers.BufferType.ColorBuffer)
    self.assertAnswer(one.buffers(), QClearBuffers.BufferType.ColorBuffer)
    other.setBuffers(QClearBuffers.BufferType.AllBuffers)
    self.assertAnswer(other.buffers(), QClearBuffers.BufferType.AllBuffers)

  def test_set_clear_color(self) -> None:
    """What 'setClearColor' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::setClearColor(const QColor &color)
    one.setClearColor(QColor(12, 34, 56))
    self.assertAnswer(one.clearColor(), QColor(12, 34, 56, 255))
    other.setClearColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.clearColor(), QColor(200, 100, 50, 128))

  def test_set_clear_depth_value(self) -> None:
    """What 'setClearDepthValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::setClearDepthValue(float
    #      clearDepthValue)
    one.setClearDepthValue(1.5)
    other.setClearDepthValue(0.25)
    self.assertAnswer(other.clearDepthValue(), 0.25)

  def test_set_clear_stencil_value(self) -> None:
    """What 'setClearStencilValue' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::setClearStencilValue(int
    #      clearStencilValue)
    one.setClearStencilValue(2)
    self.assertAnswer(one.clearStencilValue(), 2)
    other.setClearStencilValue(3)
    self.assertAnswer(other.clearStencilValue(), 3)

  def test_set_color_buffer(self) -> None:
    """What 'setColorBuffer' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::setColorBuffer(QRenderTargetOutput
    #      *buffer)
    buffer = QRenderTargetOutput()
    one.setColorBuffer(buffer)
    buffer2 = QRenderTargetOutput()
    other.setColorBuffer(buffer2)

  def test_made(self) -> None:
    """What a new QClearBuffers answers."""
    #  Qt3DRender::QClearBuffers::QClearBuffers(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QClearBuffers(parent)
    parent2 = QNode()
    made = QClearBuffers(parent2)
    made = QClearBuffers()

  def test_buffers_changed(self) -> None:
    """What 'buffersChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::buffersChanged(BufferType buffers)
    self.assertEmits(
        one.buffersChanged,
        (QClearBuffers.BufferType.ColorBuffer,),
        (QClearBuffers.BufferType.ColorBuffer,))
    self.assertEmits(
        other.buffersChanged,
        (QClearBuffers.BufferType.AllBuffers,),
        (QClearBuffers.BufferType.AllBuffers,))

  def test_clear_color_changed(self) -> None:
    """What 'clearColorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::clearColorChanged(const QColor &color)
    self.assertEmits(
        one.clearColorChanged,
        (QColor(12, 34, 56),),
        (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.clearColorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_clear_depth_value_changed(self) -> None:
    """What 'clearDepthValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::clearDepthValueChanged(float
    #      clearDepthValue)
    self.assertEmits(one.clearDepthValueChanged, (1.5,), (1.5,))
    self.assertEmits(other.clearDepthValueChanged, (0.25,), (0.25,))

  def test_clear_stencil_value_changed(self) -> None:
    """What 'clearStencilValueChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::clearStencilValueChanged(int
    #      clearStencilValue)
    self.assertEmits(one.clearStencilValueChanged, (2,), (2,))
    self.assertEmits(other.clearStencilValueChanged, (3,), (3,))

  def test_color_buffer_changed(self) -> None:
    """What 'colorBufferChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QClearBuffers::colorBufferChanged(QRenderTargetOutput
    #      *buffer)
    buffer = QRenderTargetOutput()
    self.assertEmits(one.colorBufferChanged, (buffer,), (buffer,))
    buffer2 = QRenderTargetOutput()
    self.assertEmits(other.colorBufferChanged, (buffer2,), (buffer2,))
