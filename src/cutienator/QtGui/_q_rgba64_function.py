"""
Qt's function 'qRgba64', which belongs to no class.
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
from . import QRgba64


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(int, int, int, int)
  def qRgba64(r: int, g: int, b: int, a: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 qRgba64(quint16 r, quint16 g, quint16 b, quint16 a)':
    a color with 16 bits for each part.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qRgba64

    Parameters
    ----------

    r : int
      From 0 to 65535; of another number Qt takes the last 16 bits. Passed on
      as it is.

    g : int
      From 0 to 65535; of another number Qt takes the last 16 bits. Passed on
      as it is.

    b : int
      From 0 to 65535; of another number Qt takes the last 16 bits. Passed on
      as it is.

    a : int
      From 0 to 65535; of another number Qt takes the last 16 bits. Passed on
      as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64, which Python owns.
    """
    #  QRgba64 qRgba64(quint16 r, quint16 g, quint16 b, quint16 a)
    return QRgba64._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_rgba64_1', r, g, b, a,
    ))

  @staticmethod
  @overload(int)
  def qRgba64(c: int) -> QRgba64:
    """
    Calls Qt's 'QRgba64 qRgba64(quint64 c)': a color with 16 bits for each
    part.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qRgba64

    Parameters
    ----------

    c : int
      The color as one number, as 'int(color)' of a QRgba64 has it. Passed on
      as it is.

    Returns
    -------

    QRgba64
      A new cute QRgba64, which Python owns.
    """
    #  QRgba64 qRgba64(quint64 c)
    return QRgba64._cuteOwning(Rituals.callFrom(
        'QtGui', 'ritual_cute_q_rgba64_2', c,
    ))


qRgba64 = _Function.qRgba64
