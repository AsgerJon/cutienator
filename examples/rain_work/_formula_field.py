"""FormulaField is the field a line of RainWork is typed in."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QFont
from cutienator.QtWidgets import QLineEdit

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QFocusEvent, QKeyEvent
  from cutienator.QtWidgets import QWidget

  Action = Callable[[], None]


class FormulaField(QLineEdit):
  """
  A field of a line: a font of even width, so formulas line up, and two
  functions Qt calls itself written anew: 'focusInEvent' tells the line
  it is being edited, so a click on the plane gives its direction field
  a seed, and 'keyPressEvent' moves to the line above or below with the
  arrow keys. What is typed reaches the sheet through Qt's signal
  'textChanged', see 'EntryRow'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __focus_action__ = None
  __up_action__ = None
  __down_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFocusAction(self, action: Action) -> None:
    """Has a function told when the field gets the keyboard."""
    self.__focus_action__ = action

  def setStepActions(self, up: Action, down: Action) -> None:
    """Has functions run by the arrow keys up and down."""
    self.__up_action__, self.__down_action__ = up, down

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty field, in a font of even width, with a hint of what to
    type."""
    super().__init__(parent)
    font = QFont('monospace')
    font.setStyleHint(QFont.StyleHint.Monospace)
    self.setFont(font)
    self.setPlaceholderText('y = f(x),  F(x, y) = 0,  z = F(s), ...')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def focusInEvent(self, event: QFocusEvent) -> None:
    """Takes the keyboard, and tells the function of 'setFocusAction'."""
    super().focusInEvent(event)
    if self.__focus_action__ is not None:
      self.__focus_action__()

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """The arrow keys up and down move to the line above or below; any
    other key does what it does in a field."""
    key = event.key()
    if key == Qt.Key.Key_Up and self.__up_action__ is not None:
      event.accept()
      self.__up_action__()
      return
    if key == Qt.Key.Key_Down and self.__down_action__ is not None:
      event.accept()
      self.__down_action__()
      return
    super().keyPressEvent(event)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
