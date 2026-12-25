"""
TestQVideoFrameInput asks each function of QVideoFrameInput what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject, QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtMultimedia import QVideoFrame, QVideoFrameFormat
from cutienator.QtMultimedia import QVideoFrameInput

from tests.charon_test import CharonTest


class TestQVideoFrameInput(CharonTest):
  """The functions of QVideoFrameInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVideoFrameInput()
    self.other = QVideoFrameInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVideoFrameInput::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVideoFrameInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVideoFrameInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVideoFrameInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVideoFrameInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVideoFrameInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat QVideoFrameInput::format() const
    given = one.format()
    self.assertIs(type(given), QVideoFrameFormat)
    given = other.format()
    self.assertIs(type(given), QVideoFrameFormat)

  def test_capture_session(self) -> None:
    """What 'captureSession' answers."""
    one, other = self.one, self.other
    #  QMediaCaptureSession *QVideoFrameInput::captureSession() const
    self.assertIsNone(one.captureSession())
    self.assertIsNone(other.captureSession())

  def test_made(self) -> None:
    """What a new QVideoFrameInput answers."""
    #  QVideoFrameInput::QVideoFrameInput(QObject *parent)
    parent = QObject()
    made = QVideoFrameInput(parent)
    parent2 = QObject()
    made = QVideoFrameInput(parent2)
    made = QVideoFrameInput()
    #  QVideoFrameInput::QVideoFrameInput(const QVideoFrameFormat &format,
    #      QObject *parent)
    parent3 = QObject()
    made = QVideoFrameInput(
        QVideoFrameFormat(
            QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888),
        parent3)
    parent4 = QObject()
    made = QVideoFrameInput(QVideoFrameFormat(), parent4)
    made = QVideoFrameInput(
        QVideoFrameFormat(
            QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888))

  def test_send_video_frame(self) -> None:
    """What 'sendVideoFrame' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrameInput::sendVideoFrame(const QVideoFrame &frame)
    self.assertAnswer(
        one.sendVideoFrame(
            QVideoFrame(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        False)
    self.assertAnswer(other.sendVideoFrame(QVideoFrame()), False)
    self.assertAnswer(
        one.sendVideoFrame(
            QVideoFrame(
                QImage.fromData(
                    QByteArray(
                        b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 2'
                        b'00 100 50 9 8 7 ')))),
        False)
    self.assertAnswer(other.sendVideoFrame(QVideoFrame()), False)

  def test_ready_to_send_video_frame(self) -> None:
    """What 'readyToSendVideoFrame' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameInput::readyToSendVideoFrame()
    self.assertEmits(one.readyToSendVideoFrame, (), ())
    self.assertEmits(other.readyToSendVideoFrame, (), ())
