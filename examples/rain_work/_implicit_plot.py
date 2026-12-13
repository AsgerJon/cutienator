"""ImplicitPlot draws 'F(x, y) == 0': every point of the plane where both
sides of an equation in 'x' and 'y' are equal."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import Qt

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from cutienator.QtGui import QColor, QPainter

  from ._view import View


class ImplicitPlot(Plot):
  """
  The curve where the left side of an equation equals the right side,
  as 'x**2 + y**2 == 4'.

  How it is found
  ---------------

  The difference of the sides, 'F', is computed on a grid of points a
  few pixels apart. In each square of the grid whose corners do not all
  have the same sign, the curve crosses the sides of the square where
  the sign changes, at the place a straight line between the corners
  gives; the square gets a short line between those places ('marching
  squares'). Where the sign changes at all four sides, the middle of the
  square decides which sides join.

  What it cannot find
  -------------------

  A curve where 'F' touches zero without changing sign, as
  '(y - x)**2 == 0', has no change of sign to find, and is not drawn. A
  change of sign across a pole, as in 'y == 1/x' at 'x == 0', is no
  curve: where 'F' between the corners is larger than at them, the line
  of the square is dropped.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cross(first: Any, second: Any) -> Tuple[Any, Any]:
    """Gives where the sign changes between corners, and how far along
    from the first, from 0 to 1."""
    found = np.isfinite(first) & np.isfinite(second) & (
        (first > 0.0) != (second > 0.0))
    with np.errstate(all='ignore'):
      share = np.where(found, first / (first - second), 0.0)
    return found, share

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Curve F(x, y) = 0'
  #  The side of a square of the grid, in pixels, and while fast.
  GAP = 4.0
  FAST_GAP = 8.0

  #  Fallback Variables

  #  Private Variables
  __left_formula__ = None
  __right_formula__ = None
  #  The style of the pen, as dashes for the border of a region.
  __pen_style__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the left and the right side."""
    return self.__left_formula__, self.__right_formula__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPenStyle(self, style: Optional[Qt.PenStyle]) -> None:
    """Sets the style of the pen, as 'Qt.PenStyle.DashLine'; None is a
    whole line."""
    self.__pen_style__ = style

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, left: Formula, right: Formula) -> None:
    """
    The curve where two formulas are equal.

    Raises
    ------

    TypeException
      A side is not a 'Formula'.
    """
    for name, side in (('left', left), ('right', right)):
      if not isinstance(side, Formula):
        raise TypeException(name, side, Formula)
    self.__left_formula__ = left
    self.__right_formula__ = right

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def computeDifference(self, values: Dict[str, float], xs: Any,
                        ys: Any) -> Any:
    """Gives the left side less the right side at points of the
    plane."""
    given = dict(values)
    given['x'], given['y'] = xs, ys
    left = self.__left_formula__.evaluateReal(given)
    right = self.__right_formula__.evaluateReal(given)
    return self.fill(left - right, np.shape(xs))

  def findSegments(self, view: View, values: Dict[str, float],
                   gap: float) -> Any:
    """Gives the short lines of the curve, a row of four pixels each,
    from across and down to across and down."""
    across = np.arange(0.0, view.getWidth() + gap, gap)
    down = np.arange(0.0, view.getHeight() + gap, gap)
    xs, ys = np.meshgrid(view.toMathX(across), view.toMathY(down))
    found = self.computeDifference(values, xs, ys)
    a, b = found[:-1, :-1], found[:-1, 1:]
    c, d = found[1:, 1:], found[1:, :-1]
    left, top = np.meshgrid(across[:-1], down[:-1])
    sides = []
    for first, second, startX, startY, stepX, stepY in (
        (a, b, left, top, gap, 0.0),
        (b, c, left + gap, top, 0.0, gap),
        (d, c, left, top + gap, gap, 0.0),
        (a, d, left, top, 0.0, gap)):
      crossed, share = self._cross(first, second)
      sides.append((crossed, startX + share * stepX,
                    startY + share * stepY))
    count = sum(side[0].astype(int) for side in sides)
    middle = (a + b + c + d) / 4.0
    joined = (middle > 0.0) == (a > 0.0)
    pairs = [(0, 1, count == 2), (0, 2, count == 2), (0, 3, count == 2),
             (1, 2, count == 2), (1, 3, count == 2), (2, 3, count == 2),
             (0, 1, (count == 4) & joined), (2, 3, (count == 4) & joined),
             (0, 3, (count == 4) & ~joined),
             (1, 2, (count == 4) & ~joined)]
    foundLines, largest = [], []
    corners = np.maximum(np.maximum(np.abs(a), np.abs(b)),
                         np.maximum(np.abs(c), np.abs(d)))
    for first, second, wanted in pairs:
      chosen = sides[first][0] & sides[second][0] & wanted
      if not chosen.any():
        continue
      foundLines.append(np.stack((
          sides[first][1][chosen], sides[first][2][chosen],
          sides[second][1][chosen], sides[second][2][chosen]), axis=1))
      largest.append(corners[chosen])
    if not foundLines:
      return np.zeros((0, 4))
    segments = np.concatenate(foundLines)
    return self._dropPoles(view, values, segments,
                           np.concatenate(largest))

  def _dropPoles(self, view: View, values: Dict[str, float],
                 segments: Any, largest: Any) -> Any:
    """Drops the lines where the difference between the corners is
    larger than at them: a pole, not a curve."""
    middleX = view.toMathX((segments[:, 0] + segments[:, 2]) / 2.0)
    middleY = view.toMathY((segments[:, 1] + segments[:, 3]) / 2.0)
    middle = self.computeDifference(values, middleX, middleY)
    with np.errstate(all='ignore'):
      kept = np.isfinite(middle) & (np.abs(middle) <= largest)
    return segments[kept]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws the short lines of the curve."""
    painter.setPen(self.createPen(color, self.LINE_WIDTH,
                                  self.__pen_style__))
    self.drawLines(painter, data)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the path of the curve."""
    gap = self.FAST_GAP if fast else self.GAP / view.getDensity()
    return self.createSegmentsPath(self.findSegments(view, values, gap))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
