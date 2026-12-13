"""FractalPlot draws 'z == F(z, s)': an escape-time fractal, as the
Mandelbrot set 'z == z**2 + s', each point colored by how fast 'z'
flees when the map is repeated."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import os
import time
from concurrent.futures import ThreadPoolExecutor
from typing import TYPE_CHECKING

import numpy as np

from worktoy.waitaminute import TypeException

from ._complex_plot import ComplexPlot
from ._formula import Formula
from ._formula_error import FormulaError
from ._gpu import Gpu
from ._plot import Plot
from ._style_option import StyleOption

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from cutienator.QtGui import QColor, QPainter

  from ._view import View


class FractalPlot(Plot):
  """
  An escape-time fractal. The plane is the plane of 's'. At each point,
  'z' is put through the map again and again, 'z' becoming 'F(z, s)',
  until its size passes 'ESCAPE', or 'Iterations' times.

  Where 'z' starts
  ----------------

  - Where 'F' uses 's', as 'z == z**2 + s', 'z' starts at 0 and 's' is
    the point: the Mandelbrot set and its kin.
  - Where 'F' does not, as 'z == z**2 + (a + b*i)', 'z' starts at the
    point: the Julia set of that map, which parameters can move.

  The colors
  ----------

  A point where 'z' never flees is black: it belongs to the set. Any
  other point is colored by how many times the map ran before 'z' fled,
  counted smoothly, 'n + 1 - log(log|z| / log ESCAPE) / log d', so the
  colors flow without steps. 'd' is the degree of the map, how fast it
  grows: 2 for 'z**2 + s', 3 for 'z**3 + c'; 'findDegree' finds it. The
  count runs through the palette once every 'Stripes' times, shifted by
  'Shift'.

  The options
  -----------

  'Iterations', 'Palette' ('Ocean', 'Fire', 'Rainbow', 'Gray'),
  'Stripes' and 'Shift', set in the dialog of the line. Zoomed deep,
  more of the plane needs more iterations to show which points flee.

  'While playing' trades detail for motion: while a parameter plays,
  the picture is computed coarser, as coarse as it must to take at
  most 0.05 seconds a frame ('Smooth'), 0.15 ('Balanced') or 0.4
  ('Sharp'), and smoothed; see 'Plot.choosePixel'. When the playing
  stops, it is computed fine.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def paint(shares: Any, palette: str) -> Tuple[Any, Any, Any]:
    """Gives the red, green and blue, from 0 to 1, of places along a
    palette, from 0 to 1, which wraps round: of a numpy array with
    numpy, of a tensor of torch on its card."""
    space = Plot.findSpace(shares)
    if palette == 'Rainbow':
      return Plot.hslToRgb(shares, 0.55, 0.85, space)
    stops = FractalPlot.PALETTES[palette]
    places = [stop[0] for stop in stops]
    return tuple(Plot.interpolate(shares, places, [
        stop[1][part] / 255.0 for stop in stops], space)
                 for part in range(3))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KIND = 'Fractal'
  #  The size of 'z' it has fled at.
  ESCAPE = 256.0
  #  The threads a picture is computed on, leaving two cores to the
  #  rest of the machine, the most bands it is cut into, and the fewest
  #  points of a band; see 'countEscapes'.
  WORKERS = max(1, min(6, (os.cpu_count() or 2) - 2))
  BANDS = 48
  #  The size of 'z' the degree of a map is found at, and the highest
  #  degree; see 'findDegree'.
  FAR = 1.0e4
  MOST_DEGREE = 16
  LEAST_BAND = 16384
  #  The steps on the graphics card between two gatherings of the
  #  points still going; see '_countOnCard'.
  CARD_ROUND = 24
  #  The palettes but 'Rainbow', as places from 0 to 1 and colors; the
  #  first and the last color are the same, as a palette wraps round.
  PALETTES = {
      'Ocean': ((0.0, (0, 7, 100)), (0.16, (32, 107, 203)),
                (0.42, (237, 255, 255)), (0.6425, (255, 170, 0)),
                (0.8575, (0, 2, 0)), (1.0, (0, 7, 100))),
      'Fire': ((0.0, (12, 0, 0)), (0.3, (170, 20, 0)),
               (0.55, (255, 140, 0)), (0.78, (255, 240, 160)),
               (1.0, (12, 0, 0))),
      'Gray': ((0.0, (10, 10, 10)), (0.5, (245, 245, 245)),
               (1.0, (10, 10, 10))),
  }
  #  The options of the look; see the class.
  OPTIONS = (
      StyleOption('iterations', 'Iterations', 300, bounds=(10, 5000)),
      StyleOption('palette', 'Palette', 'Ocean',
                  choices=('Ocean', 'Fire', 'Rainbow', 'Gray')),
      StyleOption('stripes', 'Stripes', 40.0, bounds=(2.0, 500.0),
                  digits=1),
      StyleOption('shift', 'Shift', 0.0, bounds=(0.0, 1.0), digits=2),
      StyleOption('motion', 'While playing', 'Balanced',
                  choices=('Smooth', 'Balanced', 'Sharp')),
  )
  #  The seconds a frame may take while playing, by the choice of the
  #  option 'While playing'.
  MOTION_BUDGETS = {'Smooth': 0.05, 'Balanced': 0.15, 'Sharp': 0.4}

  #  Fallback Variables

  #  Private Variables
  __fractal_formula__ = None
  #  The threads of every fractal, made once; see '_getPool'.
  __thread_pool__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """Gives the formula of the map."""
    return (self.__fractal_formula__,)

  def startsAtZero(self) -> bool:
    """Tells whether 'z' starts at 0, where the map uses 's', or at the
    point, where it does not."""
    return 's' in self.__fractal_formula__.getNames()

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
    The fractal of a map of 'z', and of 's' where it uses it.

    Raises
    ------

    TypeException
      The formula is not a 'Formula'.
    """
    if not isinstance(formula, Formula):
      raise TypeException('formula', formula, Formula)
    self.__fractal_formula__ = formula

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _getPool(cls) -> ThreadPoolExecutor:
    """Gives the threads the bands of a picture are computed on, made
    once for every fractal."""
    if cls.__thread_pool__ is None:
      cls.__thread_pool__ = ThreadPoolExecutor(
          cls.WORKERS, thread_name_prefix='RainWorkFractal')
    return cls.__thread_pool__

  def findDegree(self, values: Dict[str, float]) -> float:
    """Gives the degree of the map, how fast it grows far out, as the
    power of 'z' its size grows like at 'z' of size 'FAR', whole and
    from 2 to 'MOST_DEGREE'; 2 where it grows otherwise, as 'exp(z)'
    does."""
    given = dict(values)
    given['z'] = np.array([self.FAR, self.FAR * 1j], dtype=np.complex128)
    given['s'] = np.zeros(2, dtype=np.complex128)
    try:
      found = np.abs(self.__fractal_formula__.evaluate(given))
    except FormulaError:
      return 2.0
    with np.errstate(all='ignore'):
      degree = float(np.mean(np.log(found))) / math.log(self.FAR)
    if not math.isfinite(degree):
      return 2.0
    return float(min(self.MOST_DEGREE, max(2, round(degree))))

  def countEscapes(self, values: Dict[str, float], s: Any,
                   iterations: int) -> Any:
    """
    Gives, at values of 's', the smooth count of the map before 'z'
    fled, as the class tells; -1 where it never fled. Where 'Gpu' is
    enabled, on the graphics card, see '_countOnCard'; with numpy
    otherwise.

    With numpy, the points are cut into bands, computed on 'WORKERS'
    threads at once: numpy lets go of Python's lock while it computes on
    an array, so the threads run side by side on as many cores. A band
    of the edge of the set takes longer than one of the sea around it,
    so up to 'BANDS' bands keep every thread busy to the end; but a band
    has at least 'LEAST_BAND' points, as each step of each band costs
    the same time of Python besides its numbers.
    """
    flat = np.ravel(np.asarray(s, dtype=np.complex128))
    logDegree = math.log(self.findDegree(values))
    if Gpu.isEnabled() and flat.size >= self.LEAST_BAND:
      return Gpu.toArray(self._countOnCard(
          values, flat, iterations, logDegree)).reshape(np.shape(s))
    counts = np.full(flat.shape, -1.0)
    bands = min(self.BANDS, flat.size // self.LEAST_BAND)
    if bands < 2:
      self._countBand(values, flat, counts, iterations, logDegree)
      return counts.reshape(np.shape(s))
    edges = np.linspace(0, flat.size, bands + 1).astype(int)
    jobs = [self._getPool().submit(
        self._countBand, values, flat[start:stop], counts[start:stop],
        iterations, logDegree) for start, stop in zip(edges[:-1], edges[1:])]
    for job in jobs:
      job.result()
    return counts.reshape(np.shape(s))

  def _countOnCard(self, values: Dict[str, float], flat: Any,
                   iterations: int, logDegree: float) -> Any:
    """
    Gives the smooth counts of points as 'countEscapes' does, computed
    on the graphics card, as a tensor there.

    Every point takes a step at once, the points that fled kept as they
    were by 'torch.where', with the step they fled at and their size
    then. Each 'CARD_ROUND' steps, the smooth counts of the points that
    fled are found from those, once a point, and the points still going
    are gathered, so the steps that follow compute only on them; the
    work ends when none is left. The card is asked how many points
    remain only then, as asking makes it wait.
    """
    torch = Gpu.getTorch()
    points = Gpu.toCard(flat)
    device = points.device
    z = torch.zeros_like(points) if self.startsAtZero() else (
        points.clone())
    counts = torch.full(points.shape, -1.0, dtype=torch.float64,
                        device=device)
    index = torch.arange(points.numel(), device=device)
    #  The step each point fled at, -1 while it goes on, and its size
    #  then, from which its smooth count is found at a gathering.
    fledAt = counts.clone()
    fledSize = torch.ones_like(counts)
    alive = torch.ones(points.shape, dtype=torch.bool, device=device)
    limit = self.ESCAPE ** 2
    logEscape = 2.0 * math.log(self.ESCAPE)
    formula = self.__fractal_formula__
    given = {name: Gpu.toTensor(float(value))
             for name, value in values.items()}
    for step in range(iterations):
      given['z'], given['s'] = z, points
      found = formula.evaluate(given, gpu=True)
      if not torch.is_tensor(found):
        found = torch.full_like(z, complex(found))
      z = torch.where(alive, found.to(torch.complex128), z)
      size = z.real * z.real + z.imag * z.imag
      fled = alive & ~(size <= limit)
      fledAt = torch.where(fled, float(step), fledAt)
      fledSize = torch.where(fled, size, fledSize)
      alive = alive & ~fled
      if (step + 1) % self.CARD_ROUND and step + 1 < iterations:
        continue
      smooth = fledAt + 1.0 - torch.log(
          torch.log(fledSize) / logEscape) / logDegree
      smooth = torch.where(torch.isfinite(smooth), smooth, fledAt)
      counts[index] = torch.where(fledAt >= 0.0, smooth, fledAt)
      kept = torch.nonzero(alive).flatten()
      if not kept.numel():
        break
      z, points, index = z[kept], points[kept], index[kept]
      fledAt, fledSize = fledAt[kept], fledSize[kept]
      alive = alive[kept]
    return counts

  def _countBand(self, values: Dict[str, float], points: Any,
                 counts: Any, iterations: int,
                 logDegree: float) -> None:
    """Writes the smooth counts of a band of points into a band of
    'counts'. Only the points that have not fled yet are computed on, so
    a point costs only as many steps as it takes."""
    index = np.arange(points.size)
    z = np.zeros_like(points) if self.startsAtZero() else points.copy()
    limit = self.ESCAPE ** 2
    formula = self.__fractal_formula__
    given = dict(values)
    for step in range(iterations):
      given['z'], given['s'] = z, points
      found = np.asarray(formula.evaluate(given), dtype=np.complex128)
      if found.shape != points.shape:
        found = np.array(np.broadcast_to(found, points.shape))
      z = found
      with np.errstate(all='ignore'):
        size = z.real * z.real + z.imag * z.imag
      fled = ~(size <= limit)
      if fled.any():
        with np.errstate(all='ignore'):
          smooth = step + 1.0 - np.log(np.log(size[fled]) / (
              2.0 * math.log(self.ESCAPE))) / logDegree
        counts[index[fled]] = np.where(np.isfinite(smooth), smooth, step)
        kept = ~fled
        z, points, index = z[kept], points[kept], index[kept]
        if not index.size:
          break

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
    """Says where 'z' starts."""
    if self.startsAtZero():
      return 'Fractal z → F(z, s), z starting at 0 (Mandelbrot kind)'
    return 'Fractal z → F(z), z starting at s (Julia kind)'

  def probe(self, x: float, y: float,
            values: Dict[str, float]) -> Optional[str]:
    """Gives 's' under the mouse, and how many steps 'z' took to flee
    there, in at most a thousand."""
    s = complex(x, y)
    count = float(self.countEscapes(values, np.array([s]), 1000)[0])
    if count < 0.0:
      fate = 'never flees in 1000 steps'
    else:
      fate = 'flees after %.1f steps' % count
    return 's = %s   %s' % (ComplexPlot.formatComplex(s), fate)

  def drawUnder(self, painter: QPainter, view: View, data: Any,
                color: QColor) -> None:
    """Draws the picture."""
    image, gap = data
    self.drawPicture(painter, image, gap)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """Gives the picture, and the side of its pixels. On the graphics
    card, the counts are painted there too, and only the finished pixels
    come back."""
    style = self.readStyle(extra)
    gap = self.choosePixel(view, fast,
                           self.MOTION_BUDGETS[style['motion']])
    began = time.perf_counter()
    xs, ys = view.createGrid(gap)
    iterations = style['iterations']
    if Gpu.isEnabled() and xs.size >= self.LEAST_BAND:
      counts = self._countOnCard(
          values, np.ravel(xs + 1j * ys), iterations,
          math.log(self.findDegree(values))).reshape(xs.shape)
      space = Gpu.getTorch()
    else:
      counts = self.countEscapes(values, xs + 1j * ys, iterations)
      space = np
    shares = (counts / style['stripes'] + style['shift']) % 1.0
    red, green, blue = self.paint(shares, style['palette'])
    inside = counts < 0.0
    image = self.createImage(space.where(inside, 0.0, red),
                             space.where(inside, 0.0, green),
                             space.where(inside, 0.0, blue), 1.0)
    self.notePixelCost(time.perf_counter() - began, xs.size)
    return image, gap

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
