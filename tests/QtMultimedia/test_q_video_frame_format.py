"""
TestQVideoFrameFormat asks each function of QVideoFrameFormat what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray, QRect, QSize
from cutienator.QtGui import QGuiApplication, QImage, QMatrix4x4
from cutienator.QtMultimedia import QVideoFrame, QVideoFrameFormat, QtVideo

from tests.charon_test import CharonTest


class TestQVideoFrameFormat(CharonTest):
  """The functions of QVideoFrameFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVideoFrameFormat(
        QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888)
    self.other = QVideoFrameFormat()

  def test_pixel_format_from_image_format(self) -> None:
    """What 'pixelFormatFromImageFormat' answers."""
    #  PixelFormat
    #      QVideoFrameFormat::pixelFormatFromImageFormat(QImage::Format
    #      format)
    self.assertAnswer(
        QVideoFrameFormat.pixelFormatFromImageFormat(
            QImage.Format.Format_Mono),
        QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(
        QVideoFrameFormat.pixelFormatFromImageFormat(
            QImage.Format.Format_CMYK8888),
        QVideoFrameFormat.PixelFormat.Format_Invalid)

  def test_image_format_from_pixel_format(self) -> None:
    """What 'imageFormatFromPixelFormat' answers."""
    #  QImage::Format
    #      QVideoFrameFormat::imageFormatFromPixelFormat(PixelFormat format)
    self.assertAnswer(
        QVideoFrameFormat.imageFormatFromPixelFormat(
            QVideoFrameFormat.PixelFormat.Format_ARGB8888),
        QImage.Format.Format_Invalid)
    self.assertAnswer(
        QVideoFrameFormat.imageFormatFromPixelFormat(
            QVideoFrameFormat.PixelFormat.Format_YUV420P10),
        QImage.Format.Format_Invalid)

  def test_pixel_format_to_string(self) -> None:
    """What 'pixelFormatToString' answers."""
    #  QString
    #      QVideoFrameFormat::pixelFormatToString(QVideoFrameFormat::PixelFor
    #      mat pixelFormat)
    self.assertAnswer(
        QVideoFrameFormat.pixelFormatToString(
            QVideoFrameFormat.PixelFormat.Format_ARGB8888),
        'ARGB8888')
    self.assertAnswer(
        QVideoFrameFormat.pixelFormatToString(
            QVideoFrameFormat.PixelFormat.Format_YUV420P10),
        'YUV420P10')

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrameFormat::isValid() const
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(other.isValid(), False)

  def test_pixel_format(self) -> None:
    """What 'pixelFormat' answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat::PixelFormat QVideoFrameFormat::pixelFormat() const
    self.assertAnswer(
        one.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_ARGB8888)
    self.assertAnswer(
        other.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)

  def test_frame_size(self) -> None:
    """What 'frameSize' answers."""
    one, other = self.one, self.other
    #  QSize QVideoFrameFormat::frameSize() const
    self.assertAnswer(one.frameSize(), QSize(30, 20))
    self.assertAnswer(other.frameSize(), QSize(-1, -1))

  def test_frame_width(self) -> None:
    """What 'frameWidth' answers."""
    one, other = self.one, self.other
    #  int QVideoFrameFormat::frameWidth() const
    self.assertAnswer(one.frameWidth(), 30)
    self.assertAnswer(other.frameWidth(), -1)

  def test_frame_height(self) -> None:
    """What 'frameHeight' answers."""
    one, other = self.one, self.other
    #  int QVideoFrameFormat::frameHeight() const
    self.assertAnswer(one.frameHeight(), 20)
    self.assertAnswer(other.frameHeight(), -1)

  def test_plane_count(self) -> None:
    """What 'planeCount' answers."""
    one, other = self.one, self.other
    #  int QVideoFrameFormat::planeCount() const
    self.assertAnswer(one.planeCount(), 1)
    self.assertAnswer(other.planeCount(), 0)

  def test_viewport(self) -> None:
    """What 'viewport' answers."""
    one, other = self.one, self.other
    #  QRect QVideoFrameFormat::viewport() const
    self.assertAnswer(one.viewport(), QRect(0, 0, 30, 20))
    self.assertAnswer(other.viewport(), QRect(0, 0, 0, 0))

  def test_scan_line_direction(self) -> None:
    """What 'scanLineDirection' answers."""
    one, other = self.one, self.other
    #  Direction QVideoFrameFormat::scanLineDirection() const
    self.assertAnswer(
        one.scanLineDirection(), QVideoFrameFormat.Direction.TopToBottom)
    self.assertAnswer(
        other.scanLineDirection(), QVideoFrameFormat.Direction.TopToBottom)

  def test_frame_rate(self) -> None:
    """What 'frameRate' answers."""
    one, other = self.one, self.other
    #  qreal QVideoFrameFormat::frameRate() const
    self.assertAnswer(one.frameRate(), 0.0)
    self.assertAnswer(other.frameRate(), 0.0)

  def test_stream_frame_rate(self) -> None:
    """What 'streamFrameRate' answers."""
    one, other = self.one, self.other
    #  qreal QVideoFrameFormat::streamFrameRate() const
    self.assertAnswer(one.streamFrameRate(), 0.0)
    self.assertAnswer(other.streamFrameRate(), 0.0)

  def test_y_cb_cr_color_space(self) -> None:
    """What 'yCbCrColorSpace' answers."""
    one, other = self.one, self.other
    #  YCbCrColorSpace QVideoFrameFormat::yCbCrColorSpace() const
    self.assertAnswer(
        one.yCbCrColorSpace(),
        QVideoFrameFormat.YCbCrColorSpace.YCbCr_Undefined)
    self.assertAnswer(
        other.yCbCrColorSpace(),
        QVideoFrameFormat.YCbCrColorSpace.YCbCr_Undefined)

  def test_color_space(self) -> None:
    """What 'colorSpace' answers."""
    one, other = self.one, self.other
    #  ColorSpace QVideoFrameFormat::colorSpace() const
    self.assertAnswer(
        one.colorSpace(), QVideoFrameFormat.ColorSpace.ColorSpace_Undefined)
    self.assertAnswer(
        other.colorSpace(),
        QVideoFrameFormat.ColorSpace.ColorSpace_Undefined)

  def test_color_transfer(self) -> None:
    """What 'colorTransfer' answers."""
    one, other = self.one, self.other
    #  ColorTransfer QVideoFrameFormat::colorTransfer() const
    self.assertAnswer(
        one.colorTransfer(),
        QVideoFrameFormat.ColorTransfer.ColorTransfer_Unknown)
    self.assertAnswer(
        other.colorTransfer(),
        QVideoFrameFormat.ColorTransfer.ColorTransfer_Unknown)

  def test_color_range(self) -> None:
    """What 'colorRange' answers."""
    one, other = self.one, self.other
    #  ColorRange QVideoFrameFormat::colorRange() const
    self.assertAnswer(
        one.colorRange(), QVideoFrameFormat.ColorRange.ColorRange_Unknown)
    self.assertAnswer(
        other.colorRange(), QVideoFrameFormat.ColorRange.ColorRange_Unknown)

  def test_is_mirrored(self) -> None:
    """What 'isMirrored' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrameFormat::isMirrored() const
    self.assertAnswer(one.isMirrored(), False)
    self.assertAnswer(other.isMirrored(), False)

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  QtVideo::Rotation QVideoFrameFormat::rotation() const
    self.assertAnswer(one.rotation(), QtVideo.Rotation.NULL)
    self.assertAnswer(other.rotation(), QtVideo.Rotation.NULL)

  def test_vertex_shader_file_name(self) -> None:
    """What 'vertexShaderFileName' answers."""
    one, other = self.one, self.other
    #  QString QVideoFrameFormat::vertexShaderFileName() const
    self.assertAnswer(
        one.vertexShaderFileName(),
        ':/qt-project.org/multimedia/shaders/vertex.vert.qsb')
    self.assertAnswer(
        other.vertexShaderFileName(),
        ':/qt-project.org/multimedia/shaders/vertex.vert.qsb')

  def test_fragment_shader_file_name(self) -> None:
    """What 'fragmentShaderFileName' answers."""
    one, other = self.one, self.other
    #  QString QVideoFrameFormat::fragmentShaderFileName() const
    self.assertAnswer(
        one.fragmentShaderFileName(),
        ':/qt-project.org/multimedia/shaders/argb.frag.qsb')
    self.assertAnswer(other.fragmentShaderFileName(), '')

  def test_max_luminance(self) -> None:
    """What 'maxLuminance' answers."""
    one, other = self.one, self.other
    #  float QVideoFrameFormat::maxLuminance() const
    self.assertAnswer(one.maxLuminance(), 100.0)
    self.assertAnswer(other.maxLuminance(), 100.0)

  def test_set_frame_size(self) -> None:
    """What 'setFrameSize' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setFrameSize(const QSize &size)
    one.setFrameSize(QSize(30, 20))
    other.setFrameSize(QSize(7, 45))
    self.assertAnswer(other.frameSize(), QSize(7, 45))
    self.assertAnswer(other.frameWidth(), 7)
    self.assertAnswer(other.frameHeight(), 45)
    self.assertAnswer(other.viewport(), QRect(0, 0, 7, 45))
    #  void QVideoFrameFormat::setFrameSize(int width, int height)
    one.setFrameSize(2, 3)
    self.assertAnswer(one.frameSize(), QSize(2, 3))
    self.assertAnswer(one.frameWidth(), 2)
    self.assertAnswer(one.frameHeight(), 3)
    self.assertAnswer(one.viewport(), QRect(0, 0, 2, 3))
    other.setFrameSize(3, 5)
    self.assertAnswer(other.frameSize(), QSize(3, 5))
    self.assertAnswer(other.frameWidth(), 3)
    self.assertAnswer(other.frameHeight(), 5)
    self.assertAnswer(other.viewport(), QRect(0, 0, 3, 5))

  def test_set_viewport(self) -> None:
    """What 'setViewport' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setViewport(const QRect &viewport)
    one.setViewport(QRect(2, 3, 40, 30))
    self.assertAnswer(one.viewport(), QRect(2, 3, 40, 30))
    other.setViewport(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.viewport(), QRect(-5, 10, 25, 15))

  def test_set_scan_line_direction(self) -> None:
    """What 'setScanLineDirection' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setScanLineDirection(Direction direction)
    one.setScanLineDirection(QVideoFrameFormat.Direction.BottomToTop)
    self.assertAnswer(
        one.scanLineDirection(), QVideoFrameFormat.Direction.BottomToTop)
    other.setScanLineDirection(QVideoFrameFormat.Direction.BottomToTop)
    self.assertAnswer(
        other.scanLineDirection(), QVideoFrameFormat.Direction.BottomToTop)

  def test_set_frame_rate(self) -> None:
    """What 'setFrameRate' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setFrameRate(qreal rate)
    one.setFrameRate(1.5)
    self.assertAnswer(one.frameRate(), 1.5)
    self.assertAnswer(one.streamFrameRate(), 1.5)
    other.setFrameRate(0.25)
    self.assertAnswer(other.frameRate(), 0.25)
    self.assertAnswer(other.streamFrameRate(), 0.25)

  def test_set_stream_frame_rate(self) -> None:
    """What 'setStreamFrameRate' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setStreamFrameRate(qreal rate)
    one.setStreamFrameRate(1.5)
    self.assertAnswer(one.frameRate(), 1.5)
    self.assertAnswer(one.streamFrameRate(), 1.5)
    other.setStreamFrameRate(0.25)
    self.assertAnswer(other.frameRate(), 0.25)
    self.assertAnswer(other.streamFrameRate(), 0.25)

  def test_set_ycb_cr_color_space(self) -> None:
    """What 'setYCbCrColorSpace' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setYCbCrColorSpace(YCbCrColorSpace colorSpace)
    one.setYCbCrColorSpace(QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT601)
    self.assertAnswer(
        one.yCbCrColorSpace(), QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT601)
    self.assertAnswer(
        one.colorSpace(), QVideoFrameFormat.ColorSpace.ColorSpace_BT601)
    other.setYCbCrColorSpace(QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT2020)
    self.assertAnswer(
        other.yCbCrColorSpace(),
        QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT2020)
    self.assertAnswer(
        other.colorSpace(), QVideoFrameFormat.ColorSpace.ColorSpace_BT2020)

  def test_set_color_space(self) -> None:
    """What 'setColorSpace' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setColorSpace(ColorSpace colorSpace)
    one.setColorSpace(QVideoFrameFormat.ColorSpace.ColorSpace_BT601)
    self.assertAnswer(
        one.yCbCrColorSpace(), QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT601)
    self.assertAnswer(
        one.colorSpace(), QVideoFrameFormat.ColorSpace.ColorSpace_BT601)
    other.setColorSpace(QVideoFrameFormat.ColorSpace.ColorSpace_BT2020)
    self.assertAnswer(
        other.yCbCrColorSpace(),
        QVideoFrameFormat.YCbCrColorSpace.YCbCr_BT2020)
    self.assertAnswer(
        other.colorSpace(), QVideoFrameFormat.ColorSpace.ColorSpace_BT2020)

  def test_set_color_transfer(self) -> None:
    """What 'setColorTransfer' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setColorTransfer(ColorTransfer colorTransfer)
    one.setColorTransfer(QVideoFrameFormat.ColorTransfer.ColorTransfer_BT709)
    self.assertAnswer(
        one.colorTransfer(),
        QVideoFrameFormat.ColorTransfer.ColorTransfer_BT709)
    other.setColorTransfer(
        QVideoFrameFormat.ColorTransfer.ColorTransfer_STD_B67)
    self.assertAnswer(
        other.colorTransfer(),
        QVideoFrameFormat.ColorTransfer.ColorTransfer_STD_B67)
    self.assertAnswer(other.maxLuminance(), 1500.0)

  def test_set_color_range(self) -> None:
    """What 'setColorRange' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setColorRange(ColorRange range)
    one.setColorRange(QVideoFrameFormat.ColorRange.ColorRange_Video)
    self.assertAnswer(
        one.colorRange(), QVideoFrameFormat.ColorRange.ColorRange_Video)
    other.setColorRange(QVideoFrameFormat.ColorRange.ColorRange_Full)
    self.assertAnswer(
        other.colorRange(), QVideoFrameFormat.ColorRange.ColorRange_Full)

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setMirrored(bool mirrored)
    one.setMirrored(True)
    self.assertAnswer(one.isMirrored(), True)
    other.setMirrored(False)

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setRotation(QtVideo::Rotation rotation)
    one.setRotation(QtVideo.Rotation.Clockwise90)
    self.assertAnswer(one.rotation(), QtVideo.Rotation.Clockwise90)
    other.setRotation(QtVideo.Rotation.Clockwise270)
    self.assertAnswer(other.rotation(), QtVideo.Rotation.Clockwise270)

  def test_set_max_luminance(self) -> None:
    """What 'setMaxLuminance' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::setMaxLuminance(float lum)
    one.setMaxLuminance(1.5)
    self.assertAnswer(one.maxLuminance(), 1.5)
    other.setMaxLuminance(0.25)
    self.assertAnswer(other.maxLuminance(), 0.25)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrameFormat::operator==(const QVideoFrameFormat &format)
    #      const
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QVideoFrameFormat(
            QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QVideoFrameFormat::operator!=(const QVideoFrameFormat &format)
    #      const
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QVideoFrameFormat(
            QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888),
        True)

  def test_made(self) -> None:
    """What a new QVideoFrameFormat answers."""
    one, other = self.one, self.other
    #  QVideoFrameFormat::QVideoFrameFormat()
    made = QVideoFrameFormat()
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(made.frameSize(), QSize(-1, -1))
    self.assertAnswer(made.frameWidth(), -1)
    self.assertAnswer(made.frameHeight(), -1)
    self.assertAnswer(made.planeCount(), 0)
    self.assertAnswer(made.viewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.fragmentShaderFileName(), '')
    #  QVideoFrameFormat::QVideoFrameFormat(const QSize &size, PixelFormat
    #      pixelFormat)
    made = QVideoFrameFormat(
        QSize(30, 20), QVideoFrameFormat.PixelFormat.Format_ARGB8888)
    made = QVideoFrameFormat(
        QSize(7, 45), QVideoFrameFormat.PixelFormat.Format_YUV420P10)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_YUV420P10)
    self.assertAnswer(made.frameSize(), QSize(7, 45))
    self.assertAnswer(made.frameWidth(), 7)
    self.assertAnswer(made.frameHeight(), 45)
    self.assertAnswer(made.planeCount(), 3)
    self.assertAnswer(made.viewport(), QRect(0, 0, 7, 45))
    self.assertAnswer(
        made.fragmentShaderFileName(),
        ':/qt-project.org/multimedia/shaders/yuv_triplanar_p10.frag.qsb')
    #  QVideoFrameFormat::QVideoFrameFormat(const QVideoFrameFormat &format)
    made = QVideoFrameFormat(other)
    self.assertAnswer(made.isValid(), False)
    self.assertAnswer(
        made.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(made.frameSize(), QSize(-1, -1))
    self.assertAnswer(made.frameWidth(), -1)
    self.assertAnswer(made.frameHeight(), -1)
    self.assertAnswer(made.planeCount(), 0)
    self.assertAnswer(made.viewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(made.fragmentShaderFileName(), '')
    made = QVideoFrameFormat(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::swap(QVideoFrameFormat &other)
    one.swap(other)
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(
        one.pixelFormat(), QVideoFrameFormat.PixelFormat.Format_Invalid)
    self.assertAnswer(one.frameSize(), QSize(-1, -1))
    self.assertAnswer(one.frameWidth(), -1)
    self.assertAnswer(one.frameHeight(), -1)
    self.assertAnswer(one.planeCount(), 0)
    self.assertAnswer(one.viewport(), QRect(0, 0, 0, 0))
    self.assertAnswer(one.fragmentShaderFileName(), '')
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::detach()
    one.detach()
    other.detach()

  def test_update_uniform_data(self) -> None:
    """What 'updateUniformData' answers."""
    one, other = self.one, self.other
    #  void QVideoFrameFormat::updateUniformData(QByteArray *dst, const
    #      QVideoFrame &frame, const QMatrix4x4 &transform, float opacity)
    #      const
    dst = QByteArray(b'Hello World')
    one.updateUniformData(
        dst,
        QVideoFrame(
            QImage.fromData(
                QByteArray(
                    b'P3 3 2 255 255 0 0 0 255 0 0 0 255 12 34 56 200 10'
                    b'0 50 9 8 7 '))),
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0),
        1.5)
    dst = QByteArray(b'abcdefgh')
    other.updateUniformData(
        dst,
        QVideoFrame(),
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0),
        0.25)
    self.assertAnswer(dst, QByteArray(b'abcdefgh'))
