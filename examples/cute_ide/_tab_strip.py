"""TabStrip is the row of tabs over the editors of Cute IDE."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QTabBar, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtCore import QPoint
  from cutienator.QtGui import QContextMenuEvent, QKeyEvent, QMouseEvent
  from cutienator.QtGui import QWheelEvent


class TabStrip(QTabBar):
  """
  The tabs of the files open, which can be dragged into another order.
  A tab is chosen, or moved, by the mouse, the wheel or the keys; after
  each, the function of notes is called, and the owner reads which tab
  is current and their order. Qt would tell by the signals
  'currentChanged' and 'tabMoved'. A click of the middle button closes
  a tab: the function of closing is given its index. A click of the
  right button chooses a tab and gives its index to the function of
  menus.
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
  __note_action__ = None
  __close_action__ = None
  __menu_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setNoteAction(self, action: Callable[[], None]) -> None:
    """Sets the function called after a tab may have been chosen or
    moved."""
    self.__note_action__ = action

  def setCloseAction(self, action: Callable[[int], None]) -> None:
    """Sets the function given the index of a tab to close."""
    self.__close_action__ = action

  def setMenuAction(self, action: Callable[[int, QPoint], None]) -> None:
    """Sets the function given the index of a tab clicked by the right
    button, and the place on the screen, for a menu."""
    self.__menu_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _note(self) -> None:
    """Calls the function of notes."""
    if self.__note_action__ is not None:
      self.__note_action__()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A strip of no tabs."""
    super().__init__(parent)
    self.setDocumentMode(True)
    self.setMovable(True)
    self.setExpanding(False)
    self.setUsesScrollButtons(True)
    self.setFocusPolicy(Qt.FocusPolicy.NoFocus)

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

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Chooses the tab pressed, unless by the middle button."""
    if event.button() is Qt.MouseButton.MiddleButton:
      return
    super().mousePressEvent(event)
    self._note()

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Closes the tab released over by the middle button; else ends a
    drag of a tab."""
    if event.button() is Qt.MouseButton.MiddleButton:
      index = self.tabAt(event.position().toPoint())
      if index >= 0 and self.__close_action__ is not None:
        self.__close_action__(index)
      return
    super().mouseReleaseEvent(event)
    self._note()

  def contextMenuEvent(self, event: QContextMenuEvent) -> None:
    """Chooses the tab under the mouse, and gives it to the function of
    menus."""
    index = self.tabAt(event.pos())
    if index < 0 or self.__menu_action__ is None:
      return
    self.setCurrentIndex(index)
    self._note()
    self.__menu_action__(index, event.globalPos())

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Chooses the tab next to the current one."""
    super().wheelEvent(event)
    self._note()

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Chooses a tab by the keys."""
    super().keyPressEvent(event)
    self._note()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
