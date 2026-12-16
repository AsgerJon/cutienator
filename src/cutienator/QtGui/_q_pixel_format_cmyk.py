"""
Qt's function 'qPixelFormatCmyk', which belongs to no class.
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
  @overload(int)
  @overload(int, int)
  @overload(int, int, QPixelFormat.AlphaUsage)
  @overload(int, int, QPixelFormat.AlphaUsage, QPixelFormat.AlphaPosition)
  @overload(
      int, int, QPixelFormat.AlphaUsage, QPixelFormat.AlphaPosition,
      QPixelFormat.TypeInterpretation)
  def qPixelFormatCmyk(
      bits: int,
      alfa: int = 0,
      usage: QPixelFormat.AlphaUsage = QPixelFormat.AlphaUsage.IgnoresAlpha,
      position: QPixelFormat.AlphaPosition = (
          QPixelFormat.AlphaPosition.AtBeginning),
      typeInt: QPixelFormat.TypeInterpretation = (
          QPixelFormat.TypeInterpretation.UnsignedInteger),
  ) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat qPixelFormatCmyk(uchar bits, uchar alfa,
    QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition position,
    QPixelFormat::TypeInterpretation typeInt)': the form of pixels of cyan,
    magenta, yellow and black.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixelformat.html#qPixelFormatCmyk

    Parameters
    ----------

    bits : int
      How many bits for each. Passed on as it is.

    alfa : int
      How many bits. Passed on as it is. May be left out, as in Qt: it is
      then 0.

    usage : QPixelFormat.AlphaUsage
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaUsage.IgnoresAlpha.

    position : QPixelFormat.AlphaPosition
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaPosition.AtBeginning.

    typeInt : QPixelFormat.TypeInterpretation
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.TypeInterpretation.UnsignedInteger.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat, which Python owns.
    """
    #  QPixelFormat qPixelFormatCmyk(uchar bits, uchar alfa,
    #      QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition
    #      position, QPixelFormat::TypeInterpretation typeInt)
    return QPixelFormat._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_pixel_format_cmyk', bits, alfa, usage.value,
        position.value, typeInt.value,
    ))


qPixelFormatCmyk = _Function.qPixelFormatCmyk
