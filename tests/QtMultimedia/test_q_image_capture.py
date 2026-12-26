"""
TestQImageCapture asks each function of QImageCapture what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QObject, QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtMultimedia import QImageCapture, QMediaMetaData

from tests.charon_test import CharonTest


class TestQImageCapture(CharonTest):
  """The functions of QImageCapture."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QImageCapture()
    self.other = QImageCapture()

  def test_file_format(self) -> None:
    """What 'fileFormat' answers."""
    one, other = self.one, self.other
    #  FileFormat QImageCapture::fileFormat() const
    self.assertAnswer(
        one.fileFormat(), QImageCapture.FileFormat.UnspecifiedFormat)
    self.assertAnswer(
        other.fileFormat(), QImageCapture.FileFormat.UnspecifiedFormat)

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  QSize QImageCapture::resolution() const
    self.assertAnswer(one.resolution(), QSize(-1, -1))
    self.assertAnswer(other.resolution(), QSize(-1, -1))

  def test_quality(self) -> None:
    """What 'quality' answers."""
    one, other = self.one, self.other
    #  Quality QImageCapture::quality() const
    self.assertAnswer(one.quality(), QImageCapture.Quality.NormalQuality)
    self.assertAnswer(other.quality(), QImageCapture.Quality.NormalQuality)

  def test_meta_data(self) -> None:
    """What 'metaData' answers."""
    one, other = self.one, self.other
    #  QMediaMetaData QImageCapture::metaData() const
    given = one.metaData()
    self.assertIs(type(given), QMediaMetaData)
    given = other.metaData()
    self.assertIs(type(given), QMediaMetaData)

  def test_set_file_format(self) -> None:
    """What 'setFileFormat' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::setFileFormat(FileFormat format)
    one.setFileFormat(QImageCapture.FileFormat.JPEG)
    self.assertAnswer(one.fileFormat(), QImageCapture.FileFormat.JPEG)
    other.setFileFormat(QImageCapture.FileFormat.Tiff)
    self.assertAnswer(other.fileFormat(), QImageCapture.FileFormat.Tiff)

  def test_set_resolution(self) -> None:
    """What 'setResolution' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::setResolution(const QSize &a0)
    one.setResolution(QSize(30, 20))
    self.assertAnswer(one.resolution(), QSize(30, 20))
    other.setResolution(QSize(7, 45))
    self.assertAnswer(other.resolution(), QSize(7, 45))
    #  void QImageCapture::setResolution(int width, int height)
    one.setResolution(2, 3)
    self.assertAnswer(one.resolution(), QSize(2, 3))
    other.setResolution(3, 5)
    self.assertAnswer(other.resolution(), QSize(3, 5))

  def test_set_quality(self) -> None:
    """What 'setQuality' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::setQuality(Quality quality)
    one.setQuality(QImageCapture.Quality.LowQuality)
    self.assertAnswer(one.quality(), QImageCapture.Quality.LowQuality)
    other.setQuality(QImageCapture.Quality.VeryHighQuality)
    self.assertAnswer(other.quality(), QImageCapture.Quality.VeryHighQuality)

  def test_set_meta_data(self) -> None:
    """What 'setMetaData' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::setMetaData(const QMediaMetaData &metaData)
    one.setMetaData(QMediaMetaData())
    other.setMetaData(QMediaMetaData())

  def test_made(self) -> None:
    """What a new QImageCapture answers."""
    #  QImageCapture::QImageCapture(QObject *parent)
    parent = QObject()
    made = QImageCapture(parent)
    parent2 = QObject()
    made = QImageCapture(parent2)
    made = QImageCapture()

  def test_error_changed(self) -> None:
    """What 'errorChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::errorChanged()
    self.assertEmits(one.errorChanged, (), ())
    self.assertEmits(other.errorChanged, (), ())

  def test_error_occurred(self) -> None:
    """What 'errorOccurred' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::errorOccurred(int id, QImageCapture::Error error,
    #      const QString &errorString)
    self.assertEmits(
        one.errorOccurred,
        (2, QImageCapture.Error.NotReadyError, 'Hello World'),
        (2, QImageCapture.Error.NotReadyError, 'Hello World'))
    self.assertEmits(
        other.errorOccurred,
        (3, QImageCapture.Error.FormatError, 'abcdefgh'),
        (3, QImageCapture.Error.FormatError, 'abcdefgh'))

  def test_ready_for_capture_changed(self) -> None:
    """What 'readyForCaptureChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::readyForCaptureChanged(bool ready)
    self.assertEmits(one.readyForCaptureChanged, (True,), (True,))
    self.assertEmits(other.readyForCaptureChanged, (False,), (False,))

  def test_meta_data_changed(self) -> None:
    """What 'metaDataChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::metaDataChanged()
    self.assertEmits(one.metaDataChanged, (), ())
    self.assertEmits(other.metaDataChanged, (), ())

  def test_file_format_changed(self) -> None:
    """What 'fileFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::fileFormatChanged()
    self.assertEmits(one.fileFormatChanged, (), ())
    self.assertEmits(other.fileFormatChanged, (), ())

  def test_quality_changed(self) -> None:
    """What 'qualityChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::qualityChanged()
    self.assertEmits(one.qualityChanged, (), ())
    self.assertEmits(other.qualityChanged, (), ())

  def test_resolution_changed(self) -> None:
    """What 'resolutionChanged' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::resolutionChanged()
    self.assertEmits(one.resolutionChanged, (), ())
    self.assertEmits(other.resolutionChanged, (), ())

  def test_image_exposed(self) -> None:
    """What 'imageExposed' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::imageExposed(int id)
    self.assertEmits(one.imageExposed, (2,), (2,))
    self.assertEmits(other.imageExposed, (3,), (3,))

  def test_image_captured(self) -> None:
    """What 'imageCaptured' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::imageCaptured(int id, const QImage &preview)
    self.assertEmits(
        one.imageCaptured,
        (
            2,
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        (
            2,
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))))
    self.assertEmits(
        other.imageCaptured,
        (
            3,
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))),
        (
            3,
            QImage.fromData(
                QByteArray(
                    b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 '))))

  def test_image_saved(self) -> None:
    """What 'imageSaved' answers."""
    one, other = self.one, self.other
    #  void QImageCapture::imageSaved(int id, const QString &fileName)
    self.assertEmits(one.imageSaved, (2, 'Hello World'), (2, 'Hello World'))
    self.assertEmits(other.imageSaved, (3, 'abcdefgh'), (3, 'abcdefgh'))
