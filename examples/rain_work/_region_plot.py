"""RegionPlot shades 'F(x, y) < 0' and its kin: every point of the plane
where an inequality in 'x' and 'y' holds."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import operator
import time
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import Qt

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._implicit_plot import ImplicitPlot
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Tuple

  from cutienator.QtGui import QColor, QPainter

  from ._view import View


class RegionPlot(Plot):
  """
  The region where an inequality holds, as 'y < sin(x)' or
  'x**2 + y**2 <= 4', shaded in the color of its line, and its border,
  where both sides are equal, drawn as 'ImplicitPlot' draws it: whole
  where the border belongs to the region ('<=', '>='), in dashes where
  it does not ('<', '>').
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Region'
  #  The comparisons, by what is written.
  COMPARISONS = {'<': operator.lt, '<=': operator.le, '>': operator.gt,
                 '>=': operator.ge}
  #  The side of a pixel of the shading, in pixels, and while fast.
  GAP = 2.0
  FAST_GAP = 4.0
  #  How opaque the shading is.
  OPACITY = 0.28

  #  Fallback Variables

  #  Private Variables
  __region_border__ = None
  __region_sign__ = '<'

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the left and the right side."""
    return self.__region_border__.getFormulas()

  def getSign(self) -> str:
    """Gives the comparison, as '<='."""
    return self.__region_sign__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, left: Formula, right: Formula, sign: str) -> None:
    """
    The region where a comparison of two formulas holds.

    Raises
    ------

    TypeException
      A side is not a 'Formula'.
    ValueError
      The sign is none of '<', '<=', '>' and '>='.
    """
    for name, side in (('left', left), ('right', right)):
      if not isinstance(side, Formula):
        raise TypeException(name, side, Formula)
    if sign not in self.COMPARISONS:
      infoSpec = """A region compares with %s, not %r."""
      raise ValueError(infoSpec % (', '.join(self.COMPARISONS), sign))
    border = ImplicitPlot(left, right)
    if sign in ('<', '>'):
      border.setPenStyle(Qt.PenStyle.DashLine)
    self.__region_border__ = border
    self.__region_sign__ = sign

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLegendMark(self) -> str:
    """A region is a filled box in the legend."""
    return 'area'

  def describe(self, values: Dict[str, float]) -> str:
    """Names the region by its sign."""
    return 'Region F(x, y) %s 0' % self.__region_sign__

  def drawUnder(self, painter: QPainter, view: View, data: Any,
                color: QColor) -> None:
    """Draws the shading."""
    image, gap = data[0], data[1]
    self.drawPicture(painter, image, gap)

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws the border."""
    self.__region_border__.drawOver(painter, view, data[2], color)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the shading as a picture, the side of its pixels, and the
    path of the border."""
    gap = self.choosePixel(view, fast)
    began = time.perf_counter()
    xs, ys = view.createGrid(gap)
    border = self.__region_border__
    found = border.computeDifference(values, xs, ys)
    compare = self.COMPARISONS[self.__region_sign__]
    with np.errstate(all='ignore'):
      inside = np.isfinite(found) & compare(found, 0.0)
    red, green, blue = (part / 255.0 for part in extra[0])
    image = self.createImage(red, green, blue,
                             np.where(inside, self.OPACITY, 0.0))
    self.notePixelCost(time.perf_counter() - began, xs.size)
    lines = self.createSegmentsPath(
        border.findSegments(view, values, 2.0 * gap))
    return image, gap, lines

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
