"""AreaPlot draws '§f(x)dx|x in [a, b]': the integral of a function over
an interval, shaded under its curve, and its value."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import QLineF, QPointF, QRectF, Qt
from cutienator.QtGui import QBrush, QColor, QPainterPath

from worktoy.waitaminute import TypeException

from ._curve_plot import CurvePlot
from ._formula import Formula
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from cutienator.QtGui import QPainter

  from ._view import View


class AreaPlot(Plot):
  """
  The integral of a function 'f' over an interval from 'a' to 'b',
  written '§f(x)dx|x in [a, b]'. The bounds may use parameters, so an
  animated bound sweeps the area along.

  What it draws
  -------------

  The curve of 'f' across the canvas, as 'CurvePlot' draws it; the area
  between the curve and the 'x' axis over the interval, filled where
  'f' is above the axis and hatched where it is below, as those parts
  count against each other; the bounds as dashed lines; and the value.

  How the value is found
  ----------------------

  By Gauss-Legendre: the interval is cut into many equal parts, and 'f'
  is summed at seven chosen points of each with chosen weights, exact
  for a polynomial of degree 13 on each part. It is done twice, with
  'PARTS' and twice as many parts; how far the two differ is the error
  shown. Where 'f' has no value somewhere in the interval, or is
  infinite, the integral is said to have none.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def formatValue(value: float, error: float) -> str:
    """Gives a value with as many digits as its error leaves true."""
    if not math.isfinite(value):
      return 'no value'
    scale = max(abs(value), 1.0e-300)
    if error <= 1.0e-12 * max(scale, 1.0):
      return '%.10g' % value
    digits = max(1, min(12, int(-math.floor(math.log10(error / scale)))))
    return '%.*g (± %.1g)' % (digits, value, error)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Area'
  #  How many parts the interval is cut into, and the points of each.
  PARTS = 128
  POINTS = 7
  #  How opaque the area is filled.
  OPACITY = 90

  #  Fallback Variables

  #  Private Variables
  __area_curve__ = None
  __area_low__ = None
  __area_high__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the function, and the lower and the upper bound."""
    return (self.__area_curve__.getFormula(), self.__area_low__,
            self.__area_high__)

  def getBounds(self, values: Dict[str, float]) -> Tuple[float, float]:
    """Gives the bounds for the values of the parameters; not-a-number
    where a bound has no real value."""
    found = []
    for bound in (self.__area_low__, self.__area_high__):
      value = np.asarray(bound.evaluateReal(values), dtype=float)
      found.append(float(value) if value.ndim == 0 else math.nan)
    return found[0], found[1]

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

  def __init__(self, integrand: Formula, low: Formula,
               high: Formula) -> None:
    """
    The integral of a function of 'x' between two bounds.

    Raises
    ------

    TypeException
      A part is not a 'Formula'.
    """
    for name, part in (('integrand', integrand), ('low', low),
                       ('high', high)):
      if not isinstance(part, Formula):
        raise TypeException(name, part, Formula)
    self.__area_curve__ = CurvePlot(integrand, 'x')
    self.__area_low__ = low
    self.__area_high__ = high

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def integrate(self, values: Dict[str, float]) -> Tuple[float, float]:
    """Gives the integral, and how far it may be off; not-a-number when
    it has none."""
    low, high = self.getBounds(values)
    if not (math.isfinite(low) and math.isfinite(high)):
      return math.nan, math.nan
    if low == high:
      return 0.0, 0.0
    nodes, weights = np.polynomial.legendre.leggauss(self.POINTS)
    found = []
    for parts in (self.PARTS, 2 * self.PARTS):
      edges = np.linspace(low, high, parts + 1)
      half = (edges[1:] - edges[:-1])[:, None] / 2.0
      middle = (edges[1:] + edges[:-1])[:, None] / 2.0
      xs = middle + half * nodes[None, :]
      given = dict(values)
      given['x'] = xs
      formula = self.__area_curve__.getFormula()
      fs = self.fill(formula.evaluateReal(given), xs.shape)
      if not np.isfinite(fs).all():
        return math.nan, math.nan
      found.append(float(np.sum(half * weights[None, :] * fs)))
    return found[1], abs(found[1] - found[0])

  def _createFill(self, view: View, values: Dict[str, float],
                  fast: bool) -> Optional[Any]:
    """Gives the outline of the area between the curve and the axis over
    the interval, as it shows on the canvas, or None where it shows
    nothing."""
    low, high = self.getBounds(values)
    if not (math.isfinite(low) and math.isfinite(high)) or low == high:
      return None
    low, high = min(low, high), max(low, high)
    left, right = max(low, view.getLeft()), min(high, view.getRight())
    if left >= right:
      return None
    pieces = self.__area_curve__.sample(view, values, fast, left, right)
    axis = view.toScreenY(0.0)
    path = QPainterPath()
    for across, down in pieces:
      path.moveTo(float(across[0]), axis)
      for x, y in zip(across.tolist(), down.tolist()):
        path.lineTo(x, y)
      path.lineTo(float(across[-1]), axis)
      path.closeSubpath()
    return path

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLegendMark(self) -> str:
    """An area is a filled box in the legend."""
    return 'area'

  def getLegendNote(self, values: Dict[str, float]) -> str:
    """The legend writes the value of the integral."""
    value, error = self.integrate(values)
    return '\u00a7 = %s' % self.formatValue(value, error)

  def describe(self, values: Dict[str, float]) -> str:
    """Gives the value of the integral."""
    value, error = self.integrate(values)
    return 'Area § = %s' % self.formatValue(value, error)

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws the area, the bounds, the curve and the value."""
    curve, fill, bounds, label = data
    width, height = float(view.getWidth()), float(view.getHeight())
    axis = min(height, max(0.0, view.toScreenY(0.0)))
    shade = QColor(color.red(), color.green(), color.blue(), self.OPACITY)
    if fill is not None:
      painter.setPen(Qt.PenStyle.NoPen)
      for clip, brush in (
          (QRectF(0.0, 0.0, width, axis), QBrush(shade)),
          (QRectF(0.0, axis, width, height - axis),
           QBrush(shade, Qt.BrushStyle.BDiagPattern))):
        painter.save()
        painter.setClipRect(clip)
        painter.setBrush(brush)
        painter.drawPath(fill)
        painter.restore()
    painter.setPen(self.createPen(color, 1.2, Qt.PenStyle.DashLine))
    for across in bounds:
      painter.drawLine(QLineF(across, 0.0, across, height))
    painter.setPen(self.createPen(color, self.LINE_WIDTH))
    self.drawLines(painter, curve)
    if label is not None:
      text, across = label
      painter.setPen(color)
      painter.drawText(QPointF(across, max(16.0, axis - 10.0)), text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the curve, the outline of the area, where the bounds are
    across the canvas, and the value with where to write it."""
    curve = self.__area_curve__.compute(view, values, fast, extra)
    fill = self._createFill(view, values, fast)
    low, high = self.getBounds(values)
    bounds = [float(view.toScreenX(bound)) for bound in (low, high)
              if math.isfinite(bound)]
    label = None
    if len(bounds) == 2:
      value, error = self.integrate(values)
      text = '§ = %s' % self.formatValue(value, error)
      label = (text, (bounds[0] + bounds[1]) / 2.0 - 4.0 * len(text))
    return curve, fill, bounds, label

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
