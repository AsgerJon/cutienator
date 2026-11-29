"""SearchField is a line of text that tells Python of its keys and of
each change of its text, without signals."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QLineEdit, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QContextMenuEvent, QDropEvent
  from cutienator.QtGui import QInputMethodEvent, QKeyEvent


class SearchField(QLineEdit):
  """
  A line of text, as the field of a search. A key may be given a
  function, alone or with Shift held, as Return or Escape: the key then
  runs it and does nothing else. After every other key, input method,
  paste from the menu or drop, the function of changes is told the text
  if it changed. Qt tells of a change by the signal 'textChanged',
  which cutienator does not have yet.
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
  __key_actions__ = None
  __change_action__ = None
  __known_text__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getKeyActions(self) -> dict:
    """Gives the functions of keys, by the key and whether Shift is
    held."""
    if self.__key_actions__ is None:
      self.__key_actions__ = {}
    return self.__key_actions__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setKeyAction(self, key: Qt.Key, action: Callable[[], None],
                   shift: bool = False) -> None:
    """Gives a key a function, run instead of what the key does."""
    self._getKeyActions()[(key.value, bool(shift))] = action

  def setChangeAction(self, action: Callable[[str], None]) -> None:
    """Sets the function told the text after it changes."""
    self.__change_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteText(self) -> None:
    """Tells the function of changes the text, if it changed."""
    text = self.text()
    if text == self.__known_text__:
      return
    self.__known_text__ = text
    if self.__change_action__ is not None:
      self.__change_action__(text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty field."""
    super().__init__(parent)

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

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Runs the function of the key, or does what the key does and tells
    of a change."""
    shift = bool(event.modifiers() & Qt.KeyboardModifier.ShiftModifier)
    action = self._getKeyActions().get((event.key(), shift))
    if action is not None:
      event.accept()
      action()
      return
    super().keyPressEvent(event)
    self._noteText()

  def inputMethodEvent(self, event: QInputMethodEvent) -> None:
    """Takes what an input method gives, and tells of a change."""
    super().inputMethodEvent(event)
    self._noteText()

  def contextMenuEvent(self, event: QContextMenuEvent) -> None:
    """Shows Qt's menu, and tells of a change it made, as a paste."""
    super().contextMenuEvent(event)
    self._noteText()

  def dropEvent(self, event: QDropEvent) -> None:
    """Takes a drop of text, and tells of the change."""
    super().dropEvent(event)
    self._noteText()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def changeText(self, text: str) -> None:
    """Sets the text, as typing it would, telling of the change."""
    self.setText(text)
    self._noteText()

  def syncText(self) -> None:
    """Takes the text as it is for known, so a text set by the program
    is not told as a change."""
    self.__known_text__ = self.text()
