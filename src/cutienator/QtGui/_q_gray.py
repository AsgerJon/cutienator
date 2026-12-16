"""
Qt's function 'qGray', which belongs to no class.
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


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(int, int, int)
  def qGray(r: int, g: int, b: int) -> int:
    """
    Calls Qt's 'int qGray(int r, int g, int b)': how light a color is: (11 *
    r + 16 * g + 5 * b) / 32.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qGray

    Parameters
    ----------

    r : int
      From 0 to 255. Passed on as it is.

    g : int
      From 0 to 255. Passed on as it is.

    b : int
      From 0 to 255. Passed on as it is.

    Returns
    -------

    int
      From 0, black, to 255, white.
    """
    #  int qGray(int r, int g, int b)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_gray_1', r, g, b)

  @staticmethod
  @overload(int)
  def qGray(rgb: int) -> int:
    """
    Calls Qt's 'int qGray(QRgb rgb)': how light a color is: (11 * r + 16 * g
    + 5 * b) / 32.

    Qt's own words:
    https://doc.qt.io/qt-6/qcolor.html#qGray

    Parameters
    ----------

    rgb : int
      A color as one number, 0xAARRGGBB, as QImage has its pixels. Passed on
      as it is.

    Returns
    -------

    int
      From 0, black, to 255, white.
    """
    #  int qGray(QRgb rgb)
    return Rituals.callFrom('QtGui', 'ritual_cute_q_gray_2', rgb)


qGray = _Function.qGray
