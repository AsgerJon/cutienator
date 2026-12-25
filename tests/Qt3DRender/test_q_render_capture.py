"""
TestQRenderCapture asks each function of QRenderCapture what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QRenderCapture, QRenderCaptureReply
from cutienator.QtCore import QRect
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQRenderCapture(CharonTest):
  """The functions of QRenderCapture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRenderCapture()
    self.other = QRenderCapture()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QRenderCapture::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QRenderCapture.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QRenderCapture.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QRenderCapture.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QRenderCapture.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QRenderCapture::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_made(self) -> None:
    """What a new QRenderCapture answers."""
    #  Qt3DRender::QRenderCapture::QRenderCapture(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QRenderCapture(parent)
    parent2 = QNode()
    made = QRenderCapture(parent2)
    made = QRenderCapture()

  def test_request_capture(self) -> None:
    """What 'requestCapture' answers."""
    one, other = self.one, self.other
    #  Qt3DRender::QRenderCaptureReply
    #      *Qt3DRender::QRenderCapture::requestCapture(int captureId)
    self.assertIs(type(one.requestCapture(2)), QRenderCaptureReply)
    self.assertEqual(len(one.children()), 1)
    self.assertIs(type(other.requestCapture(3)), QRenderCaptureReply)
    self.assertEqual(len(other.children()), 1)
    #  Qt3DRender::QRenderCaptureReply
    #      *Qt3DRender::QRenderCapture::requestCapture()
    self.assertIs(type(one.requestCapture()), QRenderCaptureReply)
    self.assertEqual(len(one.children()), 2)
    self.assertIs(type(other.requestCapture()), QRenderCaptureReply)
    self.assertEqual(len(other.children()), 2)
    #  Qt3DRender::QRenderCaptureReply
    #      *Qt3DRender::QRenderCapture::requestCapture(const QRect &rect)
    self.assertIs(
        type(one.requestCapture(QRect(2, 3, 40, 30))), QRenderCaptureReply)
    self.assertEqual(len(one.children()), 3)
    self.assertIs(
        type(other.requestCapture(QRect(-5, 10, 25, 15))),
        QRenderCaptureReply)
    self.assertEqual(len(other.children()), 3)
