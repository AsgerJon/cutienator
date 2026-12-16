"""
Qt's function 'qPixelFormatGrayscale', which belongs to no class.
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
  @overload(int, QPixelFormat.TypeInterpretation)
  def qPixelFormatGrayscale(
      bits: int,
      typeInt: QPixelFormat.TypeInterpretation = (
          QPixelFormat.TypeInterpretation.UnsignedInteger),
  ) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat qPixelFormatGrayscale(uchar bits,
    QPixelFormat::TypeInterpretation typeInt)': the form of pixels of one
    gray.

    Qt's own words:
    https://doc.qt.io/qt-6/qpixelformat.html#qPixelFormatGrayscale

    Parameters
    ----------

    bits : int
      How many bits. Passed on as it is.

    typeInt : QPixelFormat.TypeInterpretation
      Passed on as its number. May be left out, as in Qt: it is then
      QPixelFormat.TypeInterpretation.UnsignedInteger.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat, which Python owns.
    """
    #  QPixelFormat qPixelFormatGrayscale(uchar bits,
    #      QPixelFormat::TypeInterpretation typeInt)
    return QPixelFormat._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_pixel_format_grayscale', bits, typeInt.value,
    ))


qPixelFormatGrayscale = _Function.qPixelFormatGrayscale
