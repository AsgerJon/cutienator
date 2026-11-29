"""Tool is what every tool of the toolbox of Cute Paint is built on."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from cutienator.QtCore import QPointF, QRectF
  from cutienator.QtGui import QMouseEvent, QPainter

  from ._canvas import Canvas
  from ._tool_settings import ToolSettings


class Tool:
  """
  A tool of the toolbox. The canvas hands it each press, move and
  release of the mouse on the picture, as a point of the picture, and
  asks it to draw what it would paint before it paints it, as the line
  a line tool is dragging.

  What a tool must do
  -------------------

  - Name itself in 'NAME', and the key that chooses it in 'KEY'. 'HINT'
    says in a line how it is used, for the status bar.
  - Draw its icon in 'drawIcon'.
  - Call 'beginChange' of the document before it changes the picture,
    and 'endChange' after; see 'Document'.

  The rest is optional: a tool does nothing where it writes nothing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The name of the tool, the key that chooses it, and how it is used.
  NAME = None
  KEY = None
  HINT = ''

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """
    Gives the name of the tool, as 'Paintbrush'.

    Raises
    ------

    NotImplementedError
      The class of the tool does not name it.
    """
    if self.NAME is None:
      infoSpec = """The tool class '%s' gives no 'NAME'."""
      raise NotImplementedError(infoSpec % type(self).__name__)
    return self.NAME

  def getKey(self) -> str:
    """
    Gives the key that chooses the tool, as 'P'.

    Raises
    ------

    NotImplementedError
      The class of the tool gives no key.
    """
    if self.KEY is None:
      infoSpec = """The tool class '%s' gives no 'KEY'."""
      raise NotImplementedError(infoSpec % type(self).__name__)
    return self.KEY

  def getHint(self) -> str:
    """Says in a line how the tool is used."""
    return self.HINT

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the tool and its key."""
    return '<%s (%s)>' % (self.getName(), self.getKey())

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showsBrush(self) -> bool:
    """Says whether the canvas draws the outline of the brush where the
    mouse is; for the tools that paint with it."""
    return False

  def getCursorShape(self) -> Qt.CursorShape:
    """Gives the shape of the mouse cursor over the picture."""
    return Qt.CursorShape.CrossCursor

  def press(self, canvas: Canvas, point: QPointF,
            event: QMouseEvent) -> None:
    """A button of the mouse went down at a point of the picture."""

  def move(self, canvas: Canvas, point: QPointF,
           event: QMouseEvent) -> None:
    """The mouse moved to a point of the picture, a button held down."""

  def release(self, canvas: Canvas, point: QPointF,
              event: QMouseEvent) -> None:
    """The button went up at a point of the picture."""

  def drawPreview(self, canvas: Canvas, painter: QPainter) -> None:
    """Draws what the tool would paint, over the picture. The painter
    draws in points of the picture."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def drawIcon(self, painter: QPainter, rect: QRectF,
               settings: ToolSettings) -> None:
    """
    Draws the icon of the tool into a square, as the toolbox shows it.
    The settings give the colors, which some icons show.

    Raises
    ------

    NotImplementedError
      The class of the tool draws no icon.
    """
    infoSpec = """The tool class '%s' draws no icon."""
    raise NotImplementedError(infoSpec % type(self).__name__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
