"""
TestQRhiTextureCopyDescription asks each function of
QRhiTextureCopyDescription what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QPoint, QSize
from cutienator.QtGui import QGuiApplication, QRhiTextureCopyDescription

from tests.charon_test import CharonTest


class TestQRhiTextureCopyDescription(CharonTest):
  """The functions of QRhiTextureCopyDescription."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiTextureCopyDescription()
    self.other = QRhiTextureCopyDescription()

  def test_pixel_size(self) -> None:
    """What 'pixelSize' answers."""
    one, other = self.one, self.other
    #  QSize QRhiTextureCopyDescription::pixelSize() const
    self.assertAnswer(one.pixelSize(), QSize(-1, -1))
    self.assertAnswer(other.pixelSize(), QSize(-1, -1))

  def test_source_layer(self) -> None:
    """What 'sourceLayer' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureCopyDescription::sourceLayer() const
    self.assertAnswer(one.sourceLayer(), 0)
    self.assertAnswer(other.sourceLayer(), 0)

  def test_source_level(self) -> None:
    """What 'sourceLevel' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureCopyDescription::sourceLevel() const
    self.assertAnswer(one.sourceLevel(), 0)
    self.assertAnswer(other.sourceLevel(), 0)

  def test_source_top_left(self) -> None:
    """What 'sourceTopLeft' answers."""
    one, other = self.one, self.other
    #  QPoint QRhiTextureCopyDescription::sourceTopLeft() const
    self.assertAnswer(one.sourceTopLeft(), QPoint(0, 0))
    self.assertAnswer(other.sourceTopLeft(), QPoint(0, 0))

  def test_destination_layer(self) -> None:
    """What 'destinationLayer' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureCopyDescription::destinationLayer() const
    self.assertAnswer(one.destinationLayer(), 0)
    self.assertAnswer(other.destinationLayer(), 0)

  def test_destination_level(self) -> None:
    """What 'destinationLevel' answers."""
    one, other = self.one, self.other
    #  int QRhiTextureCopyDescription::destinationLevel() const
    self.assertAnswer(one.destinationLevel(), 0)
    self.assertAnswer(other.destinationLevel(), 0)

  def test_destination_top_left(self) -> None:
    """What 'destinationTopLeft' answers."""
    one, other = self.one, self.other
    #  QPoint QRhiTextureCopyDescription::destinationTopLeft() const
    self.assertAnswer(one.destinationTopLeft(), QPoint(0, 0))
    self.assertAnswer(other.destinationTopLeft(), QPoint(0, 0))

  def test_set_pixel_size(self) -> None:
    """What 'setPixelSize' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setPixelSize(const QSize &sz)
    one.setPixelSize(QSize(30, 20))
    self.assertAnswer(one.pixelSize(), QSize(30, 20))
    other.setPixelSize(QSize(7, 45))
    self.assertAnswer(other.pixelSize(), QSize(7, 45))

  def test_set_source_layer(self) -> None:
    """What 'setSourceLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setSourceLayer(int layer)
    one.setSourceLayer(2)
    self.assertAnswer(one.sourceLayer(), 2)
    other.setSourceLayer(3)
    self.assertAnswer(other.sourceLayer(), 3)

  def test_set_source_level(self) -> None:
    """What 'setSourceLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setSourceLevel(int level)
    one.setSourceLevel(2)
    self.assertAnswer(one.sourceLevel(), 2)
    other.setSourceLevel(3)
    self.assertAnswer(other.sourceLevel(), 3)

  def test_set_source_top_left(self) -> None:
    """What 'setSourceTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setSourceTopLeft(const QPoint &p)
    one.setSourceTopLeft(QPoint(3, -4))
    self.assertAnswer(one.sourceTopLeft(), QPoint(3, -4))
    other.setSourceTopLeft(QPoint(-7, 5))
    self.assertAnswer(other.sourceTopLeft(), QPoint(-7, 5))

  def test_set_destination_layer(self) -> None:
    """What 'setDestinationLayer' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setDestinationLayer(int layer)
    one.setDestinationLayer(2)
    self.assertAnswer(one.destinationLayer(), 2)
    other.setDestinationLayer(3)
    self.assertAnswer(other.destinationLayer(), 3)

  def test_set_destination_level(self) -> None:
    """What 'setDestinationLevel' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setDestinationLevel(int level)
    one.setDestinationLevel(2)
    self.assertAnswer(one.destinationLevel(), 2)
    other.setDestinationLevel(3)
    self.assertAnswer(other.destinationLevel(), 3)

  def test_set_destination_top_left(self) -> None:
    """What 'setDestinationTopLeft' answers."""
    one, other = self.one, self.other
    #  void QRhiTextureCopyDescription::setDestinationTopLeft(const QPoint
    #      &p)
    one.setDestinationTopLeft(QPoint(3, -4))
    self.assertAnswer(one.destinationTopLeft(), QPoint(3, -4))
    other.setDestinationTopLeft(QPoint(-7, 5))
    self.assertAnswer(other.destinationTopLeft(), QPoint(-7, 5))

  def test_made(self) -> None:
    """What a new QRhiTextureCopyDescription answers."""
    one, other = self.one, self.other
    #  QRhiTextureCopyDescription::QRhiTextureCopyDescription()
    made = QRhiTextureCopyDescription()
    #  QRhiTextureCopyDescription::QRhiTextureCopyDescription(const
    #      QRhiTextureCopyDescription &other)
    made = QRhiTextureCopyDescription(other)
    made = QRhiTextureCopyDescription(one)
