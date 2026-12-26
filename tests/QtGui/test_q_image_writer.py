"""
TestQImageWriter asks each function of QImageWriter what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray
from cutienator.QtGui import QGuiApplication, QImageIOHandler, QImageWriter

from tests.charon_test import CharonTest


class TestQImageWriter(CharonTest):
  """The functions of QImageWriter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QImageWriter()
    self.other = QImageWriter()

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QByteArray QImageWriter::format() const
    self.assertAnswer(one.format(), QByteArray(b''))
    self.assertAnswer(other.format(), QByteArray(b''))

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QIODevice *QImageWriter::device() const
    self.assertIsNone(one.device())
    self.assertIsNone(other.device())

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QImageWriter::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_quality(self) -> None:
    """What 'quality' answers."""
    one, other = self.one, self.other
    #  int QImageWriter::quality() const
    self.assertAnswer(one.quality(), -1)
    self.assertAnswer(other.quality(), -1)

  def test_compression(self) -> None:
    """What 'compression' answers."""
    one, other = self.one, self.other
    #  int QImageWriter::compression() const
    self.assertAnswer(one.compression(), -1)
    self.assertAnswer(other.compression(), -1)

  def test_sub_type(self) -> None:
    """What 'subType' answers."""
    one, other = self.one, self.other
    #  QByteArray QImageWriter::subType() const
    self.assertAnswer(one.subType(), QByteArray(b''))
    self.assertAnswer(other.subType(), QByteArray(b''))

  def test_optimized_write(self) -> None:
    """What 'optimizedWrite' answers."""
    one, other = self.one, self.other
    #  bool QImageWriter::optimizedWrite() const
    self.assertAnswer(one.optimizedWrite(), False)
    self.assertAnswer(other.optimizedWrite(), False)

  def test_progressive_scan_write(self) -> None:
    """What 'progressiveScanWrite' answers."""
    one, other = self.one, self.other
    #  bool QImageWriter::progressiveScanWrite() const
    self.assertAnswer(one.progressiveScanWrite(), False)
    self.assertAnswer(other.progressiveScanWrite(), False)

  def test_transformation(self) -> None:
    """What 'transformation' answers."""
    one, other = self.one, self.other
    #  QImageIOHandler::Transformations QImageWriter::transformation() const
    self.assertAnswer(
        one.transformation(),
        QImageIOHandler.Transformations.TransformationNone)
    self.assertAnswer(
        other.transformation(),
        QImageIOHandler.Transformations.TransformationNone)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setFormat(const QByteArray &format)
    one.setFormat(QByteArray(b'Hello World'))
    self.assertAnswer(one.format(), QByteArray(b'Hello World'))
    other.setFormat(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.format(), QByteArray(b'abcdefgh'))

  def test_set_device(self) -> None:
    """What 'setDevice' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setDevice(QIODevice *device)
    device = QBuffer()
    one.setDevice(device)
    device2 = QBuffer()
    other.setDevice(device2)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setFileName(const QString &fileName)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_quality(self) -> None:
    """What 'setQuality' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setQuality(int quality)
    one.setQuality(2)
    self.assertAnswer(one.quality(), 2)
    other.setQuality(3)
    self.assertAnswer(other.quality(), 3)

  def test_set_compression(self) -> None:
    """What 'setCompression' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setCompression(int compression)
    one.setCompression(2)
    self.assertAnswer(one.compression(), 2)
    other.setCompression(3)
    self.assertAnswer(other.compression(), 3)

  def test_set_sub_type(self) -> None:
    """What 'setSubType' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setSubType(const QByteArray &type)
    one.setSubType(QByteArray(b'Hello World'))
    self.assertAnswer(one.subType(), QByteArray(b'Hello World'))
    other.setSubType(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.subType(), QByteArray(b'abcdefgh'))

  def test_set_optimized_write(self) -> None:
    """What 'setOptimizedWrite' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setOptimizedWrite(bool optimize)
    one.setOptimizedWrite(True)
    self.assertAnswer(one.optimizedWrite(), True)
    other.setOptimizedWrite(False)

  def test_set_progressive_scan_write(self) -> None:
    """What 'setProgressiveScanWrite' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setProgressiveScanWrite(bool progressive)
    one.setProgressiveScanWrite(True)
    self.assertAnswer(one.progressiveScanWrite(), True)
    other.setProgressiveScanWrite(False)

  def test_set_transformation(self) -> None:
    """What 'setTransformation' answers."""
    one, other = self.one, self.other
    #  void QImageWriter::setTransformation(QImageIOHandler::Transformations
    #      orientation)
    one.setTransformation(
        QImageIOHandler.Transformations.TransformationMirror)
    self.assertAnswer(
        one.transformation(),
        QImageIOHandler.Transformations.TransformationMirror)
    other.setTransformation(
        QImageIOHandler.Transformations.TransformationRotate270)
    self.assertAnswer(
        other.transformation(),
        QImageIOHandler.Transformations.TransformationRotate270)

  def test_made(self) -> None:
    """What a new QImageWriter answers."""
    #  QImageWriter::QImageWriter()
    made = QImageWriter()
    #  QImageWriter::QImageWriter(QIODevice *device, const QByteArray
    #      &format)
    device3 = QBuffer()
    made = QImageWriter(device3, QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    device4 = QBuffer()
    made = QImageWriter(device4, QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    #  QImageWriter::QImageWriter(const QString &fileName, const QByteArray
    #      &format)
    made = QImageWriter('Hello World', QByteArray(b'Hello World'))
    self.assertAnswer(made.format(), QByteArray(b'Hello World'))
    self.assertAnswer(made.fileName(), 'Hello World')
    made = QImageWriter('abcdefgh', QByteArray(b'abcdefgh'))
    self.assertAnswer(made.format(), QByteArray(b'abcdefgh'))
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QImageWriter('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
