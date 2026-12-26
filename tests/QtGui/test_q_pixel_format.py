"""
TestQPixelFormat asks each function of QPixelFormat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QPixelFormat

from tests.charon_test import CharonTest


class TestQPixelFormat(CharonTest):
  """The functions of QPixelFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPixelFormat(
        QPixelFormat.ColorModel.BGR,
        2,
        3,
        5,
        7,
        2,
        3,
        QPixelFormat.AlphaUsage.IgnoresAlpha,
        QPixelFormat.AlphaPosition.AtEnd,
        QPixelFormat.AlphaPremultiplied.Premultiplied,
        QPixelFormat.TypeInterpretation.UnsignedShort,
        QPixelFormat.ByteOrder.BigEndian,
        5)
    self.other = QPixelFormat()

  def test_color_model(self) -> None:
    """What 'colorModel' answers."""
    one, other = self.one, self.other
    #  ColorModel QPixelFormat::colorModel() const
    self.assertAnswer(one.colorModel(), QPixelFormat.ColorModel.BGR)
    self.assertAnswer(other.colorModel(), QPixelFormat.ColorModel.RGB)

  def test_channel_count(self) -> None:
    """What 'channelCount' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::channelCount() const
    self.assertAnswer(one.channelCount(), 6)
    self.assertAnswer(other.channelCount(), 0)

  def test_red_size(self) -> None:
    """What 'redSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::redSize() const
    self.assertAnswer(one.redSize(), 2)
    self.assertAnswer(other.redSize(), 0)

  def test_green_size(self) -> None:
    """What 'greenSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::greenSize() const
    self.assertAnswer(one.greenSize(), 3)
    self.assertAnswer(other.greenSize(), 0)

  def test_blue_size(self) -> None:
    """What 'blueSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::blueSize() const
    self.assertAnswer(one.blueSize(), 5)
    self.assertAnswer(other.blueSize(), 0)

  def test_cyan_size(self) -> None:
    """What 'cyanSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::cyanSize() const
    self.assertAnswer(one.cyanSize(), 2)
    self.assertAnswer(other.cyanSize(), 0)

  def test_magenta_size(self) -> None:
    """What 'magentaSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::magentaSize() const
    self.assertAnswer(one.magentaSize(), 3)
    self.assertAnswer(other.magentaSize(), 0)

  def test_yellow_size(self) -> None:
    """What 'yellowSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::yellowSize() const
    self.assertAnswer(one.yellowSize(), 5)
    self.assertAnswer(other.yellowSize(), 0)

  def test_black_size(self) -> None:
    """What 'blackSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::blackSize() const
    self.assertAnswer(one.blackSize(), 7)
    self.assertAnswer(other.blackSize(), 0)

  def test_hue_size(self) -> None:
    """What 'hueSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::hueSize() const
    self.assertAnswer(one.hueSize(), 2)
    self.assertAnswer(other.hueSize(), 0)

  def test_saturation_size(self) -> None:
    """What 'saturationSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::saturationSize() const
    self.assertAnswer(one.saturationSize(), 3)
    self.assertAnswer(other.saturationSize(), 0)

  def test_lightness_size(self) -> None:
    """What 'lightnessSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::lightnessSize() const
    self.assertAnswer(one.lightnessSize(), 5)
    self.assertAnswer(other.lightnessSize(), 0)

  def test_brightness_size(self) -> None:
    """What 'brightnessSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::brightnessSize() const
    self.assertAnswer(one.brightnessSize(), 5)
    self.assertAnswer(other.brightnessSize(), 0)

  def test_alpha_size(self) -> None:
    """What 'alphaSize' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::alphaSize() const
    self.assertAnswer(one.alphaSize(), 3)
    self.assertAnswer(other.alphaSize(), 0)

  def test_bits_per_pixel(self) -> None:
    """What 'bitsPerPixel' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::bitsPerPixel() const
    self.assertAnswer(one.bitsPerPixel(), 22)
    self.assertAnswer(other.bitsPerPixel(), 0)

  def test_alpha_usage(self) -> None:
    """What 'alphaUsage' answers."""
    one, other = self.one, self.other
    #  AlphaUsage QPixelFormat::alphaUsage() const
    self.assertAnswer(one.alphaUsage(), QPixelFormat.AlphaUsage.IgnoresAlpha)
    self.assertAnswer(other.alphaUsage(), QPixelFormat.AlphaUsage.UsesAlpha)

  def test_alpha_position(self) -> None:
    """What 'alphaPosition' answers."""
    one, other = self.one, self.other
    #  AlphaPosition QPixelFormat::alphaPosition() const
    self.assertAnswer(one.alphaPosition(), QPixelFormat.AlphaPosition.AtEnd)
    self.assertAnswer(
        other.alphaPosition(), QPixelFormat.AlphaPosition.AtBeginning)

  def test_premultiplied(self) -> None:
    """What 'premultiplied' answers."""
    one, other = self.one, self.other
    #  AlphaPremultiplied QPixelFormat::premultiplied() const
    self.assertAnswer(
        one.premultiplied(), QPixelFormat.AlphaPremultiplied.Premultiplied)
    self.assertAnswer(
        other.premultiplied(),
        QPixelFormat.AlphaPremultiplied.NotPremultiplied)

  def test_type_interpretation(self) -> None:
    """What 'typeInterpretation' answers."""
    one, other = self.one, self.other
    #  TypeInterpretation QPixelFormat::typeInterpretation() const
    self.assertAnswer(
        one.typeInterpretation(),
        QPixelFormat.TypeInterpretation.UnsignedShort)
    self.assertAnswer(
        other.typeInterpretation(),
        QPixelFormat.TypeInterpretation.UnsignedInteger)

  def test_byte_order(self) -> None:
    """What 'byteOrder' answers."""
    one, other = self.one, self.other
    #  ByteOrder QPixelFormat::byteOrder() const
    self.assertAnswer(one.byteOrder(), QPixelFormat.ByteOrder.BigEndian)
    self.assertAnswer(other.byteOrder(), QPixelFormat.ByteOrder.LittleEndian)

  def test_yuv_layout(self) -> None:
    """What 'yuvLayout' answers."""
    one, other = self.one, self.other
    #  YUVLayout QPixelFormat::yuvLayout() const
    self.assertAnswer(one.yuvLayout(), QPixelFormat.YUVLayout.YV12)
    self.assertAnswer(other.yuvLayout(), QPixelFormat.YUVLayout.YUV444)

  def test_sub_enum(self) -> None:
    """What 'subEnum' answers."""
    one, other = self.one, self.other
    #  uchar QPixelFormat::subEnum() const
    self.assertAnswer(one.subEnum(), 5)
    self.assertAnswer(other.subEnum(), 0)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(QPixelFormat fmt1, QPixelFormat fmt2)
    self.assertAnswer(one == other, False)
    self.assertAnswer(other == one, False)
    self.assertAnswer(one == one, True)
    self.assertAnswer(
        other == QPixelFormat(
            QPixelFormat.ColorModel.BGR,
            2,
            3,
            5,
            7,
            2,
            3,
            QPixelFormat.AlphaUsage.IgnoresAlpha,
            QPixelFormat.AlphaPosition.AtEnd,
            QPixelFormat.AlphaPremultiplied.Premultiplied,
            QPixelFormat.TypeInterpretation.UnsignedShort,
            QPixelFormat.ByteOrder.BigEndian,
            5),
        False)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(QPixelFormat fmt1, QPixelFormat fmt2)
    self.assertAnswer(one != other, True)
    self.assertAnswer(other != one, True)
    self.assertAnswer(one != one, False)
    self.assertAnswer(
        other != QPixelFormat(
            QPixelFormat.ColorModel.BGR,
            2,
            3,
            5,
            7,
            2,
            3,
            QPixelFormat.AlphaUsage.IgnoresAlpha,
            QPixelFormat.AlphaPosition.AtEnd,
            QPixelFormat.AlphaPremultiplied.Premultiplied,
            QPixelFormat.TypeInterpretation.UnsignedShort,
            QPixelFormat.ByteOrder.BigEndian,
            5),
        True)

  def test_rlshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QDebug operator<<(QDebug debug, const QPixelFormat &format)
    self.assertAnswer(
        self.debugged(one),
        'QPixelFormat(BGR,bpp=22,UnsignedShort,BigEndian,ch=6[2-3-5-7-2-3],'
        'IgnoresAlpha=3,AtEnd) ')
    self.assertAnswer(
        self.debugged(other),
        'QPixelFormat(RGB,bpp=0,UnsignedInteger,LittleEndian,ch=0[],NoAlpha'
        ') ')

  def test_made(self) -> None:
    """What a new QPixelFormat answers."""
    one, other = self.one, self.other
    #  QPixelFormat::QPixelFormat()
    made = QPixelFormat()
    self.assertAnswer(made.colorModel(), QPixelFormat.ColorModel.RGB)
    self.assertAnswer(made.channelCount(), 0)
    self.assertAnswer(made.redSize(), 0)
    self.assertAnswer(made.greenSize(), 0)
    self.assertAnswer(made.blueSize(), 0)
    self.assertAnswer(made.cyanSize(), 0)
    self.assertAnswer(made.magentaSize(), 0)
    self.assertAnswer(made.yellowSize(), 0)
    self.assertAnswer(made.blackSize(), 0)
    self.assertAnswer(made.hueSize(), 0)
    self.assertAnswer(made.saturationSize(), 0)
    self.assertAnswer(made.lightnessSize(), 0)
    self.assertAnswer(made.brightnessSize(), 0)
    self.assertAnswer(made.alphaSize(), 0)
    self.assertAnswer(made.bitsPerPixel(), 0)
    self.assertAnswer(made.alphaUsage(), QPixelFormat.AlphaUsage.UsesAlpha)
    self.assertAnswer(
        made.alphaPosition(), QPixelFormat.AlphaPosition.AtBeginning)
    self.assertAnswer(
        made.premultiplied(),
        QPixelFormat.AlphaPremultiplied.NotPremultiplied)
    self.assertAnswer(
        made.typeInterpretation(),
        QPixelFormat.TypeInterpretation.UnsignedInteger)
    self.assertAnswer(made.byteOrder(), QPixelFormat.ByteOrder.LittleEndian)
    self.assertAnswer(made.yuvLayout(), QPixelFormat.YUVLayout.YUV444)
    self.assertAnswer(made.subEnum(), 0)
    #  QPixelFormat::QPixelFormat(ColorModel colorModel, uchar firstSize,
    #      uchar secondSize, uchar thirdSize, uchar fourthSize, uchar
    #      fifthSize, uchar alphaSize, AlphaUsage alphaUsage, AlphaPosition
    #      alphaPosition, AlphaPremultiplied premultiplied,
    #      TypeInterpretation typeInterpretation, ByteOrder byteOrder, uchar
    #      subEnum)
    made = QPixelFormat(
        QPixelFormat.ColorModel.BGR,
        2,
        3,
        5,
        7,
        2,
        3,
        QPixelFormat.AlphaUsage.IgnoresAlpha,
        QPixelFormat.AlphaPosition.AtEnd,
        QPixelFormat.AlphaPremultiplied.Premultiplied,
        QPixelFormat.TypeInterpretation.UnsignedShort,
        QPixelFormat.ByteOrder.BigEndian,
        5)
    made = QPixelFormat(
        QPixelFormat.ColorModel.Alpha,
        3,
        5,
        7,
        2,
        3,
        5,
        QPixelFormat.AlphaUsage.IgnoresAlpha,
        QPixelFormat.AlphaPosition.AtEnd,
        QPixelFormat.AlphaPremultiplied.Premultiplied,
        QPixelFormat.TypeInterpretation.FloatingPoint,
        QPixelFormat.ByteOrder.CurrentSystemEndian,
        7)
    self.assertAnswer(made.colorModel(), QPixelFormat.ColorModel.Alpha)
    self.assertAnswer(made.redSize(), 3)
    self.assertAnswer(made.greenSize(), 5)
    self.assertAnswer(made.blueSize(), 7)
    self.assertAnswer(made.cyanSize(), 3)
    self.assertAnswer(made.magentaSize(), 5)
    self.assertAnswer(made.yellowSize(), 7)
    self.assertAnswer(made.blackSize(), 2)
    self.assertAnswer(made.hueSize(), 3)
    self.assertAnswer(made.saturationSize(), 5)
    self.assertAnswer(made.lightnessSize(), 7)
    self.assertAnswer(made.brightnessSize(), 7)
    self.assertAnswer(made.alphaSize(), 5)
    self.assertAnswer(made.bitsPerPixel(), 25)
    self.assertAnswer(
        made.typeInterpretation(),
        QPixelFormat.TypeInterpretation.FloatingPoint)
    self.assertAnswer(made.byteOrder(), QPixelFormat.ByteOrder.LittleEndian)
    self.assertAnswer(made.yuvLayout(), QPixelFormat.YUVLayout.YUYV)
    self.assertAnswer(made.subEnum(), 7)
    made = QPixelFormat(
        QPixelFormat.ColorModel.BGR,
        2,
        3,
        5,
        7,
        2,
        3,
        QPixelFormat.AlphaUsage.IgnoresAlpha,
        QPixelFormat.AlphaPosition.AtEnd,
        QPixelFormat.AlphaPremultiplied.Premultiplied,
        QPixelFormat.TypeInterpretation.UnsignedShort)
    self.assertAnswer(made.byteOrder(), QPixelFormat.ByteOrder.LittleEndian)
    self.assertAnswer(made.yuvLayout(), QPixelFormat.YUVLayout.YUV444)
    self.assertAnswer(made.subEnum(), 0)
    made = QPixelFormat(
        QPixelFormat.ColorModel.BGR,
        2,
        3,
        5,
        7,
        2,
        3,
        QPixelFormat.AlphaUsage.IgnoresAlpha,
        QPixelFormat.AlphaPosition.AtEnd,
        QPixelFormat.AlphaPremultiplied.Premultiplied,
        QPixelFormat.TypeInterpretation.UnsignedShort,
        QPixelFormat.ByteOrder.BigEndian)
    self.assertAnswer(made.yuvLayout(), QPixelFormat.YUVLayout.YUV444)
    self.assertAnswer(made.subEnum(), 0)
    #  QPixelFormat::QPixelFormat(const QPixelFormat &other)
    made = QPixelFormat(other)
    self.assertAnswer(made.colorModel(), QPixelFormat.ColorModel.RGB)
    self.assertAnswer(made.channelCount(), 0)
    self.assertAnswer(made.redSize(), 0)
    self.assertAnswer(made.greenSize(), 0)
    self.assertAnswer(made.blueSize(), 0)
    self.assertAnswer(made.cyanSize(), 0)
    self.assertAnswer(made.magentaSize(), 0)
    self.assertAnswer(made.yellowSize(), 0)
    self.assertAnswer(made.blackSize(), 0)
    self.assertAnswer(made.hueSize(), 0)
    self.assertAnswer(made.saturationSize(), 0)
    self.assertAnswer(made.lightnessSize(), 0)
    self.assertAnswer(made.brightnessSize(), 0)
    self.assertAnswer(made.alphaSize(), 0)
    self.assertAnswer(made.bitsPerPixel(), 0)
    self.assertAnswer(made.alphaUsage(), QPixelFormat.AlphaUsage.UsesAlpha)
    self.assertAnswer(
        made.alphaPosition(), QPixelFormat.AlphaPosition.AtBeginning)
    self.assertAnswer(
        made.premultiplied(),
        QPixelFormat.AlphaPremultiplied.NotPremultiplied)
    self.assertAnswer(
        made.typeInterpretation(),
        QPixelFormat.TypeInterpretation.UnsignedInteger)
    self.assertAnswer(made.byteOrder(), QPixelFormat.ByteOrder.LittleEndian)
    self.assertAnswer(made.yuvLayout(), QPixelFormat.YUVLayout.YUV444)
    self.assertAnswer(made.subEnum(), 0)
    made = QPixelFormat(one)
