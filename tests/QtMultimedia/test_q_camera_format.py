"""
TestQCameraFormat asks each function of QCameraFormat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QCameraFormat, QVideoFrameFormat

from tests.charon_test import CharonTest


class TestQCameraFormat(CharonTest):
  """The functions of QCameraFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCameraFormat()
    self.other = QCameraFormat()

  def test_pixel_format(self) -> None:
    """What 'pixelFormat' answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat::PixelFormat QCameraFormat::pixelFormat() const
    self.assertAnswer(
        one.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(
        other.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)

  def test_resolution(self) -> None:
    """What 'resolution' answers."""
    one, other = self.one, self.other
    #  QSize QCameraFormat::resolution() const
    self.assertAnswer(one.resolution(), QSize(-1, -1))
    self.assertAnswer(other.resolution(), QSize(-1, -1))

  def test_min_frame_rate(self) -> None:
    """What 'minFrameRate' answers."""
    one, other = self.one, self.other
    #  float QCameraFormat::minFrameRate() const
    self.assertAnswer(one.minFrameRate(), 0.0)
    self.assertAnswer(other.minFrameRate(), 0.0)

  def test_max_frame_rate(self) -> None:
    """What 'maxFrameRate' answers."""
    one, other = self.one, self.other
    #  float QCameraFormat::maxFrameRate() const
    self.assertAnswer(one.maxFrameRate(), 0.0)
    self.assertAnswer(other.maxFrameRate(), 0.0)

  def test_is_null(self) -> None:
    """What 'isNull' answers."""
    one, other = self.one, self.other
    #  bool QCameraFormat::isNull() const
    self.assertAnswer(one.isNull(), True)
    self.assertAnswer(other.isNull(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QCameraFormat::operator==(const QCameraFormat &other) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QCameraFormat(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QCameraFormat::operator!=(const QCameraFormat &other) const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QCameraFormat(), False)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug a0, const QCameraFormat &a1)
    self.assertAnswer(self.debugged(one), ' "QCameraFormat(null)"  ')
    self.assertAnswer(self.debugged(other), ' "QCameraFormat(null)"  ')

  def test_made(self) -> None:
    """What a new QCameraFormat answers."""
    one, other = self.one, self.other
    #  QCameraFormat::QCameraFormat()
    made = QCameraFormat()
    #  QCameraFormat::QCameraFormat(const QCameraFormat &other)
    made = QCameraFormat(other)
    made = QCameraFormat(one)
