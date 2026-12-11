"""Plot is what every kind of plot of RainWork is built on: what a line
the user typed draws on the plane."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np

from cutienator.QtCore import Qt
from cutienator.QtGui import QColor, QImage, QPainterPath, QPen

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, FrozenSet, List, Optional, Tuple

  from cutienator.QtGui import QPainter

  from ._formula import Formula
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
  and the 'extra' of the line: its color and its seeds. 'getData' calls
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
  def createImage(red: Any, green: Any, blue: Any, alpha: Any) -> QImage:
    """
    Gives an image of channels of numbers from 0 to 1, each an array of
    a row per line of pixels; a single number is used at every pixel.
    The channels are not premultiplied: 'createImage' does it.
    """
    shape = np.broadcast_shapes(np.shape(red), np.shape(green),
                                np.shape(blue), np.shape(alpha))
    height, width = shape
    image = QImage(width, height, Plot.IMAGE_FORMAT)
    line = image.bytesPerLine() // 4
    pixels = np.frombuffer(image.bits(), dtype=np.uint8)
    pixels = pixels.reshape(height, line, 4)[:, :width]
    alpha = np.broadcast_to(np.clip(alpha, 0.0, 1.0), shape)
    #  Qt's format keeps blue, green, red and alpha, byte by byte, on a
    #  machine that stores the low byte first.
    for place, channel in ((2, red), (1, green), (0, blue)):
      level = np.broadcast_to(np.clip(channel, 0.0, 1.0), shape) * alpha
      pixels[:, :, place] = np.round(level * 255.0).astype(np.uint8)
    pixels[:, :, 3] = np.round(alpha * 255.0).astype(np.uint8)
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

  #  Fallback Variables

  #  Private Variables
  #  What 'getData' computed last, and for what.
  __kept_key__ = None
  __kept_data__ = None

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
