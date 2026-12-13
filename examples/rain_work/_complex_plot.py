"""ComplexPlot draws 'z == F(s)': a complex function of the plane, each
point colored by the value the function has there."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import time
from typing import TYPE_CHECKING

import numpy as np

from worktoy.waitaminute import TypeException

from ._formula import Formula
from ._gpu import Gpu
from ._plot import Plot
from ._style_option import StyleOption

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
    the colors at their fullest where '|z|' is 1. It follows a power of
    '|z|', the option 'Softness': below 1, a function that grows fast
    keeps its colors over more of the plane.
  - Bands: within each doubling of '|z|' the color darkens a little
    and brightens again, so the lines where '|z|' is a power of 2 show.

  The options
  -----------

  The dialog of the line sets them, see 'OPTIONS' and 'OptionsDialog':

  - 'Scheme': 'Rainbow', as above; 'Phase only', the hue alone, at
    even lightness; 'Modulus only', the lightness alone, in grays; and
    'Tiles of Re z and Im z', the rainbow over tiles where the real and
    the imaginary part of 'z' pass whole multiples of 'Side of a tile',
    which shows how the map bends a square grid.
  - 'Bands of |z|': none, or at each power of 2, of e or of 10.
  - 'Rays of arg z': none, or dark rays where the angle of 'z' is a
    multiple of a 6th, 12th or 24th of a turn.
  - 'Softness' and 'Saturation': the power the lightness follows, and
    how strong the colors are.

  Where 'F' has no value, the point is gray. A zero shows as every
  color meeting in a black point; turning round it, the colors go round
  once for a simple zero, twice for a double one.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def colorize(values: Any, style: Dict[str, Any]) -> Tuple[Any, Any, Any]:
    """Gives the red, green and blue, from 0 to 1, of complex values, in
    a style of the options of the class: of a numpy array with numpy,
    of a tensor of torch on its card."""
    space = Plot.findSpace(values)
    size = abs(values)
    with np.errstate(all='ignore'):
      hue = (space.angle(values) / (2.0 * math.pi)) % 1.0
      light = 2.0 / math.pi * space.arctan(size ** style['softness'])
    known = space.isfinite(hue) & space.isfinite(light)
    poles = space.isinf(size)
    scheme = style['scheme']
    saturation = style['saturation']
    if scheme == 'Phase only':
      light = space.full_like(light, 0.5)
    elif scheme == 'Modulus only':
      saturation = 0.0
    elif scheme == 'Tiles of Re z and Im z':
      side = style['tile']
      with np.errstate(all='ignore'):
        tiles = (space.floor(space.real(values) / side)
                 + space.floor(space.imag(values) / side)) % 2.0
      light = light * space.where(tiles == 0.0, 1.0, 0.72)
    base = ComplexPlot.BAND_BASES[style['bands']]
    if base is not None:
      with np.errstate(all='ignore'):
        bands = (space.log(size) / math.log(base)) % 1.0
      bands = space.where(space.isfinite(bands), bands, 1.0)
      light = light * (0.82 + 0.18 * bands)
    rays = ComplexPlot.RAY_COUNTS[style['rays']]
    if rays:
      sector = (space.where(known, hue, 0.0) * rays) % 1.0
      edge = space.minimum(sector, 1.0 - sector)
      light = light * (1.0 - 0.5 * space.exp(-(edge / 0.035) ** 2))
    light = space.where(poles, 1.0, light)
    red, green, blue = Plot.hslToRgb(space.where(known, hue, 0.0), light,
                                     saturation, space)
    shown = known | poles
    return (space.where(shown, red, 0.5), space.where(shown, green, 0.5),
            space.where(shown, blue, 0.5))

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
  #  The bases of the bands of '|z|', and the numbers of rays of the
  #  angle, by the choices of their options.
  BAND_BASES = {'None': None, 'Doubling': 2.0, 'Powers of e': math.e,
                'Tenfold': 10.0}
  RAY_COUNTS = {'None': 0, '6': 6, '12': 12, '24': 24}
  #  The options of the look; see the class.
  OPTIONS = (
      StyleOption('scheme', 'Scheme', 'Rainbow', choices=(
          'Rainbow', 'Phase only', 'Modulus only',
          'Tiles of Re z and Im z')),
      StyleOption('bands', 'Bands of |z|', 'Doubling',
                  choices=('None', 'Doubling', 'Powers of e', 'Tenfold')),
      StyleOption('rays', 'Rays of arg z', 'None',
                  choices=('None', '6', '12', '24')),
      StyleOption('softness', 'Softness', 0.5, bounds=(0.05, 1.5),
                  digits=2),
      StyleOption('saturation', 'Saturation', 0.9, bounds=(0.0, 1.0),
                  digits=2),
      StyleOption('tile', 'Side of a tile', 1.0, bounds=(0.05, 10.0),
                  digits=2),
  )
  #  The side of a pixel of the coloring, in pixels, and while fast.
  GAP = 1.0
  FAST_GAP = 3.0
  #  The fewest points computed on the graphics card; fewer, as the one
  #  point under the mouse, are not worth the trip.
  LEAST_GPU = 4096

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

  def _usesCard(self, count: int) -> bool:
    """Tells whether as many values compute on the graphics card: where
    'Gpu' is enabled and they are 'LEAST_GPU' or more."""
    return Gpu.isEnabled() and count >= self.LEAST_GPU

  def _computeOnCard(self, values: Dict[str, float], s: Any) -> Any:
    """Gives 'z' at values of 's' as a complex tensor on the graphics
    card, where it stays to be colored; see 'compute'."""
    torch = Gpu.getTorch()
    given = {name: Gpu.toTensor(float(value))
             for name, value in values.items()}
    given['s'] = Gpu.toCard(s)
    found = self.__map_formula__.evaluate(given, gpu=True)
    if not torch.is_tensor(found):
      found = Gpu.toTensor(complex(found))
    return found.to(torch.complex128).expand(given['s'].shape)

  def computeMap(self, values: Dict[str, float], s: Any) -> Any:
    """Gives 'z' at values of 's' as a numpy array: computed on the
    graphics card where 'Gpu' is enabled and the values are many, with
    numpy otherwise. A plain map takes about as long either way; a heavy
    one, as zeta, is many times faster on the card."""
    if self._usesCard(np.size(s)):
      return Gpu.toArray(self._computeOnCard(values, s))
    given = dict(values)
    given['s'] = np.asarray(s, dtype=np.complex128)
    found = self.__map_formula__.evaluate(given)
    return np.array(np.broadcast_to(
        np.asarray(found, dtype=np.complex128), np.shape(s)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getStyleOptions(self) -> Tuple[StyleOption, ...]:
    """Gives the options of the look; see the class."""
    return self.OPTIONS

  def getLegendMark(self) -> str:
    """A picture of colors is a strip of colors in the legend."""
    return 'colors'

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
    self.drawPicture(painter, image, gap)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the coloring as a picture, and the side of its pixels. On
    the graphics card, the values are colored there too, and only the
    finished pixels come back."""
    gap = self.choosePixel(view, fast)
    began = time.perf_counter()
    xs, ys = view.createGrid(gap)
    if self._usesCard(xs.size):
      z = self._computeOnCard(values, xs + 1j * ys)
    else:
      z = self.computeMap(values, xs + 1j * ys)
    red, green, blue = self.colorize(z, self.readStyle(extra))
    image = self.createImage(red, green, blue, 1.0)
    self.notePixelCost(time.perf_counter() - began, xs.size)
    return image, gap

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
