"""
TestQVideoFrame asks each function of QVideoFrame what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize
from cutienator.QtGui import QGuiApplication, QImage
from cutienator.QtMultimedia import QVideoFrame, QVideoFrameFormat, QtVideo

from tests.charon_test import CharonTest


class TestQVideoFrame(CharonTest):
  """The functions of QVideoFrame."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVideoFrame(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    self.other = QVideoFrame()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_pixel_format(self) -> None:
    """What 'pixelFormat' answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat::PixelFormat QVideoFrame::pixelFormat() const
    self.assertAnswer(
        one.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_BGRX8888)
    self.assertAnswer(
        other.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)

  def test_surface_format(self) -> None:
    """What 'surfaceFormat' answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat QVideoFrame::surfaceFormat() const
    given = one.surfaceFormat()
    self.assertIs(type(given), QVideoFrameFormat)
    self.assertAnswer(given.isValid(), True)
    self.assertAnswer(
        given.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_BGRX8888)
    self.assertAnswer(given.frameSize(), QSize(3, 2))
    self.assertAnswer(given.frameWidth(), 3)
    self.assertAnswer(given.frameHeight(), 2)
    self.assertAnswer(given.planeCount(), 1)
    self.assertAnswer(given.viewport(), QRect(0, 0, 3, 2))
    self.assertAnswer(
        given.fragmentShaderFileName(),
        ':/qt-project.org/multimedia/shaders/rgba.frag.qsb')
    given = other.surfaceFormat()
    self.assertIs(type(given), QVideoFrameFormat)

  def test_handle_type(self) -> None:
    """What 'handleType' answers."""
    one, other = self.one, self.other
    #  QVideoFrame::HandleType QVideoFrame::handleType() const
    self.assertAnswer(one.handleType(), QVideoFrame.HandleType.NoHandle)
    self.assertAnswer(other.handleType(), QVideoFrame.HandleType.NoHandle)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  QSize QVideoFrame::size() const
    self.assertAnswer(one.size(), QSize(3, 2))
    self.assertAnswer(other.size(), QSize(-1, -1))

  def test_width(self) -> None:
    """What 'width' answers."""
    one, other = self.one, self.other
    #  int QVideoFrame::width() const
    self.assertAnswer(one.width(), 3)
    self.assertAnswer(other.width(), -1)

  def test_height(self) -> None:
    """What 'height' answers."""
    one, other = self.one, self.other
    #  int QVideoFrame::height() const
    self.assertAnswer(one.height(), 2)
    self.assertAnswer(other.height(), -1)

  def test_is_mapped(self) -> None:
    """What 'isMapped' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::isMapped() const
    self.assertAnswer(one.isMapped(), False)
    self.assertAnswer(other.isMapped(), False)

  def test_is_readable(self) -> None:
    """What 'isReadable' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::isReadable() const
    self.assertAnswer(one.isReadable(), False)
    self.assertAnswer(other.isReadable(), False)

  def test_is_writable(self) -> None:
    """What 'isWritable' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::isWritable() const
    self.assertAnswer(one.isWritable(), False)
    self.assertAnswer(other.isWritable(), False)

  def test_map_mode(self) -> None:
    """What 'mapMode' answers."""
    one, other = self.one, self.other
    #  QVideoFrame::MapMode QVideoFrame::mapMode() const
    self.assertAnswer(one.mapMode(), QVideoFrame.MapMode.NotMapped)
    self.assertAnswer(other.mapMode(), QVideoFrame.MapMode.NotMapped)

  def test_bytes_per_line(self) -> None:
    """What 'bytesPerLine' answers."""
    one, other = self.one, self.other
    #  int QVideoFrame::bytesPerLine(int plane) const
    self.assertAnswer(one.bytesPerLine(2), 0)
    self.assertAnswer(other.bytesPerLine(3), 0)

  def test_mapped_bytes(self) -> None:
    """What 'mappedBytes' answers."""
    one, other = self.one, self.other
    #  int QVideoFrame::mappedBytes(int plane) const
    self.assertAnswer(one.mappedBytes(2), 0)
    self.assertAnswer(other.mappedBytes(3), 0)

  def test_plane_count(self) -> None:
    """What 'planeCount' answers."""
    one, other = self.one, self.other
    #  int QVideoFrame::planeCount() const
    self.assertAnswer(one.planeCount(), 1)
    self.assertAnswer(other.planeCount(), 0)

  def test_start_time(self) -> None:
    """What 'startTime' answers."""
    one, other = self.one, self.other
    #  qint64 QVideoFrame::startTime() const
    self.assertAnswer(one.startTime(), -1)
    self.assertAnswer(other.startTime(), -1)

  def test_end_time(self) -> None:
    """What 'endTime' answers."""
    one, other = self.one, self.other
    #  qint64 QVideoFrame::endTime() const
    self.assertAnswer(one.endTime(), -1)
    self.assertAnswer(other.endTime(), -1)

  def test_rotation_angle(self) -> None:
    """What 'rotationAngle' answers."""
    one, other = self.one, self.other
    #  RotationAngle QVideoFrame::rotationAngle() const
    self.assertAnswer(
        one.rotationAngle(), QVideoFrame.RotationAngle.Rotation0)
    self.assertAnswer(
        other.rotationAngle(), QVideoFrame.RotationAngle.Rotation0)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QtVideo::Rotation QVideoFrame::rotation() const
    self.assertAnswer(one.rotation(), QtVideo.Rotation.NULL)
    self.assertAnswer(other.rotation(), QtVideo.Rotation.NULL)

  def test_mirrored(self) -> None:
    """What 'mirrored' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::mirrored() const
    self.assertAnswer(one.mirrored(), False)
    self.assertAnswer(other.mirrored(), False)

  def test_stream_frame_rate(self) -> None:
    """What 'streamFrameRate' answers."""
    one, other = self.one, self.other
    #  qreal QVideoFrame::streamFrameRate() const
    self.assertAnswer(one.streamFrameRate(), 0.0)
    self.assertAnswer(other.streamFrameRate(), 0.0)

  def test_subtitle_text(self) -> None:
    """What 'subtitleText' answers."""
    one, other = self.one, self.other
    #  QString QVideoFrame::subtitleText() const
    self.assertAnswer(one.subtitleText(), '')
    self.assertAnswer(other.subtitleText(), '')

  def test_video_buffer(self) -> None:
    """What 'videoBuffer' answers."""
    one, other = self.one, self.other
    #  QAbstractVideoBuffer *QVideoFrame::videoBuffer() const
    self.assertIsNotNone(one.videoBuffer())
    self.assertIsNone(other.videoBuffer())

  def test_set_start_time(self) -> None:
    """What 'setStartTime' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setStartTime(qint64 time)
    one.setStartTime(2)
    self.assertAnswer(one.startTime(), 2)
    other.setStartTime(3)

  def test_set_end_time(self) -> None:
    """What 'setEndTime' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setEndTime(qint64 time)
    one.setEndTime(2)
    self.assertAnswer(one.endTime(), 2)
    other.setEndTime(3)

  def test_set_rotation_angle(self) -> None:
    """What 'setRotationAngle' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setRotationAngle(RotationAngle angle)
    one.setRotationAngle(QVideoFrame.RotationAngle.Rotation90)
    self.assertAnswer(
        one.rotationAngle(), QVideoFrame.RotationAngle.Rotation90)
    self.assertAnswer(one.rotation(), QtVideo.Rotation.Clockwise90)
    other.setRotationAngle(QVideoFrame.RotationAngle.Rotation270)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setRotation(QtVideo::Rotation angle)
    one.setRotation(QtVideo.Rotation.Clockwise90)
    self.assertAnswer(
        one.rotationAngle(), QVideoFrame.RotationAngle.Rotation90)
    self.assertAnswer(one.rotation(), QtVideo.Rotation.Clockwise90)
    other.setRotation(QtVideo.Rotation.Clockwise270)

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setMirrored(bool a0)
    one.setMirrored(True)
    self.assertAnswer(one.mirrored(), True)
    other.setMirrored(False)

  def test_set_stream_frame_rate(self) -> None:
    """What 'setStreamFrameRate' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setStreamFrameRate(qreal rate)
    one.setStreamFrameRate(1.5)
    self.assertAnswer(one.streamFrameRate(), 1.5)
    other.setStreamFrameRate(0.25)

  def test_set_subtitle_text(self) -> None:
    """What 'setSubtitleText' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::setSubtitleText(const QString &text)
    one.setSubtitleText('Hello World')
    self.assertAnswer(one.subtitleText(), 'Hello World')
    other.setSubtitleText('abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::operator==(const QVideoFrame &other) const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QVideoFrame(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::operator!=(const QVideoFrame &other) const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QVideoFrame(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        True)

  def test_made(self) -> None:
    """What a new QVideoFrame answers."""
    one, other = self.one, self.other
    #  QVideoFrame::QVideoFrame()
    made = QVideoFrame()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(made.size(), QSize(-1, -1))
    self.assertAnswer(made.width(), -1)
    self.assertAnswer(made.height(), -1)
    self.assertAnswer(made.planeCount(), 0)
    #  QVideoFrame::QVideoFrame(const QVideoFrameFormat &format)
    made = QVideoFrame(
        QVideoFrameFormat(
            QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888))
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_ARGB8888)
    self.assertAnswer(made.size(), QSize(30, 20))
    self.assertAnswer(made.width(), 30)
    self.assertAnswer(made.height(), 20)
    made = QVideoFrame(QVideoFrameFormat())
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(made.size(), QSize(-1, -1))
    self.assertAnswer(made.width(), -1)
    self.assertAnswer(made.height(), -1)
    self.assertAnswer(made.planeCount(), 0)
    #  QVideoFrame::QVideoFrame(const QImage &image)
    made = QVideoFrame(
        QImage.fromData(
            QByteArray(
                b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 100 50 '
                b'9 8 7 ')))
    made = QVideoFrame(
        QImage.fromData(
            QByteArray(b'P3 2 2 255 1 2 3 40 50 60 255 255 255 0 0 0 ')))
    self.assertAnswer(made.size(), QSize(2, 2))
    self.assertAnswer(made.width(), 2)
    #  QVideoFrame::QVideoFrame(const QVideoFrame &other)
    made = QVideoFrame(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(made.size(), QSize(-1, -1))
    self.assertAnswer(made.width(), -1)
    self.assertAnswer(made.height(), -1)
    self.assertAnswer(made.planeCount(), 0)
    made = QVideoFrame(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::swap(QVideoFrame &other)
    one.swap(other)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(
        one.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(one.size(), QSize(-1, -1))
    self.assertAnswer(one.width(), -1)
    self.assertAnswer(one.height(), -1)
    self.assertAnswer(one.planeCount(), 0)
    other.swap(one)

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrame::map(QVideoFrame::MapMode mode)
    self.assertAnswer(one.map(QVideoFrame.MapMode.ReadOnly), True)
    self.assertAnswer(one.isMapped(), True)
    self.assertAnswer(one.isReadable(), True)
    self.assertAnswer(one.mapMode(), QVideoFrame.MapMode.ReadOnly)
    self.assertAnswer(other.map(QVideoFrame.MapMode.ReadWrite), False)
    self.assertAnswer(one.map(QVideoFrame.MapMode.WriteOnly), False)
    self.assertAnswer(other.map(QVideoFrame.MapMode.ReadOnly), False)

  def test_unmap(self) -> None:
    """What 'unmap' answers."""
    one, other = self.one, self.other
    #  void QVideoFrame::unmap()
    one.unmap()
    other.unmap()
