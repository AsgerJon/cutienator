"""Plot is what every kind of plot of RainWork is built on: what a line
the user typed draws on the plane."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import QRectF, Qt
from cutienator.QtGui import QColor, QImage, QPainter, QPainterPath, QPen

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Tuple


  from ._formula import Formula
  from ._style_option import StyleOption
  from ._view import View

  Piece = Tuple[Any, Any]


class Plot:
  """
  What one line of RainWork draws. 'LineReader' reads the line and
  makes the plot its form asks for.

  How a plot is drawn
  -------------------

  The canvas asks 'getData' for what to draw, giving the view, the
  values of the parameters, whether to be fast (while something moves)
  and the 'extra' of the line: its color, its seeds and its style, the
  options of 'getStyleOptions' it sets. 'getData' calls
  'compute' only when one of these changed, and keeps the result, so a
  canvas drawn again for another reason costs only the drawing. Then
  the canvas calls 'drawUnder' of every plot, draws the grid, and calls
  'drawOver' of every plot: pictures of colors lie under the grid,
  lines over it.

  What a plot must do
  -------------------

  - Name its kind in 'KIND', as the note under the line shows it.
  - Give its formulas in 'getFormulas', which tell its parameters.
  - Compute what it draws in 'compute'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def fill(result: Any, shape: Tuple[int, ...]) -> Any:
    """Gives a result as an array of a shape, so a formula of no
    variable, as 'y == 2', gives a value at every point."""
    found = np.asarray(result, dtype=np.result_type(result, np.float64))
    return np.array(np.broadcast_to(found, shape))

  @staticmethod
  def splitPieces(across: Any, down: Any, keep: Any,
                  breaks: Any) -> List[Piece]:
    """
    Gives the pieces of a line through points of the canvas: it is cut
    where a point is not kept, and between two points where 'breaks' is
    true, so a curve is not drawn across a gap of its domain or a jump.

    Parameters
    ----------

    across, down
      The pixels of the points, in order.
    keep
      Whether each point is drawn.
    breaks
      Whether the line breaks after each point but the last.
    """
    pieces, start = [], None
    count = len(across)
    for index in range(count):
      if not keep[index]:
        if start is not None and index - start > 1:
          pieces.append((across[start:index], down[start:index]))
        start = None
        continue
      if start is None:
        start = index
      if index < count - 1 and breaks[index]:
        if index + 1 - start > 1:
          pieces.append((across[start:index + 1], down[start:index + 1]))
        start = None
    if start is not None and count - start > 1:
      pieces.append((across[start:], down[start:]))
    return pieces

  @staticmethod
  def createPiecesPath(pieces: List[Piece]) -> QPainterPath:
    """Gives a path of pieces of lines, as 'splitPieces' gives them. A
    plot makes its path once, in 'compute', so drawing it again costs a
    single call of Qt."""
    path = QPainterPath()
    for across, down in pieces:
      path.moveTo(float(across[0]), float(down[0]))
      for x, y in zip(across[1:].tolist(), down[1:].tolist()):
        path.lineTo(x, y)
    return path

  @staticmethod
  def chainSegments(segments: Any) -> List[List[Tuple[float, float]]]:
    """
    Gives short lines joined where they meet, as lists of points: a
    curve of many short lines becomes a few long ones, and a path of
    them needs about half the calls of Qt.

    Parameters
    ----------

    segments
      The short lines, each a row of four pixels: from across and down
      to across and down. Lines meet where an end of one is exactly an
      end of another, as the lines of neighboring squares of
      'ImplicitPlot' are.
    """
    rows = [((x1, y1), (x2, y2)) for x1, y1, x2, y2 in segments.tolist()]
    ends = {}
    for index, (start, stop) in enumerate(rows):
      ends.setdefault(start, []).append(index)
      ends.setdefault(stop, []).append(index)
    used = [False] * len(rows)
    chains = []
    for index, (start, stop) in enumerate(rows):
      if used[index]:
        continue
      used[index] = True
      forward, backward = [start, stop], [start]
      for chain in (forward, backward):
        while True:
          after = [other for other in ends[chain[-1]] if not used[other]]
          if not after:
            break
          used[after[0]] = True
          first, second = rows[after[0]]
          chain.append(second if first == chain[-1] else first)
      backward.reverse()
      chains.append(backward[:-1] + forward)
    return chains

  @staticmethod
  def createSegmentsPath(segments: Any) -> QPainterPath:
    """Gives a path of short lines, each a row of four pixels, joined
    where they meet; see 'chainSegments'."""
    path = QPainterPath()
    for chain in Plot.chainSegments(segments):
      path.moveTo(*chain[0])
      for point in chain[1:]:
        path.lineTo(*point)
    return path

  @staticmethod
  def drawLines(painter: QPainter, path: QPainterPath) -> None:
    """Draws a path of lines with the pen the painter has, and no
    fill."""
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawPath(path)

  @staticmethod
  def createPen(color: QColor, width: float,
                style: Optional[Qt.PenStyle] = None) -> QPen:
    """Gives a pen of a color and width, with round ends."""
    pen = QPen(color, width)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    if style is not None:
      pen.setStyle(style)
    return pen

  @staticmethod
  def findSpace(*values: Any) -> Any:
    """Gives the module the values compute in: torch where one of them
    is a tensor of torch, numpy otherwise. The colors of a picture are
    computed with either alike, see 'hslToRgb' and 'createImage'."""
    for value in values:
      if type(value).__module__.startswith('torch'):
        import torch
        return torch
    return np

  @staticmethod
  def hslToRgb(hue: Any, light: Any, saturation: Any,
               space: Any = np) -> Tuple[Any, Any, Any]:
    """Gives the red, green and blue, from 0 to 1, of colors of a hue
    (0 to 1, round from red), a lightness and a saturation (0 to 1),
    numbers, numpy arrays or tensors of torch alike, in the functions
    of a space, numpy or torch. Each channel is 'light - a * clip(3 -
    |k - 6|, -1, 1)', 'k' the hue in twelfths turned by 0, 8 or 4 and
    'a' the saturation times the room the lightness leaves, so no
    channel needs a choice between cases."""
    light = space.clip(light, 0.0, 1.0) if not isinstance(
        light, float) else min(1.0, max(0.0, light))
    room = saturation * (0.5 - abs(light - 0.5))
    found = []
    for turn in (0.0, 8.0, 4.0):
      k = (turn + hue * 12.0) % 12.0
      found.append(light - room * space.clip(3.0 - abs(k - 6.0), -1.0,
                                             1.0))
    return found[0], found[1], found[2]

  @staticmethod
  def interpolate(x: Any, places: Any, levels: Any,
                  space: Any = np) -> Any:
    """Gives the values at points 'x' of the broken line through the
    points 'places' and 'levels', as numpy's 'interp', with numpy or
    with torch."""
    if space is np:
      return np.interp(x, places, levels)
    found = space.tensor(places, dtype=space.float64, device=x.device)
    heights = space.tensor(levels, dtype=space.float64, device=x.device)
    index = space.searchsorted(found, x.contiguous(), right=True).clamp(
        1, len(places) - 1)
    low, high = found[index - 1], found[index]
    share = ((x - low) / (high - low)).clamp(0.0, 1.0)
    return heights[index - 1] + share * (heights[index] - heights[index - 1])

  @staticmethod
  def createImage(red: Any, green: Any, blue: Any, alpha: Any) -> QImage:
    """
    Gives an image of channels of numbers from 0 to 1, each an array of
    a row per line of pixels, of numpy or a tensor of torch; a single
    number is used at every pixel. The channels are not premultiplied:
    'createImage' does it, with torch on the card where the channels
    are tensors, so only the finished pixels leave the card.
    """
    space = Plot.findSpace(red, green, blue, alpha)
    if space is np:
      shape = np.broadcast_shapes(np.shape(red), np.shape(green),
                                  np.shape(blue), np.shape(alpha))
    else:
      shape = space.broadcast_shapes(*[tuple(value.shape) for value in (
          red, green, blue, alpha) if space.is_tensor(value)])
    height, width = shape
    image = QImage(width, height, Plot.IMAGE_FORMAT)
    line = image.bytesPerLine() // 4
    pixels = np.frombuffer(image.bits(), dtype=np.uint8)
    pixels = pixels.reshape(height, line, 4)[:, :width]
    #  Qt's format keeps blue, green, red and alpha, byte by byte, on a
    #  machine that stores the low byte first.
    if space is np:
      alpha = np.broadcast_to(np.clip(alpha, 0.0, 1.0), shape)
      for place, channel in ((2, red), (1, green), (0, blue)):
        level = np.broadcast_to(np.clip(channel, 0.0, 1.0), shape) * (
            alpha)
        pixels[:, :, place] = np.round(level * 255.0).astype(np.uint8)
      pixels[:, :, 3] = np.round(alpha * 255.0).astype(np.uint8)
      return image
    device = [value for value in (red, green, blue, alpha)
              if space.is_tensor(value)][0].device
    made = [space.as_tensor(value, dtype=space.float64, device=device)
            .clamp(0.0, 1.0).expand(shape) for value in (
                blue, green, red, alpha)]
    made = [made[0] * made[3], made[1] * made[3], made[2] * made[3],
            made[3]]
    packed = (space.stack(made, dim=-1) * 255.0).round().to(space.uint8)
    pixels[:] = packed.cpu().numpy()
    return image

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The kind of plot, in a word or two, as 'Curve'.
  KIND = None
  #  The format of the pictures plots make: premultiplied, which Qt
  #  draws fastest.
  IMAGE_FORMAT = QImage.Format.Format_ARGB32_Premultiplied
  #  The width of the pen of curves.
  LINE_WIDTH = 2.2
  #  The side of a pixel of a picture a plot computes, in pixels of the
  #  canvas, and the first side while fast; see 'choosePixel'.
  GAP = 1.0
  FAST_GAP = 4.0
  #  The seconds a picture may take while fast, and the coarsest side
  #  of its pixels then.
  FRAME_BUDGET = 0.06
  COARSEST = 6.0

  #  Fallback Variables

  #  Private Variables
  #  What 'getData' computed last, and for what.
  __kept_key__ = None
  __kept_data__ = None
  #  The seconds a point of a picture took, the last time one was
  #  computed; see 'choosePixel'.
  __point_cost__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKind(self) -> str:
    """
    Gives the kind of the plot, as 'Curve'.

    Raises
    ------

    NotImplementedError
      The class of the plot names no kind.
    """
    if self.KIND is None:
      infoSpec = """The plot class '%s' gives no 'KIND'."""
      raise NotImplementedError(infoSpec % type(self).__name__)
    return self.KIND

  def getParameters(self) -> FrozenSet[str]:
    """Gives the names of the parameters the formulas of the plot
    use."""
    names = frozenset()
    for formula in self.getFormulas():
      names = names | formula.getParameters()
    return names

  def getData(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...] = ()) -> Any:
    """Gives what 'compute' gives for a view, values, speed and extra,
    computing it only where one of them changed since the last time."""
    used = tuple((name, values[name]) for name in
                 sorted(self.getParameters()))
    key = (view.getKey(), used, fast, extra)
    if key != self.__kept_key__:
      self.__kept_data__ = self.compute(view, values, fast, extra)
      self.__kept_key__ = key
    return self.__kept_data__

  def choosePixel(self, view: View, fast: bool,
                  budget: Optional[float] = None) -> float:
    """
    Gives the side of a pixel of a picture the plot computes, in pixels
    of the canvas: 'GAP' when fine, divided by the density of the view,
    see 'View.getDensity', so a finer picture has finer pixels. While
    fast, the finest side whose picture is computed within a budget of
    seconds, 'FRAME_BUDGET' where none is given, as the time a point
    took the last time tells, in steps of half a pixel and no coarser
    than 'COARSEST'; 'FAST_GAP' before any time is known. So a picture that
    is cheap plays at full detail, and one that grows dearer, as a
    fractal zoomed deeper, grows coarser only as far as it must.
    """
    if not fast:
      return self.GAP / view.getDensity()
    if self.__point_cost__ is None:
      return self.FAST_GAP
    room = view.getWidth() * view.getHeight()
    budget = self.FRAME_BUDGET if budget is None else budget
    side = math.sqrt(self.__point_cost__ * room / budget)
    return min(self.COARSEST, max(self.GAP, math.ceil(side * 2.0) / 2.0))

  def notePixelCost(self, seconds: float, points: int) -> None:
    """Notes how long a picture of a number of points took."""
    self.__point_cost__ = seconds / max(1, points)

  @staticmethod
  def drawPicture(painter: QPainter, image: QImage, gap: float) -> None:
    """Draws a picture of pixels a gap wide from the top left corner of
    the canvas, smoothed where its pixels are larger than the canvas's,
    so a coarse picture is soft rather than blocky."""
    target = QRectF(0.0, 0.0, image.width() * gap, image.height() * gap)
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform,
                          gap > 1.0)
    painter.drawImage(target, image)
    painter.restore()

  def readStyle(self, extra: Tuple[Any, ...]) -> Dict[str, Any]:
    """
    Gives the look of the plot: each option of 'getStyleOptions', as
    the 'extra' of its line sets it, or its default. Keys of options of
    other kinds of plot, which the line kept from an earlier text, are
    passed over.

    Raises
    ------

    FormulaError
      The line sets an option to a value it does not allow.
    """
    given = dict(extra[2]) if len(extra) > 2 else {}
    found = {}
    for option in self.getStyleOptions():
      key = option.getKey()
      if key in given:
        found[key] = option.check(given[key])
      else:
        found[key] = option.getDefault()
    return found

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Names the kind of the plot and its formulas."""
    texts = ', '.join(repr(str(f)) for f in self.getFormulas())
    return '<%s: %s>' % (type(self).__name__, texts)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def describe(self, values: Dict[str, float]) -> str:
    """Gives the note shown under the line: the kind of the plot, and
    what it found, as the value of an integral."""
    return self.getKind()

  def probe(self, x: float, y: float,
            values: Dict[str, float]) -> Optional[str]:
    """Gives what the plot says of a point of the plane under the
    mouse, as the value a complex map has there; None for nothing."""
    return None

  def getStyleOptions(self) -> Tuple[StyleOption, ...]:
    """Gives the options of how the plot looks, which the dialog of the
    line sets; none, where the plot has none."""
    return ()

  def getLegendMark(self) -> str:
    """Gives the mark of the plot in the legend: 'line', 'area' or
    'colors', for a picture of colors."""
    return 'line'

  def getLegendNote(self, values: Dict[str, float]) -> str:
    """Gives what the legend writes after the text of the line, as the
    value of an integral; nothing by default."""
    return ''

  def takesSeeds(self) -> bool:
    """Tells whether a click on the plane gives the plot a seed: a
    point its solution curves go through."""
    return False

  def drawUnder(self, painter: QPainter, view: View, data: Any,
                color: QColor) -> None:
    """Draws what lies under the grid, as a picture of colors."""

  def drawOver(self, painter: QPainter, view: View, data: Any,
               color: QColor) -> None:
    """Draws what lies over the grid, as lines."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFormulas(self) -> Tuple[Formula, ...]:
    """
    Gives the formulas of the plot.

    Raises
    ------

    NotImplementedError
      The class of the plot does not give them.
    """
    infoSpec = """The plot class '%s' gives no formulas."""
    raise NotImplementedError(infoSpec % type(self).__name__)

  def compute(self, view: View, values: Dict[str, float], fast: bool,
              extra: Tuple[Any, ...]) -> Any:
    """
    Computes what the plot draws in a view, for the values of its
    parameters; with fewer points where 'fast' is true. 'extra' holds
    the color of the line, as red, green and blue, and its seeds.

    Raises
    ------

    NotImplementedError
      The class of the plot computes nothing.
    """
    infoSpec = """The plot class '%s' computes nothing."""
    raise NotImplementedError(infoSpec % type(self).__name__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
