"""SlopePlot draws 'F(x, y, dy/dx) == 0': a direction field, the slopes
an equation allows at each point, and the solution curves through the
points the user clicked."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtGui import QColor

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Tuple

  from cutienator.QtGui import QPainter

  from ._view import View



class SlopePlot(Plot):
  """
  A direction field: at points of a grid across the canvas, a short line
  of each slope 'dy/dx' the equation allows there.

  Two forms
  ---------

  - 'dy/dx == g(x, y)' gives one slope at each point, 'g' itself.
  - Any other equation in 'dy/dx', as '(dy/dx)**2 == x', may allow no
    slope at a point, or several. They are found at each point by trying
    'ANGLES' directions from straight down to straight up: where the
    difference of the sides changes sign between two directions, the
    slope between them is found by halving, 'HALVINGS' times. A change
    of sign across a pole is dropped, as 'ImplicitPlot' drops it.

  Steep slopes
  ------------

  A direction of angle 'a' has the slope 'tan(a)', which is infinite
  straight up. So a difference as 'y*dy/dx + sin(x)' has a pole there,
  and where 'y' is near 0 its root lies right beside the pole, and the
  two changes of sign undo each other: no slope would be found, and a
  curve would stop where it turns straight up. The difference is
  therefore multiplied by 'cos(a)' to the power it grows with the
  slope, which '_findDegree' finds: 'y*sin(a) + sin(x)*cos(a)' has no
  pole. For an equation that is a polynomial in 'dy/dx', this removes
  the pole exactly, and adds no root.

  Solution curves
  ---------------

  A click on the plane gives the line a seed. From each seed, a curve
  follows the field both ways, 'STEP' pixels a step, by Heun's method:
  a step along the direction where it is, then along the average of
  that and the direction where that step ends. A seed with several
  slopes starts a curve on each. All curves are followed at once, as
  arrays of numpy, so a step costs about the same for one or for many.
  The two curves of a seed stop where they meet, as on a closed orbit.

  Where the field allows several slopes, a curve keeps to the one
  nearest its own direction, so it follows one branch: the directions
  'NEAR' radians either side of it are tried, 'NEAR_ANGLES' of them,
  and where the sign changes nearest the middle, the slope is found by
  'REFINES' rounds of the rule of false position (where the line
  between the two values crosses zero). A curve ends where it leaves
  the canvas, where the field has no slope near its direction, or where
  it would turn sharply, as at a singular point.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Direction field'
  #  The pixels between two points of the field, and while fast.
  GAP = 30.0
  FAST_GAP = 40.0
  #  Half the length of a line of the field, in pixels.
  HALF_LINE = 10.0
  #  How many directions are tried, and how often a slope is halved.
  ANGLES = 48
  HALVINGS = 12
  #  The pixels of a step of a solution curve, and while fast.
  STEP = 2.5
  FAST_STEP = 6.0
  #  How far either side of its direction a curve looks for its slope,
  #  in radians, how many directions it tries, and how often the slope
  #  found is refined.
  NEAR = 0.5
  NEAR_ANGLES = 9
  REFINES = 3
  #  The highest power of the slope '_findDegree' gives.
  DEGREES = 4
  #  The least agreement of the two directions of a step: the cosine of
  #  the sharpest turn a curve takes.
  LEAST_TURN = 0.8

  #  Fallback Variables

  #  Private Variables
  __left_formula__ = None
  __right_formula__ = None
  #  The formula of the slope, where the line is 'dy/dx == g(x, y)'.
  __slope_formula__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the left and the right side."""
    return self.__left_formula__, self.__right_formula__

  def isExplicit(self) -> bool:
    """Tells whether the line is 'dy/dx == g(x, y)'."""
    return self.__slope_formula__ is not None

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

  def __init__(self, left: Formula, right: Formula) -> None:
    """
    The direction field of an equation in 'x', 'y' and 'dydx'.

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
    for bare, other in ((left, right), (right, left)):
      if bare.isName('dydx') and 'dydx' not in other.getNames():
        self.__slope_formula__ = other

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _computeDifference(self, values: Dict[str, float], xs: Any,
                         ys: Any, slopes: Any) -> Any:
    """Gives the left side less the right side at points and slopes."""
    given = dict(values)
    given['x'], given['y'], given['dydx'] = xs, ys, slopes
    left = self.__left_formula__.evaluateReal(given)
    right = self.__right_formula__.evaluateReal(given)
    shape = np.broadcast_shapes(np.shape(xs), np.shape(slopes))
    return self.fill(left - right, shape)

  def _findDegree(self, values: Dict[str, float], xs: Any,
                  ys: Any) -> Any:
    """Gives how the difference of the sides grows with the slope at
    points: the power of the slope it grows like, from 0 to 'DEGREES',
    as 2 for '(dy/dx)**2 == x'; 0 where it does not grow so."""
    small = self._computeDifference(values, xs, ys, 1.0e4)
    large = self._computeDifference(values, xs, ys, 1.0e8)
    with np.errstate(all='ignore'):
      power = np.log(np.abs(large) / np.abs(small)) / np.log(1.0e4)
    power = np.where(np.isfinite(power), np.round(power), 0.0)
    return np.clip(power, 0.0, float(self.DEGREES))

  def _computeTurned(self, values: Dict[str, float], xs: Any, ys: Any,
                     angles: Any, degree: Any) -> Any:
    """Gives the difference of the sides at points and the slopes of
    directions, times the cosine of the direction to the power of the
    degree; see the class."""
    found = self._computeDifference(values, xs, ys, np.tan(angles))
    return found * np.cos(angles) ** degree

  def findSlopes(self, values: Dict[str, float], xs: Any,
                 ys: Any) -> Tuple[Any, Any]:
    """Gives the slopes the field allows at points, as which point each
    belongs to and the slope."""
    xs, ys = np.ravel(xs), np.ravel(ys)
    if self.__slope_formula__ is not None:
      given = dict(values)
      given['x'], given['y'] = xs, ys
      slopes = self.fill(self.__slope_formula__.evaluateReal(given),
                         xs.shape)
      kept = np.isfinite(slopes)
      return np.nonzero(kept)[0], slopes[kept]
    degree = self._findDegree(values, xs, ys)
    angles = np.linspace(-math.pi / 2.0, math.pi / 2.0, self.ANGLES)
    found = self._computeTurned(values, xs[:, None], ys[:, None],
                                angles[None, :], degree[:, None])
    first, second = found[:, :-1], found[:, 1:]
    crossed = np.isfinite(first) & np.isfinite(second) & (
        (first > 0.0) != (second > 0.0))
    points, places = np.nonzero(crossed)
    if not len(points):
      return points, np.zeros(0)
    low, high = angles[places], angles[places + 1]
    lowValue = first[points, places]
    for _ in range(self.HALVINGS):
      middle = (low + high) / 2.0
      value = self._computeTurned(values, xs[points], ys[points],
                                  middle, degree[points])
      same = (value > 0.0) == (lowValue > 0.0)
      low = np.where(same, middle, low)
      lowValue = np.where(same, value, lowValue)
      high = np.where(same, high, middle)
    middle = (low + high) / 2.0
    value = self._computeTurned(values, xs[points], ys[points], middle,
                                degree[points])
    largest = np.maximum(np.abs(first[points, places]),
                         np.abs(second[points, places]))
    with np.errstate(all='ignore'):
      kept = np.isfinite(value) & (np.abs(value) <= largest)
    return points[kept], np.tan(middle[kept])

  def _findField(self, view: View, values: Dict[str, float],
                 gap: float) -> Any:
    """Gives the short lines of the field, a row of four pixels each."""
    xs, ys = view.createGrid(gap)
    xs, ys = np.ravel(xs), np.ravel(ys)
    points, slopes = self.findSlopes(values, xs, ys)
    across, down = view.toScreenX(xs[points]), view.toScreenY(ys[points])
    length = np.hypot(1.0, slopes)
    stepX, stepY = self.HALF_LINE / length, -self.HALF_LINE * slopes / (
        length)
    return np.stack((across - stepX, down - stepY, across + stepX,
                     down + stepY), axis=1)

  def _findDirections(self, values: Dict[str, float], xs: Any, ys: Any,
                      headX: Any, headY: Any) -> Tuple[Any, Any, Any]:
    """Gives the direction of the field at points, of length one and
    each nearest a heading, and whether the field has one there."""
    if self.__slope_formula__ is None:
      alongX, alongY, found = self._findNear(values, xs, ys, headX, headY)
    else:
      given = dict(values)
      given['x'], given['y'] = xs, ys
      slopes = self.fill(self.__slope_formula__.evaluateReal(given),
                         np.shape(xs))
      found = np.isfinite(slopes)
      slopes = np.where(found, slopes, 0.0)
      length = np.hypot(1.0, slopes)
      alongX, alongY = 1.0 / length, slopes / length
    back = alongX * headX + alongY * headY < 0.0
    return (np.where(back, -alongX, alongX),
            np.where(back, -alongY, alongY), found)

  def _findNear(self, values: Dict[str, float], xs: Any, ys: Any,
                headX: Any, headY: Any) -> Tuple[Any, Any, Any]:
    """Gives the direction the equation allows at points nearest a
    heading, searched within 'NEAR' radians either side of it, and
    whether there is one; see the class."""
    count = len(xs)
    rows = np.arange(count)
    center = np.arctan2(headY, headX)
    offsets = np.linspace(-self.NEAR, self.NEAR, self.NEAR_ANGLES)
    angles = center[:, None] + offsets[None, :]
    degree = self._findDegree(values, xs, ys)
    found = self._computeTurned(values, xs[:, None], ys[:, None], angles,
                                degree[:, None])
    first, second = found[:, :-1], found[:, 1:]
    crossed = np.isfinite(first) & np.isfinite(second) & (
        (first > 0.0) != (second > 0.0))
    middle = (self.NEAR_ANGLES - 2) / 2.0
    distance = np.abs(np.arange(self.NEAR_ANGLES - 1) - middle)
    score = np.where(crossed, distance[None, :], np.inf)
    place = np.argmin(score, axis=1)
    has = np.isfinite(score[rows, place])
    low, high = angles[rows, place], angles[rows, place + 1]
    lowValue, highValue = first[rows, place], second[rows, place]
    largest = np.maximum(np.abs(lowValue), np.abs(highValue))
    value = lowValue
    for _ in range(self.REFINES):
      with np.errstate(all='ignore'):
        share = np.clip(lowValue / (lowValue - highValue), 0.02, 0.98)
      share = np.where(np.isfinite(share), share, 0.5)
      angle = low + share * (high - low)
      value = self._computeTurned(values, xs, ys, angle, degree)
      same = (value > 0.0) == (lowValue > 0.0)
      low, lowValue = np.where(same, angle, low), np.where(
          same, value, lowValue)
      high, highValue = np.where(same, high, angle), np.where(
          same, highValue, value)
    with np.errstate(all='ignore'):
      share = np.clip(lowValue / (lowValue - highValue), 0.0, 1.0)
      has = has & np.isfinite(value) & (np.abs(value) <= largest)
    angle = low + np.where(np.isfinite(share), share, 0.5) * (high - low)
    return np.cos(angle), np.sin(angle), has

  def traceCurves(self, view: View, values: Dict[str, float], fast: bool,
                  seeds: Tuple[Tuple[float, float], ...]) -> List[Any]:
    """Gives the solution curves through seeds, as pieces of lines in
    pixels: two for each slope the field allows at a seed, followed all
    at once, as arrays of numpy; see the class."""
    if not seeds:
      return []
    seedX = np.array([seed[0] for seed in seeds], dtype=float)
    seedY = np.array([seed[1] for seed in seeds], dtype=float)
    points, slopes = self.findSlopes(values, seedX, seedY)
    if not len(points):
      return []
    signs = np.tile(np.array([1.0, -1.0]), len(points))
    angles = np.repeat(np.arctan(slopes), 2)
    xs, ys = np.repeat(seedX[points], 2), np.repeat(seedY[points], 2)
    headX, headY = signs * np.cos(angles), signs * np.sin(angles)
    pixels = self.FAST_STEP if fast else self.STEP
    step = pixels / view.getUnit()
    wide = view.getRight() - view.getLeft()
    high = view.getTop() - view.getBottom()
    left, right = view.getLeft() - 0.1 * wide, view.getRight() + 0.1 * wide
    bottom, top = view.getBottom() - 0.1 * high, view.getTop() + 0.1 * high
    tracks = [([x], [y]) for x, y in zip(xs.tolist(), ys.tolist())]
    active = np.ones(len(xs), dtype=bool)
    partner = np.arange(len(xs)) ^ 1
    for count in range(int(4.0 * (view.getWidth() + view.getHeight()) / (
        pixels))):
      index = np.nonzero(active)[0]
      if not len(index):
        break
      x, y = xs[index], ys[index]
      firstX, firstY, firstFound = self._findDirections(
          values, x, y, headX[index], headY[index])
      secondX, secondY, secondFound = self._findDirections(
          values, x + step * firstX, y + step * firstY, firstX, firstY)
      agree = firstX * secondX + firstY * secondY
      moving = firstFound & secondFound & (agree >= self.LEAST_TURN)
      newX = x + step * (firstX + secondX) / 2.0
      newY = y + step * (firstY + secondY) / 2.0
      inside = (newX >= left) & (newX <= right) & (newY >= bottom) & (
          newY <= top)
      moved = index[moving]
      xs[moved], ys[moved] = newX[moving], newY[moving]
      headX[moved], headY[moved] = secondX[moving], secondY[moving]
      for tracer, x1, y1 in zip(moved.tolist(), newX[moving].tolist(),
                                newY[moving].tolist()):
        tracks[tracer][0].append(x1)
        tracks[tracer][1].append(y1)
      active[index[~(moving & inside)]] = False
      if count > 10:
        self._closeLoops(xs, ys, active, partner, step, tracks)
    return [(view.toScreenX(np.array(trackX)),
             view.toScreenY(np.array(trackY)))
            for trackX, trackY in tracks if len(trackX) > 1]

  @staticmethod
  def _closeLoops(xs: Any, ys: Any, active: Any, partner: Any,
                  step: float, tracks: List[Any]) -> None:
    """Stops the two curves of a seed where they meet, as on a closed
    orbit, each having gone half way round; the gap between them is
    closed."""
    both = active & active[partner]
    near = np.hypot(xs - xs[partner], ys - ys[partner]) < 2.0 * step
    for tracer in np.nonzero(both & near)[0].tolist():
      other = int(partner[tracer])
      if active[tracer] and active[other]:
        tracks[tracer][0].append(float(xs[other]))
        tracks[tracer][1].append(float(ys[other]))
        active[tracer] = active[other] = False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def describe(self, values: Dict[str, float]) -> str:
    """Names the form of the field, and says how to add curves."""
    if self.isExplicit():
      return 'Direction field dy/dx = g(x, y); click to add a curve'
    return 'Direction field F(x, y, dy/dx) = 0; click to add a curve'

  def takesSeeds(self) -> bool:
    """A click on the plane gives the field a seed."""
    return True

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws the field, thin and a little faded, and the solution
    curves."""
    field, curves = data
    faded = QColor(color.red(), color.green(), color.blue(), 170)
    painter.setPen(self.createPen(faded, 1.3))
    self.drawLines(painter, field)
    painter.setPen(self.createPen(color, self.LINE_WIDTH))
    self.drawLines(painter, curves)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the path of the field, and the path of the solution curves
    through the seeds of 'extra'."""
    field = self._findField(view, values,
                            self.FAST_GAP if fast else self.GAP)
    curves = self.traceCurves(view, values, fast, extra[1])
    return (self.createSegmentsPath(field),
            self.createPiecesPath(curves))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
