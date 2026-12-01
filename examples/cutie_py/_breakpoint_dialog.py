"""BreakpointDialog asks for the condition of a breakpoint and the message
it logs."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QFormLayout, QHBoxLayout, QLabel
from cutienator.QtWidgets import QLineEdit, QVBoxLayout

from ..cute_kit import Button
from ._code_style import CodeStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional

  from cutienator.QtWidgets import QWidget


class BreakpointDialog(QDialog):
  """
  The breakpoint at a line: its condition, a line of Python the
  debugger evaluates there, stopping only where it holds; and its
  message, which, when given, the debugger writes instead of stopping,
  its braces filled in as an f-string's, 'x is {x}'. Both empty make a
  plain breakpoint.

  'OK' accepts, with 'getCondition' and 'getLog'; 'Remove' accepts
  with 'isRemoved' telling to take the breakpoint away; the window
  does either.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __condition_field__ = None
  __log_field__ = None
  __breakpoint_removed__ = False
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCondition(self) -> str:
    """Gives the condition typed, '' for none."""
    return self.__condition_field__.text().strip()

  def getLog(self) -> str:
    """Gives the message typed, '' for none."""
    return self.__log_field__.text().strip()

  def isRemoved(self) -> bool:
    """Tells whether 'Remove' was clicked."""
    return self.__breakpoint_removed__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSetting(self, setting: Optional[Dict[str, str]]) -> None:
    """Shows the condition and the message a breakpoint has."""
    self.__condition_field__.setText((setting or {}).get('condition', ''))
    self.__log_field__.setText((setting or {}).get('log', ''))

  def setCondition(self, text: str) -> None:
    """Puts a condition in its field."""
    self.__condition_field__.setText(text)

  def setLog(self, text: str) -> None:
    """Puts a message in its field."""
    self.__log_field__.setText(text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def remove(self) -> None:
    """'Remove' was clicked: accepted, the breakpoint to go."""
    self.__breakpoint_removed__ = True
    self.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, title: str, parent: Optional[QWidget] = None
               ) -> None:
    """The dialog of a breakpoint, under a title, as its file and
    line."""
    super().__init__(parent)
    self.setWindowTitle('Breakpoint')
    self.resize(520, 160)
    condition, log = QLineEdit(), QLineEdit()
    for field in (condition, log):
      field.setFont(CodeStyle.getFont())
    condition.setPlaceholderText('Stop only where this holds, as x > 3')
    log.setPlaceholderText('Write this instead of stopping, as x is {x}')
    form = QFormLayout()
    form.addRow('Condition:', condition)
    form.addRow('Log message:', log)
    buttons = []
    row = QHBoxLayout()
    for text, action in (('Remove', self.remove), ('OK', self.accept),
                         ('Cancel', self.reject)):
      button = Button(text)
      button.setAction(action)
      buttons.append(button)
      row.addWidget(button)
      if text == 'Remove':
        row.addStretch(1)
    rows = QVBoxLayout(self)
    rows.addWidget(QLabel(title))
    rows.addLayout(form)
    rows.addLayout(row)
    self.__condition_field__, self.__log_field__ = condition, log
    self.__dialog_buttons__ = buttons
