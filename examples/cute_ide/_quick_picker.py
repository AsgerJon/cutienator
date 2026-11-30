"""QuickPicker finds a file, a symbol or a command of Cute IDE by a few
letters typed."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPoint, Qt
from cutienator.QtWidgets import QFrame, QLabel, QVBoxLayout, QWidget

from ..cute_kit import RowList, SearchField

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional

  from ..cute_kit import Row

  Provider = Callable[[str], List[Row]]


class QuickPicker(QFrame):
  """
  A small window over the top of the main one, a popup: a title, a
  field, and the rows that match what is typed, the best first. Up,
  Down, Page Up and Page Down move in the rows; Return or a click
  chooses one; Escape or a click outside closes it. What the rows are
  is given each time it is shown, as a function from the text typed to
  the rows, so one picker serves Go to File, Go to Symbol, Find Action
  and Recent Files.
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
  __picker_title__ = None
  __picker_field__ = None
  __picker_list__ = None
  __picker_provider__ = None
  __picker_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getField(self) -> SearchField:
    """Gives the field typed in."""
    return self.__picker_field__

  def getList(self) -> RowList:
    """Gives the rows."""
    return self.__picker_list__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: QWidget) -> None:
    """A picker over a window, hidden until shown."""
    super().__init__(parent, Qt.WindowType.Popup)
    self.setFrameShape(QFrame.Shape.Box)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(8, 6, 8, 8)
    rows.setSpacing(6)
    title = QLabel()
    field = SearchField()
    listed = RowList()
    listed.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    listed.setSingleClick(True)
    listed.setChooseAction(self._choose)
    listed.setEmptyText('Nothing matches.')
    Key = Qt.Key
    for key, steps in ((Key.Key_Up, -1), (Key.Key_Down, 1),
                       (Key.Key_PageUp, -10), (Key.Key_PageDown, 10)):
      field.setKeyAction(key, lambda steps=steps: listed.moveCurrent(steps))
    for key in (Key.Key_Return, Key.Key_Enter):
      field.setKeyAction(key, listed.choose)
    field.setKeyAction(Key.Key_Escape, self.hide)
    field.setChangeAction(lambda text: self.refresh())
    rows.addWidget(title)
    rows.addWidget(field)
    rows.addWidget(listed, 1)
    self.__picker_title__, self.__picker_field__ = title, field
    self.__picker_list__ = listed
    self.hide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _choose(self, row: Row) -> None:
    """Closes the picker and gives the row chosen to its function."""
    self.hide()
    if self.__picker_action__ is not None:
      self.__picker_action__(row)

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

  def getProvider(self) -> Optional[Provider]:
    """Gives the function that gives the rows shown, or None."""
    return self.__picker_provider__

  def showPicker(self, title: str, provider: Provider,
                 action: Callable[[Row], None], text: str = '',
                 place: Optional[QPoint] = None) -> None:
    """Shows the picker over the top of its window, or at a place of
    the screen, as under the cursor, with a title, the function that
    gives the rows of a text, the function given the row chosen, and a
    text to begin with."""
    self.__picker_title__.setText(title)
    self.__picker_provider__ = provider
    self.__picker_action__ = action
    field = self.__picker_field__
    field.setText(text)
    field.syncText()
    owner = self.parentWidget()
    if place is None:
      width = min(680, max(360, owner.width() - 120))
      corner = owner.mapToGlobal(QPoint((owner.width() - width) // 2, 70))
      self.setGeometry(corner.x(), corner.y(), width, 440)
    else:
      self.setGeometry(place.x(), place.y(), 600, 260)
    self.refresh()
    self.show()
    self.raise_()
    field.setFocus()
    field.selectAll()

  def refresh(self) -> None:
    """Shows the rows of the text typed."""
    if self.__picker_provider__ is not None:
      text = self.__picker_field__.text()
      self.__picker_list__.setRows(self.__picker_provider__(text))
