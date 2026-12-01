"""HierarchyDialog shows a hierarchy of HierarchyFinder, a row for each
class or call, and opens the one chosen."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel, QVBoxLayout

from ..cute_kit import Button, Row, RowList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Sequence, Tuple

  from cutienator.QtWidgets import QWidget

  Line = Tuple[str, str, Optional[str], int, int, bool]


class HierarchyDialog(QDialog):
  """
  A window of its own beside the main window, showing the rows of a
  hierarchy, see 'HierarchyFinder': each indented as deep as it lies,
  the one asked about in bold, a heading gray. Choosing a row, by a
  double click, Return or 'Open', opens its place by the action of
  'setOpenAction'; a row with no place opens nothing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __open_action__ = None
  __dialog_title__ = None
  __hierarchy_list__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTitle(self) -> str:
    """Gives the title over the rows."""
    return self.__dialog_title__.text()

  def getList(self) -> RowList:
    """Gives the list of the rows."""
    return self.__hierarchy_list__

  def getTexts(self) -> List[str]:
    """Gives the text of each row, indented two spaces a step."""
    return ['  ' * row.getIndent() + row.getText()
            for row in self.__hierarchy_list__.getRows()]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setOpenAction(self, action: Callable[[str, int], None]) -> None:
    """Sets the function given the file and line of the row chosen."""
    self.__open_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, empty until 'showRows'."""
    super().__init__(parent)
    self.resize(640, 520)
    title = QLabel('')
    rows = RowList()
    rows.setEmptyText('Nothing found.')
    rows.setChooseAction(self._open)
    opener, closer = Button('Open'), Button('Close')
    opener.setAction(self.openCurrent)
    closer.setAction(self.close)
    buttons = QHBoxLayout()
    buttons.addStretch(1)
    buttons.addWidget(opener)
    buttons.addWidget(closer)
    column = QVBoxLayout(self)
    column.addWidget(title)
    column.addWidget(rows, 1)
    column.addLayout(buttons)
    self.__dialog_title__, self.__hierarchy_list__ = title, rows
    self.__dialog_buttons__ = [opener, closer]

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

  def showRows(self, window: str, title: str,
               lines: Sequence[Line]) -> None:
    """Shows rows under a title, the window named, the row asked about
    current."""
    self.setWindowTitle(window)
    self.__dialog_title__.setText(title)
    rows, current = [], 0
    for text, detail, path, line, indent, chosen in lines:
      if chosen:
        current = len(rows)
      heading = path is None and not chosen
      rows.append(Row(text, detail, indent=indent, bold=chosen,
                      payload=None if path is None else (path, line),
                      color='muted' if heading else None))
    self.__hierarchy_list__.setRows(rows)
    if rows:
      self.__hierarchy_list__.setCurrentIndex(current)

  def openCurrent(self) -> None:
    """Opens the place of the row current."""
    row = self.__hierarchy_list__.getCurrent()
    if row is not None:
      self._open(row)
