"""
TestQImageReader asks each function of QImageReader what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QRect, QSize
from cutienator.QtGui import QColor, QGuiApplication, QImageReader

from tests.charon_test import CharonTest


class TestQImageReader(CharonTest):
  """The functions of QImageReader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QImageReader()
    self.other = QImageReader()

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QByteArray QImageReader::format() const
    self.assertAnswer(one.format(), QByteArray(b''))
    self.assertAnswer(other.format(), QByteArray(b''))

  def test_auto_detect_image_format(self) -> None:
    """What 'autoDetectImageFormat' answers."""
    one, other = self.one, self.other
    #  bool QImageReader::autoDetectImageFormat() const
    self.assertAnswer(one.autoDetectImageFormat(), True)
    self.assertAnswer(other.autoDetectImageFormat(), True)

  def test_decide_format_from_content(self) -> None:
    """What 'decideFormatFromContent' answers."""
    one, other = self.one, self.other
    #  bool QImageReader::decideFormatFromContent() const
    self.assertAnswer(one.decideFormatFromContent(), False)
    self.assertAnswer(other.decideFormatFromContent(), False)

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QImageReader::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QImageReader::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_clip_rect(self) -> None:
    """What 'clipRect' answers."""
    one, other = self.one, self.other
    #  QRect QImageReader::clipRect() const
    self.assertAnswer(one.clipRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.clipRect(), QRect(0, 0, 0, 0))

  def test_scaled_size(self) -> None:
    """What 'scaledSize' answers."""
    one, other = self.one, self.other
    #  QSize QImageReader::scaledSize() const
    self.assertAnswer(one.scaledSize(), QSize(-1, -1))
    self.assertAnswer(other.scaledSize(), QSize(-1, -1))

  def test_quality(self) -> None:
    """What 'quality' answers."""
    one, other = self.one, self.other
    #  int QImageReader::quality() const
    self.assertAnswer(one.quality(), -1)
    self.assertAnswer(other.quality(), -1)

  def test_scaled_clip_rect(self) -> None:
    """What 'scaledClipRect' answers."""
    one, other = self.one, self.other
    #  QRect QImageReader::scaledClipRect() const
    self.assertAnswer(one.scaledClipRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.scaledClipRect(), QRect(0, 0, 0, 0))

  def test_background_color(self) -> None:
    """What 'backgroundColor' answers."""
    one, other = self.one, self.other
    #  QColor QImageReader::backgroundColor() const
    self.assertAnswer(one.backgroundColor(), QColor())
    self.assertAnswer(other.backgroundColor(), QColor())

  def test_auto_transform(self) -> None:
    """What 'autoTransform' answers."""
    one, other = self.one, self.other
    #  bool QImageReader::autoTransform() const
    self.assertAnswer(one.autoTransform(), False)
    self.assertAnswer(other.autoTransform(), False)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setFormat(const QByteArray &format)
    one.setFormat(QByteArray(b'Hello World'))
    self.assertAnswer(one.format(), QByteArray(b'Hello World'))
    other.setFormat(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.format(), QByteArray(b'abcdefgh'))

  def test_set_auto_detect_image_format(self) -> None:
    """What 'setAutoDetectImageFormat' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setAutoDetectImageFormat(bool enabled)
    one.setAutoDetectImageFormat(True)
    other.setAutoDetectImageFormat(False)
    self.assertAnswer(other.autoDetectImageFormat(), False)

  def test_set_decide_format_from_content(self) -> None:
    """What 'setDecideFormatFromContent' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setDecideFormatFromContent(bool ignored)
    one.setDecideFormatFromContent(True)
    self.assertAnswer(one.decideFormatFromContent(), True)
    other.setDecideFormatFromContent(False)

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_clip_rect(self) -> None:
    """What 'setClipRect' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setClipRect(const QRect &rect)
    one.setClipRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.clipRect(), QRect(2, 3, 40, 30))
    other.setClipRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.clipRect(), QRect(-5, 10, 25, 15))

  def test_set_scaled_size(self) -> None:
    """What 'setScaledSize' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setScaledSize(const QSize &size)
    one.setScaledSize(QSize(30, 20))
    self.assertAnswer(one.scaledSize(), QSize(30, 20))
    other.setScaledSize(QSize(7, 45))
    self.assertAnswer(other.scaledSize(), QSize(7, 45))

  def test_set_quality(self) -> None:
    """What 'setQuality' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setQuality(int quality)
    one.setQuality(2)
    self.assertAnswer(one.quality(), 2)
    other.setQuality(3)
    self.assertAnswer(other.quality(), 3)

  def test_set_scaled_clip_rect(self) -> None:
    """What 'setScaledClipRect' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setScaledClipRect(const QRect &rect)
    one.setScaledClipRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.scaledClipRect(), QRect(2, 3, 40, 30))
    other.setScaledClipRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.scaledClipRect(), QRect(-5, 10, 25, 15))

  def test_set_background_color(self) -> None:
    """What 'setBackgroundColor' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setBackgroundColor(const QColor &color)
    one.setBackgroundColor(QColor(12, 34, 56))
    other.setBackgroundColor(QColor(200, 100, 50, 128))

  def test_set_auto_transform(self) -> None:
    """What 'setAutoTransform' answers."""
    one, other = self.one, self.other
    #  void QImageReader::setAutoTransform(bool enabled)
    one.setAutoTransform(True)
    self.assertAnswer(one.autoTransform(), True)
    other.setAutoTransform(False)

  def test_made(self) -> None:
    """What a new QImageReader answers."""
    #  QImageReader::QImageReader()
    made = QImageReader()
    #  QImageReader::QImageReader(QIODevice *device, const QByteArray
    #      &format)
    device3 = QBuffer()
    made = QImageReader(device3, QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    device4 = QBuffer()
    made = QImageReader(device4, QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    device5 = QBuffer()
    made = QImageReader(device5)
    #  QImageReader::QImageReader(const QString &fileName, const QByteArray
    #      &format)
    made = QImageReader('Hello World', QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    self.assertAnswer(made.fileName(), 'Hello World')
    made = QImageReader('abcdefgh', QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QImageReader('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
