"""
TestQRhiTextureSubresourceUploadDescription asks each function of
QRhiTextureSubresourceUploadDescription what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QPoint, QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtGui import QRhiTextureSubresourceUploadDescription

from tests.charon_test import CharonTest


class TestQRhiTextureSubresourceUploadDescription(CharonTest):
  """The functions of QRhiTextureSubresourceUploadDescription."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiTextureSubresourceUploadDescription()
    self.other = QRhiTextureSubresourceUploadDescription()

  def test_image(self) -> None:
    """What 'image' answers."""
    one, other = self.one, self.other
    #  QImage QRhiTextureSubresourceUploadDescription::image() const
    self.assertAnswer(one.image(), QImage())
    self.assertAnswer(other.image(), QImage())

  def test_data(self) -> None:
    """What 'data' answers."""
    one, other = self.one, self.other
    #  QByteArray QRhiTextureSubresourceUploadDescription::data() const
    self.assertAnswer(one.data(), QByteArray(b''))
    self.assertAnswer(other.data(), QByteArray(b''))

  def test_data_stride(self) -> None:
    """What 'dataStride' answers."""
    one, other = self.one, self.other
    #  quint32 QRhiTextureSubresourceUploadDescription::dataStride() const
    self.assertAnswer(one.dataStride(), 0)
    self.assertAnswer(other.dataStride(), 0)

  def test_destination_top_left(self) -> None:
    """What 'destinationTopLeft' answers."""
    one, other = self.one, self.other
    #  QPoint QRhiTextureSubresourceUploadDescription::destinationTopLeft()
    #      const
    self.assertAnswer(one.destinationTopLeft(), QPoint(0, 0))
    self.assertAnswer(other.destinationTopLeft(), QPoint(0, 0))

  def test_source_size(self) -> None:
    """What 'sourceSize' answers."""
    one, other = self.one, self.other
    #  QSize QRhiTextureSubresourceUploadDescription::sourceSize() const
    self.assertAnswer(one.sourceSize(), QSize(-1, -1))
    self.assertAnswer(other.sourceSize(), QSize(-1, -1))

  def test_source_top_left(self) -> None:
    """What 'sourceTopLeft' answers."""
    one, other = self.one, self.other
    #  QPoint QRhiTextureSubresourceUploadDescription::sourceTopLeft() const
    self.assertAnswer(one.sourceTopLeft(), QPoint(0, 0))
    self.assertAnswer(other.sourceTopLeft(), QPoint(0, 0))

  def test_set_image(self) -> None:
    """What 'setImage' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureSubresourceUploadDescription::setImage(const QImage
    #      &image)
    one.setImage(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        one.image(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    other.setImage(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        other.image(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))

  def test_set_data(self) -> None:
    """What 'setData' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureSubresourceUploadDescription::setData(const QByteArray
    #      &data)
    one.setData(QByteArray(b'Hello World'))
    self.assertAnswer(one.data(), QByteArray(b'Hello World'))
    other.setData(QByteArray(b'abcdefgh'))
    self.assertAnswer(other.data(), QByteArray(b'abcdefgh'))

  def test_set_data_stride(self) -> None:
    """What 'setDataStride' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureSubresourceUploadDescription::setDataStride(quint32
    #      stride)
    one.setDataStride(2)
    self.assertAnswer(one.dataStride(), 2)
    other.setDataStride(3)
    self.assertAnswer(other.dataStride(), 3)

  def test_set_destination_top_left(self) -> None:
    """What 'setDestinationTopLeft' answers."""
    one, other = self.one, self.other
    #  void
    #      QRhiTextureSubresourceUploadDescription::setDestinationTopLeft(con
    #      st QPoint &p)
    one.setDestinationTopLeft(QPoint(3, -4))
    self.assertAnswer(one.destinationTopLeft(), QPoint(3, -4))
    other.setDestinationTopLeft(QPoint(-7, 5))
    self.assertAnswer(other.destinationTopLeft(), QPoint(-7, 5))

  def test_set_source_size(self) -> None:
    """What 'setSourceSize' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureSubresourceUploadDescription::setSourceSize(const
    #      QSize &size)
    one.setSourceSize(QSize(30, 20))
    self.assertAnswer(one.sourceSize(), QSize(30, 20))
    other.setSourceSize(QSize(7, 45))
    self.assertAnswer(other.sourceSize(), QSize(7, 45))

  def test_set_source_top_left(self) -> None:
    """What 'setSourceTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureSubresourceUploadDescription::setSourceTopLeft(const
    #      QPoint &p)
    one.setSourceTopLeft(QPoint(3, -4))
    self.assertAnswer(one.sourceTopLeft(), QPoint(3, -4))
    other.setSourceTopLeft(QPoint(-7, 5))
    self.assertAnswer(other.sourceTopLeft(), QPoint(-7, 5))

  def test_made(self) -> None:
    """What a new QRhiTextureSubresourceUploadDescription answers."""
    one, other = self.one, self.other
    #  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadD
    #      escription()
    made = QRhiTextureSubresourceUploadDescription()
    #  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadD
    #      escription(const QImage &image)
    made = QRhiTextureSubresourceUploadDescription(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.assertAnswer(
        made.image(),
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    made = QRhiTextureSubresourceUploadDescription(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(
        made.image(),
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    #  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadD
    #      escription(const QByteArray &data)
    made = QRhiTextureSubresourceUploadDescription(
        QByteArray(b'Hello World'))
    self.assertAnswer(made.data(), QByteArray(b'Hello World'))
    made = QRhiTextureSubresourceUploadDescription(QByteArray(b'abcdefgh'))
    self.assertAnswer(made.data(), QByteArray(b'abcdefgh'))
    #  QRhiTextureSubresourceUploadDescription::QRhiTextureSubresourceUploadD
    #      escription(const QRhiTextureSubresourceUploadDescription &other)
    made = QRhiTextureSubresourceUploadDescription(other)
    made = QRhiTextureSubresourceUploadDescription(one)
