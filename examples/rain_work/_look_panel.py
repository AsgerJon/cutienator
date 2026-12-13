"""LookPanel is the panel 'Look' of RainWork, under the lines: the
options of the look of a plot, as the scheme of colors of a complex map
or the palette of a fractal."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtWidgets import QLabel, QSizePolicy, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ._options_form import OptionsForm
from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from ._entry import Entry
  from ._style_option import StyleOption


class LookPanel(QWidget):
  """
  The options of the look of one line, in an 'OptionsForm'. The line is
  the one the cursor is on, where its plot has options of its look;
  otherwise the first line shown whose plot has them, as the picture of
  colors of the sheet, so the look of a complex map stays at hand while
  a curve over it is typed.

  The form is made anew only where the line or its options are others,
  so a widget being used keeps working.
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
  __panel_sheet__ = None
  __current_entry__ = None
  #  The line the form shows the look of, and what it was made for.
  __shown_entry__ = None
  __shown_key__ = None
  __title_label__ = None
  __look_form__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Sheet:
    """
    Gives the sheet shown.

    Raises
    ------

    MissingVariable
      'setSheet' has not been called.
    """
    if self.__panel_sheet__ is None:
      raise MissingVariable(self, '__panel_sheet__', Sheet)
    return self.__panel_sheet__

  def findEntry(self) -> Optional[Entry]:
    """Gives the line whose look is shown: the line at the cursor where
    its plot has options of its look, or the first shown line whose
    plot has them; None where none has. A line at the cursor no longer
    of the sheet, as after another sheet was opened, is passed over."""
    entries = self.getSheet().getEntries()
    current = self.__current_entry__
    candidates = [current] if any(
        current is entry for entry in entries) else []
    candidates += [entry for entry in entries if entry.isShown()]
    for entry in candidates:
      plot = entry.getPlot()
      if plot is not None and plot.getStyleOptions():
        return entry
    return None

  def _getOptions(self) -> Tuple[StyleOption, ...]:
    """Gives the options of the line shown, or none."""
    entry = self.__shown_entry__
    if entry is None or entry.getPlot() is None:
      return ()
    return entry.getPlot().getStyleOptions()

  def _getValues(self) -> Dict[str, Any]:
    """Gives the options the line shown sets."""
    entry = self.__shown_entry__
    return {} if entry is None else entry.getStyle()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Shows the look of a line of a sheet, and is told when it changes.

    Raises
    ------

    TypeException
      It is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    self.__panel_sheet__ = sheet
    sheet.addListener(self._noteSheet)
    self.showLook()

  def setCurrentEntry(self, entry: Optional[Entry]) -> None:
    """Sets the line the cursor is on."""
    self.__current_entry__ = entry
    self.showLook()

  def _setValue(self, key: str, value: Any) -> None:
    """Sets an option of the line shown."""
    if self.__shown_entry__ is not None:
      self.getSheet().setEntryStyle(self.__shown_entry__, key, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the look shown follows."""
    if change in ('rows', 'lines', 'syntax'):
      self.showLook()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A panel of no line yet."""
    super().__init__(parent)
    title = QLabel()
    title.setWordWrap(True)
    form = OptionsForm(self._getOptions, self._getValues, self._setValue)
    form.setEmptyText('No line here has options of its look: a complex '
                      'map or a fractal has.')
    rows = QVBoxLayout(self)
    rows.setContentsMargins(4, 4, 4, 4)
    rows.addWidget(title)
    rows.addWidget(form)
    self.setSizePolicy(QSizePolicy.Policy.Preferred,
                       QSizePolicy.Policy.Maximum)
    self.__title_label__, self.__look_form__ = title, form

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showLook(self) -> None:
    """Shows the look of the line 'findEntry' gives: the form made anew
    where the line or its options are others."""
    if self.__panel_sheet__ is None:
      return
    entry = self.findEntry()
    self.__shown_entry__ = entry
    options = self._getOptions()
    key = (id(entry), tuple(option.getKey() for option in options))
    if key != self.__shown_key__:
      self.__shown_key__ = key
      self.__look_form__.showOptions()
    if entry is None:
      self.__title_label__.setText('')
      self.__title_label__.hide()
      return
    number = [id(e) for e in self.getSheet().getEntries()].index(
        id(entry)) + 1
    self.__title_label__.setText('Line %d: %s' % (number,
                                                  entry.getText()))
    self.__title_label__.show()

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
