"""CurvePlot draws 'y == f(x)', and 'x == g(y)' turned the other way."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  from cutienator.QtGui import QColor, QPainter

  from ._view import View

  Piece = Tuple[Any, Any]


class CurvePlot(Plot):
  """
  The curve of a function: 'y == f(x)' when it runs along 'x', or
  'x == g(y)' when it runs along 'y'.

  How it is sampled
  -----------------

  The function is computed at every pixel across the canvas (every
  second one while something moves). Where two points lie more than a
  few pixels apart, a point is put between them, a few times over, so
  steep parts are smooth. Where two points lie more than a canvas apart,
  the point between them tells whether the curve rises through or jumps:
  if it lies between them the curve is steep, otherwise the function
  jumps there, as 'tan' does, and the curve is broken. Where the function
  has no value, as 'sqrt(x)' left of 0, nothing is drawn.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Curve'
  #  How many times points are put between points, at most.
  ROUNDS = 4
  #  How far apart, in pixels, two points may lie unrefined.
  SMOOTH = 2.5
  #  The most points a curve gets.
  MOST = 16000

  #  Fallback Variables

  #  Private Variables
  __curve_formula__ = None
  #  The variable the curve runs along, 'x' or 'y'.
  __curve_along__ = 'x'

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormula(self) -> Formula:
    """Gives the formula of the function."""
    return self.__curve_formula__

  def getAlong(self) -> str:
    """Gives the variable the curve runs along: 'x' or 'y'."""
    return self.__curve_along__

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the formula of the function."""
    return (self.__curve_formula__,)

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

  def __init__(self, formula: Formula, along: str = 'x') -> None:
    """
    The curve of a formula, along 'x' or 'y'.

    Raises
    ------

    TypeException
      The formula is not a 'Formula'.
    ValueError
      'along' is neither 'x' nor 'y'.
    """
    if not isinstance(formula, Formula):
      raise TypeException('formula', formula, Formula)
    if along not in ('x', 'y'):
      infoSpec = """A curve runs along 'x' or 'y', not %r."""
      raise ValueError(infoSpec % (along,))
    self.__curve_formula__ = formula
    self.__curve_along__ = along

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _compute(self, values: Dict[str, float], ts: Any) -> Any:
    """Gives the function at points along the curve."""
    given = dict(values)
    given[self.__curve_along__] = ts
    found = self.__curve_formula__.evaluateReal(given)
    return self.fill(found, ts.shape)

  def sample(self, view: View, values: Dict[str, float], fast: bool,
             low: float, high: float) -> List[Piece]:
    """Gives the pieces of the curve between two values of the variable
    it runs along, in pixels of the canvas."""
    along = self.__curve_along__
    if along == 'x':
      length, toAlong = view.getWidth(), view.toScreenX
      toAcross, side = view.toScreenY, view.getHeight()
    else:
      length, toAlong = view.getHeight(), view.toScreenY
      toAcross, side = view.toScreenX, view.getWidth()
    pixels = abs(toAlong(high) - toAlong(low))
    count = max(2, int(pixels / (2.0 if fast else 1.0)) + 1)
    ts = np.linspace(low, high, count)
    fs = self._compute(values, ts)
    for _ in range(1 if fast else self.ROUNDS):
      if len(ts) > self.MOST:
        break
      screen = toAcross(fs)
      finite = np.isfinite(screen)
      pair = finite[:-1] & finite[1:]
      edge = finite[:-1] != finite[1:]
      jump = np.abs(np.diff(np.where(finite, screen, 0.0)))
      need = (pair & (jump > self.SMOOTH)) | edge
      if not need.any():
        break
      middle = (ts[:-1] + ts[1:])[need] / 2.0
      ts = np.concatenate((ts, middle))
      fs = np.concatenate((fs, self._compute(values, middle)))
      order = np.argsort(ts, kind='stable')
      ts, fs = ts[order], fs[order]
    screen = toAcross(fs)
    finite = np.isfinite(screen) & (np.abs(screen) < 1.0e7)
    breaks = self._findJumps(values, ts, fs, screen, finite, side)
    shown = np.clip(screen, -10.0 * side, 11.0 * side)
    if along == 'x':
      return self.splitPieces(toAlong(ts), shown, finite, breaks)
    return self.splitPieces(shown, toAlong(ts), finite, breaks)

  def _findJumps(self, values: Dict[str, float], ts: Any, fs: Any,
                 screen: Any, finite: Any, side: float) -> Any:
    """Gives where the function jumps between two points more than a
    canvas apart: where the point between them does not lie between
    them."""
    breaks = np.zeros(max(0, len(ts) - 1), dtype=bool)
    if len(ts) < 2:
      return breaks
    pair = finite[:-1] & finite[1:]
    far = pair & (np.abs(np.diff(np.where(finite, screen, 0.0))) > side)
    if not far.any():
      return breaks
    places = np.nonzero(far)[0]
    middle = self._compute(values, (ts[places] + ts[places + 1]) / 2.0)
    first, second = fs[places], fs[places + 1]
    inside = (middle >= np.minimum(first, second)) & (
        middle <= np.maximum(first, second))
    breaks[places] = ~inside
    return breaks

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def describe(self, values: Dict[str, float]) -> str:
    """Says which way the curve runs."""
    if self.__curve_along__ == 'x':
      return 'Curve y = f(x)'
    return 'Curve x = g(y)'

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws the curve."""
    painter.setPen(self.createPen(color, self.LINE_WIDTH))
    self.drawLines(painter, data)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the path of the curve across the whole canvas."""
    if self.__curve_along__ == 'x':
      low, high = view.getLeft(), view.getRight()
    else:
      low, high = view.getBottom(), view.getTop()
    pieces = self.sample(view, values, fast, low, high)
    return self.createPiecesPath(pieces)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
