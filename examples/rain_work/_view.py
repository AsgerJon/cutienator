"""View is the part of the plane RainWork shows: where its middle is, how
many pixels one unit is, and how large the canvas is."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Tuple


class View:
  """
  A view of the plane on a canvas, which never changes: moving or
  zooming gives a new view. Both axes have the same scale, so a circle
  looks round and a slope of 1 is drawn at 45 degrees.

  Points of the canvas are pixels, from the top left corner, with 'down'
  growing downwards; points of the plane are 'x' and 'y', with 'y'
  growing upwards. 'toScreenX' and its kin turn numbers and numpy
  arrays alike.

  A view drawn into a picture finer than the canvas, as a frame of
  'Emma' at a resolution of its own, has a density: how many pixels of
  the picture one pixel of the canvas is across. The view still counts
  in pixels of the canvas, the painter scaled by the density, so text
  and lines keep their size; a plot computing a picture computes it a
  pixel of the picture apart, see 'Plot.choosePixel'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findStep(least: float) -> float:
    """Gives the smallest round step, 1, 2 or 5 times a power of ten,
    not below a length."""
    power = 10.0 ** math.floor(math.log10(least))
    for factor in (1.0, 2.0, 5.0, 10.0):
      if factor * power >= least:
        return factor * power
    return 10.0 * power

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How many pixels one unit is at least and at most; at the most, a
  #  pixel is still many times the step between numbers of numpy near
  #  the middle of a fractal.
  UNIT_RANGE = (1.0e-6, 1.0e13)
  #  The fewest pixels between two lines of the grid.
  GRID_GAP = 80.0

  #  Fallback Variables

  #  Private Variables
  __center_x__ = 0.0
  __center_y__ = 0.0
  __view_unit__ = 60.0
  __view_width__ = 1
  __view_height__ = 1
  __pixel_density__ = 1.0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCenter(self) -> Tuple[float, float]:
    """Gives the point of the plane in the middle of the canvas."""
    return self.__center_x__, self.__center_y__

  def getUnit(self) -> float:
    """Gives how many pixels one unit of the plane is."""
    return self.__view_unit__

  def getWidth(self) -> int:
    """Gives the width of the canvas, in pixels."""
    return self.__view_width__

  def getHeight(self) -> int:
    """Gives the height of the canvas, in pixels."""
    return self.__view_height__

  def getDensity(self) -> float:
    """Gives how many pixels of the picture drawn one pixel of the
    canvas is across: 1 on the canvas itself."""
    return self.__pixel_density__

  def getLeft(self) -> float:
    """Gives the 'x' at the left edge."""
    return self.toMathX(0.0)

  def getRight(self) -> float:
    """Gives the 'x' at the right edge."""
    return self.toMathX(float(self.__view_width__))

  def getBottom(self) -> float:
    """Gives the 'y' at the bottom edge."""
    return self.toMathY(float(self.__view_height__))

  def getTop(self) -> float:
    """Gives the 'y' at the top edge."""
    return self.toMathY(0.0)

  def getKey(self) -> Tuple[float, ...]:
    """Gives what tells two views apart, for what is kept of a plot
    drawn in one."""
    return (self.__center_x__, self.__center_y__, self.__view_unit__,
            self.__view_width__, self.__view_height__,
            self.__pixel_density__)

  def getGridStep(self) -> float:
    """Gives the step between two lines of the grid, round, and so that
    they are at least 'GRID_GAP' pixels apart."""
    return self.findStep(self.GRID_GAP / self.__view_unit__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __eq__(self, other: Any) -> bool:
    """Two views are the same where they show the same."""
    if not isinstance(other, View):
      return NotImplemented
    return self.getKey() == other.getKey()

  def __hash__(self) -> int:
    """Hashes what tells two views apart."""
    return hash(self.getKey())

  def __repr__(self) -> str:
    """Gives the view as code would make it."""
    return 'View(%r, %r, %r, %r, %r, %r)' % self.getKey()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, centerX: float, centerY: float, unit: float,
               width: int, height: int, density: float = 1.0) -> None:
    """
    A view of a middle, a unit in pixels, a canvas size, and the
    density of the picture drawn, 1 for the canvas itself.

    Raises
    ------

    ValueError
      The unit or the density is not a positive finite number, or the
      middle is not finite.
    """
    for name, value in (('centerX', centerX), ('centerY', centerY),
                        ('unit', unit), ('density', density)):
      if not math.isfinite(value):
        infoSpec = """The %s of a view must be finite, not %r."""
        raise ValueError(infoSpec % (name, value))
    for name, value in (('unit', unit), ('density', density)):
      if value <= 0.0:
        infoSpec = """The %s of a view must be positive, not %r."""
        raise ValueError(infoSpec % (name, value))
    self.__pixel_density__ = float(density)
    low, high = self.UNIT_RANGE
    self.__center_x__ = float(centerX)
    self.__center_y__ = float(centerY)
    self.__view_unit__ = min(high, max(low, float(unit)))
    self.__view_width__ = max(1, int(width))
    self.__view_height__ = max(1, int(height))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toScreenX(self, x: Any) -> Any:
    """Gives the pixel across of an 'x'."""
    unit = self.__view_unit__
    return (x - self.__center_x__) * unit + self.__view_width__ / 2.0

  def toScreenY(self, y: Any) -> Any:
    """Gives the pixel down of a 'y'."""
    unit = self.__view_unit__
    return self.__view_height__ / 2.0 - (y - self.__center_y__) * unit

  def toMathX(self, across: Any) -> Any:
    """Gives the 'x' of a pixel across."""
    half = self.__view_width__ / 2.0
    return self.__center_x__ + (across - half) / self.__view_unit__

  def toMathY(self, down: Any) -> Any:
    """Gives the 'y' of a pixel down."""
    half = self.__view_height__ / 2.0
    return self.__center_y__ - (down - half) / self.__view_unit__

  def createGrid(self, gap: float) -> Tuple[Any, Any]:
    """Gives the points of the plane at every 'gap' pixels across and
    down, the first half a gap in, as two arrays of a row per line."""
    across = np.arange(gap / 2.0, self.__view_width__ + gap / 2.0, gap)
    down = np.arange(gap / 2.0, self.__view_height__ + gap / 2.0, gap)
    xs, ys = np.meshgrid(self.toMathX(across), self.toMathY(down))
    return xs, ys

  def findGridLines(self, step: float) -> Tuple[List[float],
                                                List[float]]:
    """Gives the 'x' of each line of the grid across the canvas, and
    the 'y' of each line along it, at a step."""
    found = []
    for low, high in ((self.getLeft(), self.getRight()),
                      (self.getBottom(), self.getTop())):
      first = math.ceil(low / step)
      last = math.floor(high / step)
      found.append([index * step for index in range(first, last + 1)])
    return found[0], found[1]

  def moved(self, across: float, down: float) -> View:
    """Gives the view moved as the mouse drags the plane: by pixels
    across and down."""
    unit = self.__view_unit__
    return View(self.__center_x__ - across / unit,
                self.__center_y__ + down / unit, unit,
                self.__view_width__, self.__view_height__,
                self.__pixel_density__)

  def zoomed(self, factor: float, across: float, down: float) -> View:
    """Gives the view zoomed by a factor, the point of the plane under
    a pixel staying under it."""
    x, y = self.toMathX(across), self.toMathY(down)
    low, high = self.UNIT_RANGE
    unit = min(high, max(low, self.__view_unit__ * factor))
    half = (self.__view_width__ / 2.0, self.__view_height__ / 2.0)
    return View(x - (across - half[0]) / unit,
                y + (down - half[1]) / unit, unit,
                self.__view_width__, self.__view_height__,
                self.__pixel_density__)

  def resized(self, width: int, height: int) -> View:
    """Gives the view on a canvas of another size, the same middle."""
    return View(self.__center_x__, self.__center_y__, self.__view_unit__,
                width, height, self.__pixel_density__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
