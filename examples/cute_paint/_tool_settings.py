"""ToolSettings holds what the tools of Cute Paint paint with: the tool
chosen, the two colors, the size, the opacity and the threshold."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtGui import QColor

from ._brush_tool import BrushTool
from ._ellipse_tool import EllipseTool
from ._eraser_tool import EraserTool
from ._fill_tool import FillTool
from ._gradient_tool import GradientTool
from ._line_tool import LineTool
from ._move_tool import MoveTool
from ._pencil_tool import PencilTool
from ._picker_tool import PickerTool
from ._rectangle_tool import RectangleTool
from ._tool import Tool

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Tuple

  Listener = Callable[[], None]


class ToolSettings:
  """
  What the tools paint with: the tool chosen, the foreground color,
  which the tools paint in, the background color, which the gradient
  ends in, the size of the brush in pixels, the opacity of what is
  painted, and the threshold of the bucket, how far a color may be from
  the one clicked and still be filled.

  The toolbox, the tool options and the canvas each hand it a plain
  Python function through 'addListener', which is called whenever any
  of it changes; cutienator has no signals yet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SIZE_RANGE = (1.0, 400.0)
  THRESHOLD_RANGE = (0, 255)
  #  The tools of the toolbox, in its order.
  TOOL_CLASSES = (
      MoveTool, BrushTool, PencilTool, EraserTool, FillTool,
      GradientTool, LineTool, RectangleTool, EllipseTool, PickerTool,
  )

  #  Fallback Variables
  __fallback_size__ = 12.0
  __fallback_opacity__ = 1.0
  __fallback_threshold__ = 32

  #  Private Variables
  __all_tools__ = None
  __current_tool__ = None
  #  The two colors, as Qt's numbers of red, green, blue and alpha.
  __foreground_color__ = None
  __background_color__ = None
  __brush_size__ = None
  __paint_opacity__ = None
  __fill_threshold__ = None
  __settings_listeners__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTools(self) -> Tuple[Tool, ...]:
    """
    Gives the tools of the toolbox, in its order.

    Raises
    ------

    MissingVariable
      'setTools' has not been called.
    """
    if self.__all_tools__ is None:
      raise MissingVariable(self, '__all_tools__', tuple)
    return self.__all_tools__

  def getTool(self) -> Tool:
    """Gives the tool chosen."""
    if self.__current_tool__ is None:
      raise MissingVariable(self, '__current_tool__', Tool)
    return self.__current_tool__

  def getForeground(self) -> QColor:
    """Gives the color the tools paint in; black at first."""
    if self.__foreground_color__ is None:
      return QColor(0, 0, 0)
    return QColor.fromRgba(self.__foreground_color__)

  def getBackground(self) -> QColor:
    """Gives the background color, which the gradient ends in; white at
    first."""
    if self.__background_color__ is None:
      return QColor(255, 255, 255)
    return QColor.fromRgba(self.__background_color__)

  def getSize(self) -> float:
    """Gives the size of the brush, in pixels of the picture."""
    if self.__brush_size__ is None:
      return self.__fallback_size__
    return self.__brush_size__

  def getOpacity(self) -> float:
    """Gives how opaque the tools paint, from 0.0 to 1.0."""
    if self.__paint_opacity__ is None:
      return self.__fallback_opacity__
    return self.__paint_opacity__

  def getThreshold(self) -> int:
    """Gives how far, from 0 to 255 in each channel, a color may be from
    the one the bucket clicked, and still be filled."""
    if self.__fill_threshold__ is None:
      return self.__fallback_threshold__
    return self.__fill_threshold__

  def findTool(self, key: str) -> Tool:
    """
    Gives the tool chosen by a key, as 'P' for the paintbrush.

    Raises
    ------

    KeyError
      No tool is chosen by that key.
    """
    for tool in self.getTools():
      if tool.getKey() == key:
        return tool
    infoSpec = """No tool is chosen by the key '%s'."""
    raise KeyError(infoSpec % key)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setTools(self, *tools: Tool) -> None:
    """
    Gives the toolbox its tools, and chooses the first.

    Raises
    ------

    TypeException
      One of them is not a 'Tool'.
    """
    for tool in tools:
      if not isinstance(tool, Tool):
        raise TypeException('tool', tool, Tool)
    self.__all_tools__ = tools
    self.__current_tool__ = tools[0]
    self.noteChange()

  def setTool(self, tool: Tool) -> None:
    """
    Chooses a tool of the toolbox.

    Raises
    ------

    ValueError
      The tool is not one of the toolbox.
    """
    if tool not in self.getTools():
      infoSpec = """The tool '%s' is not one of the toolbox."""
      raise ValueError(infoSpec % tool.getName())
    self.__current_tool__ = tool
    self.noteChange()

  def setForeground(self, color: QColor) -> None:
    """Sets the color the tools paint in."""
    if not isinstance(color, QColor):
      raise TypeException('color', color, QColor)
    self.__foreground_color__ = color.rgba()
    self.noteChange()

  def setBackground(self, color: QColor) -> None:
    """Sets the background color, which the gradient ends in."""
    if not isinstance(color, QColor):
      raise TypeException('color', color, QColor)
    self.__background_color__ = color.rgba()
    self.noteChange()

  def setSize(self, size: float) -> None:
    """Sets the size of the brush, kept within 'SIZE_RANGE'."""
    low, high = self.SIZE_RANGE
    self.__brush_size__ = min(high, max(low, float(size)))
    self.noteChange()

  def setOpacity(self, opacity: float) -> None:
    """Sets how opaque the tools paint, kept within 0.0 and 1.0."""
    self.__paint_opacity__ = min(1.0, max(0.0, float(opacity)))
    self.noteChange()

  def setThreshold(self, threshold: int) -> None:
    """Sets the threshold of the bucket, kept within 'THRESHOLD_RANGE'."""
    low, high = self.THRESHOLD_RANGE
    self.__fill_threshold__ = min(high, max(low, int(round(threshold))))
    self.noteChange()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getListeners(self) -> List[Listener]:
    """Gives the functions called when the settings change."""
    if self.__settings_listeners__ is None:
      self.__settings_listeners__ = []
    return self.__settings_listeners__

  def addListener(self, listener: Listener) -> None:
    """Has a function called whenever the settings change."""
    self._getListeners().append(listener)

  def noteChange(self) -> None:
    """Tells every listener that the settings changed."""
    for listener in self._getListeners():
      listener()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the tool, the colors and the size."""
    infoSpec = """<ToolSettings: %s, %s on %s, %.0f px>"""
    return infoSpec % (self.getTool().getName(), self.getForeground().name(),
                       self.getBackground().name(), self.getSize())

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def createDefault(cls) -> ToolSettings:
    """Gives settings with every tool of 'TOOL_CLASSES', the paintbrush
    chosen."""
    settings = cls()
    settings.setTools(*(toolClass() for toolClass in cls.TOOL_CLASSES))
    settings.setTool(settings.findTool(BrushTool.KEY))
    return settings

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def swapColors(self) -> None:
    """Swaps the foreground and the background color."""
    front, back = self.getForeground(), self.getBackground()
    self.__foreground_color__ = back.rgba()
    self.__background_color__ = front.rgba()
    self.noteChange()

  def resetColors(self) -> None:
    """Makes the colors black on white again."""
    self.__foreground_color__ = None
    self.__background_color__ = None
    self.noteChange()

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
