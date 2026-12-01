"""ProfileDialog shows what a run under the profiler measured, a row for
each function, and opens the one chosen."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel, QVBoxLayout

from ..cute_kit import Button, CheckBox, Row, RowList, SearchField

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional

  from cutienator.QtWidgets import QWidget

  from ._profile_results import ProfileResults


class ProfileDialog(QDialog):
  """
  A window of its own beside the main window, showing 'ProfileResults':
  how long the run took, then a row for each function, its name, where
  it is and its times, sorted by the time in all, the time in it alone
  or the calls, by the buttons, those whose name or file holds the text
  typed, Python's builtins left out unless the box is checked. Choosing
  a row, by a double click, Return or 'Open', opens its place by the
  action of 'setOpenAction'; a builtin opens nothing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most rows shown, the slowest first.
  SHOWN = 400

  #  Fallback Variables

  #  Private Variables
  __open_action__ = None
  __profile_results__ = None
  __profile_folder__ = None
  __profile_sort__ = 'total'
  __profile_title__ = None
  __filter_field__ = None
  __builtins_box__ = None
  __profile_list__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTitle(self) -> str:
    """Gives the line over the rows."""
    return self.__profile_title__.text()

  def getList(self) -> RowList:
    """Gives the list of the rows."""
    return self.__profile_list__

  def getFilterField(self) -> SearchField:
    """Gives the field of the text the rows are filtered by."""
    return self.__filter_field__

  def getBuiltinsBox(self) -> CheckBox:
    """Gives the box that shows Python's builtins too."""
    return self.__builtins_box__

  def getSort(self) -> str:
    """Gives what the rows are sorted by, one of 'ProfileResults.SORTS'."""
    return self.__profile_sort__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setOpenAction(self, action: Callable[[str, int], None]) -> None:
    """Sets the function given the file and line of the row chosen."""
    self.__open_action__ = action

  def setSort(self, sort: str) -> None:
    """Sorts the rows by one of 'ProfileResults.SORTS'."""
    self.__profile_sort__ = sort
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, empty until 'showResults'."""
    super().__init__(parent)
    self.setWindowTitle('Profile')
    self.resize(820, 560)
    title = QLabel('')
    field = SearchField()
    field.setPlaceholderText('Find a function by its name or file')
    field.setChangeAction(lambda text: self.refresh())
    builtins = CheckBox("Python's builtins")
    builtins.setAction(lambda checked: self.refresh())
    buttons = []
    top = QHBoxLayout()
    top.addWidget(field, 1)
    top.addWidget(builtins)
    for label, sort in (('Time in All', 'total'), ('Own Time', 'own'),
                        ('Calls', 'calls')):
      button = Button(label)
      button.setAction(lambda sort=sort: self.setSort(sort))
      buttons.append(button)
      top.addWidget(button)
    rows = RowList()
    rows.setEmptyText('No function matches.')
    rows.setChooseAction(self._open)
    opener, closer = Button('Open'), Button('Close')
    opener.setAction(self.openCurrent)
    closer.setAction(self.close)
    bottom = QHBoxLayout()
    bottom.addStretch(1)
    bottom.addWidget(opener)
    bottom.addWidget(closer)
    column = QVBoxLayout(self)
    column.addWidget(title)
    column.addLayout(top)
    column.addWidget(rows, 1)
    column.addLayout(bottom)
    self.__profile_title__, self.__filter_field__ = title, field
    self.__builtins_box__, self.__profile_list__ = builtins, rows
    self.__dialog_buttons__ = buttons + [opener, closer]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _open(self, row: Row) -> None:
    """Opens the place of a row, where it has one."""
    place = row.getPayload()
    if place is not None and self.__open_action__ is not None:
      self.__open_action__(*place)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showResults(self, title: str, results: ProfileResults,
                  folder: Optional[str] = None) -> None:
    """Shows the results of a run of a title, the files under a folder
    given shown from it."""
    self.__profile_results__ = results
    self.__profile_folder__ = folder
    self.__profile_title__.setText(
        '%s: %.3f s, exit code %d, %d functions' % (
            title, results.getSeconds(), results.getCode(),
            results.getCount()))
    self.refresh()

  def refresh(self) -> None:
    """Lists the functions as sorted and filtered, the slowest
    current."""
    results = self.__profile_results__
    if results is None:
      return
    found = results.findFunctions(
        self.__profile_sort__, self.__filter_field__.text(),
        self.__builtins_box__.isChecked())
    rows = []
    for function in found[:self.SHOWN]:
      text, detail = results.describe(function, self.__profile_folder__)
      rows.append(Row(text, detail, payload=results.findPlace(function),
                      color='muted' if results.isBuiltin(function) else (
                          None)))
    self.__profile_list__.setRows(rows)
    if rows:
      self.__profile_list__.setCurrentIndex(0)

  def getTexts(self) -> List[str]:
    """Gives the text of each row shown."""
    return [row.getText() for row in self.__profile_list__.getRows()]

  def openCurrent(self) -> None:
    """Opens the place of the row current."""
    row = self.__profile_list__.getCurrent()
    if row is not None:
      self._open(row)
