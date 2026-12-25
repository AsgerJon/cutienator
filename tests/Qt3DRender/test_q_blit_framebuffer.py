"""
TestQBlitFramebuffer asks each function of QBlitFramebuffer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QBlitFramebuffer, QRenderTarget
from cutienator.QtCore import QRectF
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBlitFramebuffer(CharonTest):
  """The functions of QBlitFramebuffer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBlitFramebuffer()
    self.other = QBlitFramebuffer()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QBlitFramebuffer::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QBlitFramebuffer.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBlitFramebuffer.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBlitFramebuffer.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBlitFramebuffer.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QBlitFramebuffer::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QRenderTarget *Qt3DRender::QBlitFramebuffer::source() const
    self.assertIsNone(one.source())
    self.assertIsNone(other.source())

  def test_destination(self) -> None:
    """What 'destination' answers."""
    one, other = self.one, self.other
    #  QRenderTarget *Qt3DRender::QBlitFramebuffer::destination() const
    self.assertIsNone(one.destination())
    self.assertIsNone(other.destination())

  def test_source_rect(self) -> None:
    """What 'sourceRect' answers."""
    one, other = self.one, self.other
    #  QRectF Qt3DRender::QBlitFramebuffer::sourceRect() const
    self.assertAnswer(one.sourceRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.sourceRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_destination_rect(self) -> None:
    """What 'destinationRect' answers."""
    one, other = self.one, self.other
    #  QRectF Qt3DRender::QBlitFramebuffer::destinationRect() const
    self.assertAnswer(one.destinationRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.destinationRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_interpolation_method(self) -> None:
    """What 'interpolationMethod' answers."""
    one, other = self.one, self.other
    #  InterpolationMethod
    #      Qt3DRender::QBlitFramebuffer::interpolationMethod() const
    self.assertAnswer(
        one.interpolationMethod(),
        QBlitFramebuffer.InterpolationMethod.Linear)
    self.assertAnswer(
        other.interpolationMethod(),
        QBlitFramebuffer.InterpolationMethod.Linear)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::setSource(QRenderTarget *source)
    source = QRenderTarget()
    one.setSource(source)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    source2 = QRenderTarget()
    other.setSource(source2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_destination(self) -> None:
    """What 'setDestination' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::setDestination(QRenderTarget
    #      *destination)
    destination = QRenderTarget()
    one.setDestination(destination)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    destination2 = QRenderTarget()
    other.setDestination(destination2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_source_rect(self) -> None:
    """What 'setSourceRect' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::setSourceRect(const QRectF
    #      &sourceRect)
    one.setSourceRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.sourceRect(), QRectF(2.0, 2.0, 40.0, 31.0))
    other.setSourceRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.sourceRect(), QRectF(-5.0, 10.0, 25.0, 15.0))

  def test_set_destination_rect(self) -> None:
    """What 'setDestinationRect' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::setDestinationRect(const QRectF
    #      &destinationRect)
    one.setDestinationRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.destinationRect(), QRectF(2.0, 2.0, 40.0, 31.0))
    other.setDestinationRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(
        other.destinationRect(), QRectF(-5.0, 10.0, 25.0, 15.0))

  def test_set_interpolation_method(self) -> None:
    """What 'setInterpolationMethod' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::setInterpolationMethod(
    #      InterpolationMethod interpolationMethod)
    one.setInterpolationMethod(QBlitFramebuffer.InterpolationMethod.Linear)
    other.setInterpolationMethod(QBlitFramebuffer.InterpolationMethod.Linear)

  def test_made(self) -> None:
    """What a new QBlitFramebuffer answers."""
    #  Qt3DRender::QBlitFramebuffer::QBlitFramebuffer(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QBlitFramebuffer(parent)
    parent2 = QNode()
    made = QBlitFramebuffer(parent2)
    made = QBlitFramebuffer()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::sourceChanged()
    self.assertEmits(one.sourceChanged, (), ())
    self.assertEmits(other.sourceChanged, (), ())

  def test_destination_changed(self) -> None:
    """What 'destinationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::destinationChanged()
    self.assertEmits(one.destinationChanged, (), ())
    self.assertEmits(other.destinationChanged, (), ())

  def test_source_rect_changed(self) -> None:
    """What 'sourceRectChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::sourceRectChanged()
    self.assertEmits(one.sourceRectChanged, (), ())
    self.assertEmits(other.sourceRectChanged, (), ())

  def test_destination_rect_changed(self) -> None:
    """What 'destinationRectChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::destinationRectChanged()
    self.assertEmits(one.destinationRectChanged, (), ())
    self.assertEmits(other.destinationRectChanged, (), ())

  def test_source_attachment_point_changed(self) -> None:
    """What 'sourceAttachmentPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::sourceAttachmentPointChanged()
    self.assertEmits(one.sourceAttachmentPointChanged, (), ())
    self.assertEmits(other.sourceAttachmentPointChanged, (), ())

  def test_destination_attachment_point_changed(self) -> None:
    """What 'destinationAttachmentPointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::destinationAttachmentPointChanged()
    self.assertEmits(one.destinationAttachmentPointChanged, (), ())
    self.assertEmits(other.destinationAttachmentPointChanged, (), ())

  def test_interpolation_method_changed(self) -> None:
    """What 'interpolationMethodChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QBlitFramebuffer::interpolationMethodChanged()
    self.assertEmits(one.interpolationMethodChanged, (), ())
    self.assertEmits(other.interpolationMethodChanged, (), ())
