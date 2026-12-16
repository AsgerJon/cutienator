"""
Qt's function 'qPixelFormatYuv', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals
from . import QPixelFormat


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(QPixelFormat.YUVLayout)
  @overload(QPixelFormat.YUVLayout, int)
  @overload(QPixelFormat.YUVLayout, int, QPixelFormat.AlphaUsage)
  @overload(
      QPixelFormat.YUVLayout, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition)
  @overload(
      QPixelFormat.YUVLayout, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition, QPixelFormat.AlphaPremultiplied)
  @overload(
      QPixelFormat.YUVLayout, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition, QPixelFormat.AlphaPremultiplied,
      QPixelFormat.TypeInterpretation)
  @overload(
      QPixelFormat.YUVLayout, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition, QPixelFormat.AlphaPremultiplied,
      QPixelFormat.TypeInterpretation, QPixelFormat.ByteOrder)
  def qPixelFormatYuv(
      layout: QPixelFormat.YUVLayout,
      alfa: int = 0,
      usage: QPixelFormat.AlphaUsage = QPixelFormat.AlphaUsage.IgnoresAlpha,
      position: QPixelFormat.AlphaPosition = (
          QPixelFormat.AlphaPosition.AtBeginning),
      p_mul: QPixelFormat.AlphaPremultiplied = (
          QPixelFormat.AlphaPremultiplied.NotPremultiplied),
      typeInt: QPixelFormat.TypeInterpretation = (
          QPixelFormat.TypeInterpretation.UnsignedByte),
      b_order: QPixelFormat.ByteOrder = QPixelFormat.ByteOrder.LittleEndian,
  ) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat qPixelFormatYuv(QPixelFormat:: YUVLayout layout,
    uchar alfa, QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition
    position, QPixelFormat::AlphaPremultiplied p_mul,
    QPixelFormat::TypeInterpretation typeInt, QPixelFormat::ByteOrder
    b_order)': the form of pixels of a lightness and two colors, as video has
    them.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixelformat.html#qPixelFormatYuv

    Parameters
    ----------

    layout : QPixelFormat.YUVLayout
      Passed on as its number.

    alfa : int
      How many bits. Passed on as it is. May be left out, as in Qt: it is
      then 0.

    usage : QPixelFormat.AlphaUsage
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaUsage.IgnoresAlpha.

    position : QPixelFormat.AlphaPosition
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaPosition.AtBeginning.

    p_mul : QPixelFormat.AlphaPremultiplied
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaPremultiplied.NotPremultiplied.

    typeInt : QPixelFormat.TypeInterpretation
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.TypeInterpretation.UnsignedByte.

    b_order : QPixelFormat.ByteOrder
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.ByteOrder.LittleEndian.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat, which Python owns.
    """
    #  QPixelFormat qPixelFormatYuv(QPixelFormat:: YUVLayout layout, uchar
    #      alfa, QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition
    #      position, QPixelFormat::AlphaPremultiplied p_mul,
    #      QPixelFormat::TypeInterpretation typeInt, QPixelFormat::ByteOrder
    #      b_order)
    return QPixelFormat._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_pixel_format_yuv', layout.value, alfa,
        usage.value, position.value, p_mul.value, typeInt.value,
        b_order.value,
    ))


qPixelFormatYuv = _Function.qPixelFormatYuv
