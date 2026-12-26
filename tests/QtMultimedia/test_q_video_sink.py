"""
TestQVideoSink asks each function of QVideoSink what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject, QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtMultimedia import QVideoFrame, QVideoSink

from tests.charon_test import CharonTest


class TestQVideoSink(CharonTest):
  """The functions of QVideoSink."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVideoSink()
    self.other = QVideoSink()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVideoSink::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVideoSink.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QVideoSink.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVideoSink.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVideoSink.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVideoSink::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_video_size(self) -> None:
    """What 'videoSize' answers."""
    one, other = self.one, self.other
    #  QSize QVideoSink::videoSize() const
    self.assertAnswer(one.videoSize(), QSize(-1, -1))
    self.assertAnswer(other.videoSize(), QSize(-1, -1))

  def test_subtitle_text(self) -> None:
    """What 'subtitleText' answers."""
    one, other = self.one, self.other
    #  QString QVideoSink::subtitleText() const
    self.assertAnswer(one.subtitleText(), '')
    self.assertAnswer(other.subtitleText(), '')

  def test_video_frame(self) -> None:
    """What 'videoFrame' answers."""
    one, other = self.one, self.other
    #  QVideoFrame QVideoSink::videoFrame() const
    given = one.videoFrame()
    self.assertIs(type(given), QVideoFrame)
    given = other.videoFrame()
    self.assertIs(type(given), QVideoFrame)

  def test_rhi(self) -> None:
    """What 'rhi' answers."""
    one, other = self.one, self.other
    #  QRhi *QVideoSink::rhi() const
    self.assertIsNone(one.rhi())
    self.assertIsNone(other.rhi())

  def test_platform_video_sink(self) -> None:
    """What 'platformVideoSink' answers."""
    one, other = self.one, self.other
    #  QPlatformVideoSink *QVideoSink::platformVideoSink() const
    self.assertIsNotNone(one.platformVideoSink())
    self.assertIsNotNone(other.platformVideoSink())

  def test_set_subtitle_text(self) -> None:
    """What 'setSubtitleText' answers."""
    one, other = self.one, self.other
    #  void QVideoSink::setSubtitleText(const QString &subtitle)
    one.setSubtitleText('Hello World')
    self.assertAnswer(one.subtitleText(), 'Hello World')
    other.setSubtitleText('abcdefgh')
    self.assertAnswer(other.subtitleText(), 'abcdefgh')

  def test_set_video_frame(self) -> None:
    """What 'setVideoFrame' answers."""
    one, other = self.one, self.other
    #  void QVideoSink::setVideoFrame(const QVideoFrame &frame)
    one.setVideoFrame(
        QVideoFrame(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertAnswer(one.videoSize(), QSize(3, 2))
    other.setVideoFrame(QVideoFrame())

  def test_made(self) -> None:
    """What a new QVideoSink answers."""
    #  QVideoSink::QVideoSink(QObject *parent)
    parent = QObject()
    made = QVideoSink(parent)
    parent2 = QObject()
    made = QVideoSink(parent2)
    made = QVideoSink()

  def test_subtitle_text_changed(self) -> None:
    """What 'subtitleTextChanged' answers."""
    one, other = self.one, self.other
    #  void QVideoSink::subtitleTextChanged(const QString &subtitleText)
    #      const
    self.assertEmits(
        one.subtitleTextChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.subtitleTextChanged, ('abcdefgh',), ('abcdefgh',))

  def test_video_size_changed(self) -> None:
    """What 'videoSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QVideoSink::videoSizeChanged()
    self.assertEmits(one.videoSizeChanged, (), ())
    self.assertEmits(other.videoSizeChanged, (), ())

class TestQVideoSinkOfQt(TestQVideoSink):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
