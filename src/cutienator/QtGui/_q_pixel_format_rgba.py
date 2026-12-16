"""
Qt's function 'qPixelFormatRgba', which belongs to no class.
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
  @overload(
      int, int, int, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition)
  @overload(
      int, int, int, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition, QPixelFormat.AlphaPremultiplied)
  @overload(
      int, int, int, int, QPixelFormat.AlphaUsage,
      QPixelFormat.AlphaPosition, QPixelFormat.AlphaPremultiplied,
      QPixelFormat.TypeInterpretation)
  def qPixelFormatRgba(
      red: int,
      green: int,
      blue: int,
      alfa: int,
      usage: QPixelFormat.AlphaUsage,
      position: QPixelFormat.AlphaPosition,
      pmul: QPixelFormat.AlphaPremultiplied = (
          QPixelFormat.AlphaPremultiplied.NotPremultiplied),
      typeInt: QPixelFormat.TypeInterpretation = (
          QPixelFormat.TypeInterpretation.UnsignedInteger),
  ) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat qPixelFormatRgba(uchar red, uchar green, uchar
    blue, uchar alfa, QPixelFormat::AlphaUsage usage,
    QPixelFormat::AlphaPosition position, QPixelFormat::AlphaPremultiplied
    pmul, QPixelFormat::TypeInterpretation typeInt)': the form of pixels of
    red, green, blue and alpha.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixelformat.html#qPixelFormatRgba

    Parameters
    ----------

    red : int
      How many bits. Passed on as it is.

    green : int
      How many bits. Passed on as it is.

    blue : int
      How many bits. Passed on as it is.

    alfa : int
      How many bits. Passed on as it is.

    usage : QPixelFormat.AlphaUsage
      Passed on as its number.

    position : QPixelFormat.AlphaPosition
      Passed on as its number.

    pmul : QPixelFormat.AlphaPremultiplied
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.AlphaPremultiplied.NotPremultiplied.

    typeInt : QPixelFormat.TypeInterpretation
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.TypeInterpretation.UnsignedInteger.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat, which Python owns.
    """
    #  QPixelFormat qPixelFormatRgba(uchar red, uchar green, uchar blue,
    #      uchar alfa, QPixelFormat::AlphaUsage usage,
    #      QPixelFormat::AlphaPosition position,
    #      QPixelFormat::AlphaPremultiplied pmul,
    #      QPixelFormat::TypeInterpretation typeInt)
    return QPixelFormat._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_pixel_format_rgba', red, green, blue, alfa,
        usage.value, position.value, pmul.value, typeInt.value,
    ))


qPixelFormatRgba = _Function.qPixelFormatRgba
