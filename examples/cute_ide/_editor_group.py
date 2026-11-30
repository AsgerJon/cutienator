"""EditorGroup is one group of the editors of Cute IDE: a strip of tabs
over the editors, one shown."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QStackedWidget, QTabBar, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Button
from ._tab_strip import TabStrip
from ._welcome_view import WelcomeView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  from cutienator.QtCore import QPoint

  from ._code_editor import CodeEditor


class EditorGroup(QWidget):
  """
  One group of editors: a 'TabStrip' over a stack of 'CodeEditor's, one
  shown, and a 'WelcomeView' when the group has none. Each tab shows
  the name of its file, a dot while it is not saved, the path as its
  tip, and a button that closes it. 'EditorTabs' holds the groups, side
  by side or one over the other, and decides what opens and closes; a
  group only shows what it is given.

  The owner gives it functions: one told after the tab chosen may have
  changed, one given an editor to close, from its button or the middle
  button of the mouse, and one given an editor and the place on the
  screen where its tab was clicked by the right button.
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
  __group_editors__ = None
  __group_strip__ = None
  __group_stack__ = None
  __group_welcome__ = None
  #  The close button of each editor's tab: Python keeps them, or Qt's
  #  calls of their functions would find them gone.
  __group_buttons__ = None
  __note_action__ = None
  __close_action__ = None
  __menu_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEditors(self) -> List[CodeEditor]:
    """Gives the editors in the order of their tabs."""
    return list(self.__group_editors__)

  def getCurrent(self) -> Optional[CodeEditor]:
    """Gives the editor shown, or None."""
    index = self.__group_strip__.currentIndex()
    editors = self.__group_editors__
    return editors[index] if 0 <= index < len(editors) else None

  def findEditor(self, key: str) -> Optional[CodeEditor]:
    """Gives the editor of a file, by its path or the name of a file
    not saved yet, or None."""
    for editor in self.__group_editors__:
      if editor.getKey() == key:
        return editor
    return None

  def findRelative(self, editor: CodeEditor) -> Optional[CodeEditor]:
    """Gives the editor of the group that shows the same document as an
    editor, or None."""
    for known in self.__group_editors__:
      if known in editor.getFamily():
        return known
    return None

  def getStrip(self) -> TabStrip:
    """Gives the strip of tabs."""
    return self.__group_strip__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setNoteAction(self, action: Callable[[EditorGroup], None]) -> None:
    """Sets the function told, with the group, that the tab chosen may
    have changed."""
    self.__note_action__ = action

  def setCloseAction(self, action: Callable[[CodeEditor], None]) -> None:
    """Sets the function given an editor whose tab asks to close it."""
    self.__close_action__ = action

  def setMenuAction(self, action: Callable[[CodeEditor, QPoint], None]
                    ) -> None:
    """Sets the function given an editor and the place on the screen
    where its tab was clicked by the right button."""
    self.__menu_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteStrip(self) -> None:
    """A tab may have been chosen or moved: reads the order of the tabs
    by their tips, a group showing a file once, shows the editor of the
    current one, and tells the function of notes."""
    strip = self.__group_strip__
    byKey = {editor.getKey(): editor for editor in self.__group_editors__}
    order = [byKey[strip.tabToolTip(i)] for i in range(strip.count())
             if strip.tabToolTip(i) in byKey]
    if len(order) == len(self.__group_editors__):
      self.__group_editors__ = order
    self._showCurrent()
    if self.__note_action__ is not None:
      self.__note_action__(self)

  def _noteClose(self, index: int) -> None:
    """The tab at an index asks to close its editor."""
    editors = self.__group_editors__
    if 0 <= index < len(editors):
      self._askClose(editors[index])

  def _askClose(self, editor: CodeEditor) -> None:
    """Gives the function of closing an editor to close."""
    if self.__close_action__ is not None:
      self.__close_action__(editor)

  def _noteMenu(self, index: int, point: QPoint) -> None:
    """The tab at an index was clicked by the right button."""
    editors = self.__group_editors__
    if 0 <= index < len(editors) and self.__menu_action__ is not None:
      self.__menu_action__(editors[index], point)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """No editors yet: the welcome shown."""
    super().__init__(parent)
    self.__group_editors__ = []
    self.__group_buttons__ = {}  # type: Dict[CodeEditor, Button]
    layout = QVBoxLayout(self)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    strip = TabStrip()
    strip.setNoteAction(self._noteStrip)
    strip.setCloseAction(self._noteClose)
    strip.setMenuAction(self._noteMenu)
    stack = QStackedWidget()
    welcome = WelcomeView()
    stack.addWidget(welcome)
    layout.addWidget(strip)
    layout.addWidget(stack, 1)
    self.__group_strip__, self.__group_stack__ = strip, stack
    self.__group_welcome__ = welcome

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showCurrent(self) -> None:
    """Shows the editor of the current tab, or the welcome."""
    current = self.getCurrent()
    self.__group_stack__.setCurrentWidget(
        self.__group_welcome__ if current is None else current)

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

  def addEditor(self, editor: CodeEditor,
                index: Optional[int] = None) -> None:
    """Gives an editor its tab, at an index or last, with a button that
    closes it, and shows it."""
    strip = self.__group_strip__
    if index is None or not 0 <= index <= len(self.__group_editors__):
      index = len(self.__group_editors__)
    strip.insertTab(index, editor.getTitle())
    strip.setTabToolTip(index, editor.getKey())
    button = Button('×')
    button.setFlat(True)
    button.setFixedSize(QSize(18, 18))
    button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    button.setToolTip('Close  (Ctrl+W)')
    button.setAction(lambda: self._askClose(editor))
    strip.setTabButton(index, QTabBar.ButtonPosition.RightSide, button)
    self.__group_buttons__[editor] = button
    self.__group_stack__.addWidget(editor)
    self.__group_editors__.insert(index, editor)
    self.setCurrent(editor)

  def removeEditor(self, editor: CodeEditor) -> None:
    """Takes an editor and its tab out of the group, without closing
    it; the tab next to it is shown."""
    index = self.__group_editors__.index(editor)
    self.__group_editors__.remove(editor)
    self.__group_buttons__.pop(editor)
    self.__group_strip__.removeTab(index)
    self.__group_stack__.removeWidget(editor)
    self._showCurrent()

  def setCurrent(self, editor: CodeEditor) -> None:
    """Shows an editor of the group."""
    index = self.__group_editors__.index(editor)
    self.__group_strip__.setCurrentIndex(index)
    self.__group_stack__.setCurrentWidget(editor)

  def stepTab(self, step: int) -> Optional[CodeEditor]:
    """Shows the editor a number of tabs to the right, or left, and
    gives it; None when the group has none."""
    current = self.getCurrent()
    if current is None:
      return None
    editors = self.__group_editors__
    chosen = editors[(editors.index(current) + step) % len(editors)]
    self.setCurrent(chosen)
    return chosen

  def renameKey(self, editor: CodeEditor) -> None:
    """Shows the new path of an editor's file as its tip."""
    index = self.__group_editors__.index(editor)
    self.__group_strip__.setTabToolTip(index, editor.getKey())

  def updateTitles(self) -> None:
    """Shows the name of each editor's file, with a dot while it is not
    saved."""
    strip = self.__group_strip__
    for index, editor in enumerate(self.__group_editors__):
      title = editor.getTitle() + (' •' if editor.isModified() else '')
      if strip.tabText(index) != title:
        strip.setTabText(index, title)
