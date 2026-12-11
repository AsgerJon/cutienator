"""Entry is one line of a sheet of RainWork: the text the user typed, the
plot read from it, its color, and whether it is shown."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QColor

from ._formula_error import FormulaError
from ._line_reader import LineReader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  from ._plot import Plot


class Entry:
  """
  A line of a sheet. Setting its text reads it at once with
  'LineReader': where it reads, 'getPlot' gives the plot; where it does
  not, 'getError' says why, and the line draws nothing until it is
  mended.

  Seeds
  -----

  A direction field draws a solution curve through each of its seeds,
  the points the user clicked; see 'SlopePlot'. The seeds belong to the
  line, so they are saved with it, and stay when its text changes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def parseColor(text: str) -> Tuple[int, int, int]:
    """
    Gives the red, green and blue of a color written '#rrggbb'.

    Raises
    ------

    ValueError
      The text is no such color.
    """
    if len(text) != 7 or not text.startswith('#'):
      infoSpec = """A color is written '#rrggbb', not %r."""
      raise ValueError(infoSpec % (text,))
    return int(text[1:3], 16), int(text[3:5], 16), int(text[5:7], 16)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __entry_text__ = ''
  __entry_plot__ = None
  __entry_error__ = None
  __entry_color__ = (112, 162, 240)
  __entry_shown__ = True
  __entry_seeds__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getText(self) -> str:
    """Gives the text of the line, as typed."""
    return self.__entry_text__

  def getPlot(self) -> Optional[Plot]:
    """Gives the plot read from the text, or None where the line is
    empty or cannot be read."""
    return self.__entry_plot__

  def getError(self) -> Optional[str]:
    """Gives why the text cannot be read, or None where it can."""
    return self.__entry_error__

  def getRgb(self) -> Tuple[int, int, int]:
    """Gives the color as red, green and blue."""
    return self.__entry_color__

  def getColor(self) -> QColor:
    """Gives the color."""
    return QColor(*self.__entry_color__)

  def getColorText(self) -> str:
    """Gives the color as '#rrggbb'."""
    return '#%02x%02x%02x' % self.__entry_color__

  def isShown(self) -> bool:
    """Tells whether the plot is drawn."""
    return self.__entry_shown__

  def getSeeds(self) -> List[Tuple[float, float]]:
    """Gives the seeds of the solution curves."""
    if self.__entry_seeds__ is None:
      self.__entry_seeds__ = []
    return self.__entry_seeds__

  def getExtra(self) -> Tuple[Any, ...]:
    """Gives what a plot is drawn with besides the view and the values:
    the color and the seeds, as 'Plot.getData' takes them."""
    return self.getRgb(), tuple(self.getSeeds())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setText(self, text: str) -> None:
    """Sets the text, and reads it."""
    self.__entry_text__ = str(text)
    try:
      self.__entry_plot__ = LineReader.read(self.__entry_text__)
      self.__entry_error__ = None
    except FormulaError as error:
      self.__entry_plot__ = None
      self.__entry_error__ = str(error)

  def setRgb(self, red: int, green: int, blue: int) -> None:
    """Sets the color."""
    self.__entry_color__ = (int(red), int(green), int(blue))

  def setShown(self, shown: bool) -> None:
    """Sets whether the plot is drawn."""
    self.__entry_shown__ = bool(shown)

  def addSeed(self, x: float, y: float) -> None:
    """Adds a seed of a solution curve."""
    self.getSeeds().append((float(x), float(y)))

  def clearSeeds(self) -> None:
    """Drops every seed."""
    self.__entry_seeds__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Gives the text of the line."""
    return '<Entry %r>' % self.getText()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str = '',
               color: Tuple[int, int, int] = (112, 162, 240)) -> None:
    """A line of a text and a color."""
    self.setRgb(*color)
    self.setText(text)

  @classmethod
  def fromData(cls, data: Dict[str, Any]) -> Entry:
    """
    Gives a line as 'toData' gave it.

    Raises
    ------

    ValueError
      The color or a seed of the data is not allowed.
    """
    entry = cls(str(data.get('text', '')),
                cls.parseColor(data.get('color', '#70a2f0')))
    entry.setShown(data.get('shown', True))
    for seed in data.get('seeds', ()):
      x, y = seed
      entry.addSeed(x, y)
    return entry

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def toData(self) -> Dict[str, Any]:
    """Gives the line as a '.rain' file keeps it."""
    return {'text': self.getText(), 'color': self.getColorText(),
            'shown': self.isShown(),
            'seeds': [list(seed) for seed in self.getSeeds()]}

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
