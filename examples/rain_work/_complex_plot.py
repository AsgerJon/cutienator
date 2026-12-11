"""ComplexPlot draws 'z == F(s)': a complex function of the plane, each
point colored by the value the function has there."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import QRectF

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._plot import Plot

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from cutienator.QtGui import QColor, QPainter

  from ._view import View


class ComplexPlot(Plot):
  """
  A complex map 'z == F(s)'. The plane is the plane of 's', 'x' its
  real part and 'y' its imaginary part, and each point is colored by
  'z' there, so the four real numbers of 's' and 'z' show at once
  ('domain coloring').

  The colors
  ----------

  - The hue is the angle of 'z': red where 'z' is positive and real,
    then yellow, green, cyan where it is negative, blue, magenta, and
    red again, as the angle goes round.
  - The lightness is the size of 'z': black at a zero, white at a pole,
    the colors at their fullest where '|z|' is 1. It follows the square
    root of '|z|' ('SOFTNESS'), so a function that grows fast keeps its
    colors over more of the plane.
  - Bands: within each doubling of '|z|' the color darkens a little
    and brightens again, so the lines where '|z|' is a power of 2 show.

  Where 'F' has no value, the point is gray. A zero shows as every
  color meeting in a black point; turning round it, the colors go round
  once for a simple zero, twice for a double one.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def colorize(values: Any) -> Tuple[Any, Any, Any]:
    """Gives the red, green and blue, from 0 to 1, of complex values, as
    the class tells."""
    size = np.abs(values)
    with np.errstate(all='ignore'):
      hue = (np.angle(values) / (2.0 * math.pi)) % 1.0
      light = 2.0 / math.pi * np.arctan(size ** ComplexPlot.SOFTNESS)
      bands = np.log2(size) % 1.0
    known = np.isfinite(hue) & np.isfinite(light)
    poles = np.isinf(size)
    bands = np.where(np.isfinite(bands), bands, 1.0)
    light = light * (0.82 + 0.18 * bands)
    light = np.where(poles, 1.0, light)
    chroma = (1.0 - np.abs(2.0 * light - 1.0)) * 0.9
    sector = np.where(known, hue, 0.0) * 6.0
    second = chroma * (1.0 - np.abs(sector % 2.0 - 1.0))
    zero = np.zeros_like(chroma)
    place = np.floor(sector).astype(int) % 6
    red = np.choose(place, (chroma, second, zero, zero, second, chroma))
    green = np.choose(place, (second, chroma, chroma, second, zero, zero))
    blue = np.choose(place, (zero, zero, second, chroma, chroma, second))
    base = light - chroma / 2.0
    gray = 0.5
    return (np.where(known | poles, red + base, gray),
            np.where(known | poles, green + base, gray),
            np.where(known | poles, blue + base, gray))

  @staticmethod
  def formatComplex(value: complex) -> str:
    """Gives a complex number as 'a + bi', in few digits."""
    if not (math.isfinite(value.real) and math.isfinite(value.imag)):
      return 'no value' if math.isnan(abs(value)) else 'infinite'
    sign = '-' if value.imag < 0.0 else '+'
    return '%.4g %s %.4gi' % (value.real, sign, abs(value.imag))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Complex map'
  #  The power of '|z|' the lightness follows: below 1, large values
  #  keep their colors longer before they fade to white.
  SOFTNESS = 0.5
  #  The side of a pixel of the coloring, in pixels, and while fast.
  GAP = 1.0
  FAST_GAP = 3.0

  #  Fallback Variables

  #  Private Variables
  __map_formula__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the formula of the map."""
    return (self.__map_formula__,)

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

  def __init__(self, formula: Formula) -> None:
    """
    The complex map of a formula of 's'.

    Raises
    ------

    TypeException
      The formula is not a 'Formula'.
    """
    if not isinstance(formula, Formula):
      raise TypeException('formula', formula, Formula)
    self.__map_formula__ = formula

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def computeMap(self, values: Dict[str, float], s: Any) -> Any:
    """Gives 'z' at values of 's'."""
    given = dict(values)
    given['s'] = np.asarray(s, dtype=np.complex128)
    found = self.__map_formula__.evaluate(given)
    return np.array(np.broadcast_to(
        np.asarray(found, dtype=np.complex128), np.shape(s)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def describe(self, values: Dict[str, float]) -> str:
    """Says how to read the colors."""
    return 'Complex map z = F(s): hue is arg z, light is |z|'

  def probe(self, x: float, y: float,
            values: Dict[str, float]) -> Optional[str]:
    """Gives 's' under the mouse and 'z' there, with its size and its
    angle."""
    s = complex(x, y)
    z = complex(self.computeMap(values, np.array([s]))[0])
    text = 's = %s   z = %s' % (self.formatComplex(s),
                                self.formatComplex(z))
    if math.isfinite(abs(z)):
      text += '   |z| = %.4g   arg z = %.1f°' % (
          abs(z), math.degrees(math.atan2(z.imag, z.real)))
    return text

  def drawUnder(self, painter: QPainter, view: View, data: Any,
                color: QColor) -> None:
    """Draws the coloring."""
    image, gap = data
    target = QRectF(0.0, 0.0, image.width() * gap, image.height() * gap)
    painter.drawImage(target, image)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the coloring as a picture, and the side of its pixels."""
    gap = self.FAST_GAP if fast else self.GAP
    xs, ys = view.createGrid(gap)
    z = self.computeMap(values, xs + 1j * ys)
    red, green, blue = self.colorize(z)
    return self.createImage(red, green, blue, 1.0), gap

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
