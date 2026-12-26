"""
TestQRenderCaptureReply asks each function of QRenderCaptureReply what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DRender import QRenderCapture, QRenderCaptureReply
from cutienator.QtGui import QGuiApplication, QImage

from tests.charon_test import CharonTest


class TestQRenderCaptureReply(CharonTest):
  """The functions of QRenderCaptureReply."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    oneHolder = self.oneHolder = QRenderCapture()
    otherHolder = self.otherHolder = QRenderCapture()
    self.one = oneHolder.requestCapture()
    self.other = otherHolder.requestCapture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderCaptureReply::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QRenderCaptureReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderCaptureReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderCaptureReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderCaptureReply.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderCaptureReply::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_image(self) -> None:
    """What 'image' answers."""
    one, other = self.one, self.other
    #  QImage Qt3DRender::QRenderCaptureReply::image() const
    self.assertAnswer(one.image(), QImage())
    self.assertAnswer(other.image(), QImage())

  def test_is_complete(self) -> None:
    """What 'isComplete' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QRenderCaptureReply::isComplete() const
    self.assertAnswer(one.isComplete(), False)
    self.assertAnswer(other.isComplete(), False)

  def test_completed(self) -> None:
    """What 'completed' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QRenderCaptureReply::completed()
    self.assertEmits(one.completed, (), ())
    self.assertEmits(other.completed, (), ())
