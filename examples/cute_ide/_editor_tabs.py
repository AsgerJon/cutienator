"""EditorTabs holds the editors of the files open in Cute IDE, a tab
each."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QStackedWidget, QTabBar, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Button
from ._code_editor import CodeEditor
from ._tab_strip import TabStrip
from ._welcome_view import WelcomeView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional


class EditorTabs(QWidget):
  """
  The editors of the files open: a 'TabStrip' over a stack of
  'CodeEditor's, one shown, and a 'WelcomeView' when none is open.
  Each tab shows the name of its file, a dot while it is not saved,
  the path as its tip, and a button that closes it.

  The window gives it functions: one that makes each new editor ready
  (its keys and actions), one told the editor shown when it changes,
  and one asked whether an editor not saved may be closed, which may
  save it first.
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
  __tabs_editors__ = None
  __tabs_strip__ = None
  __tabs_stack__ = None
  __tabs_welcome__ = None
  __tabs_layout__ = None
  __untitled_count__ = 0
  __told_editor__ = None
  __prepare_action__ = None
  __current_action__ = None
  __close_question__ = None
  __closed_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEditors(self) -> List[CodeEditor]:
    """Gives the editors in the order of their tabs."""
    if self.__tabs_editors__ is None:
      self.__tabs_editors__ = []
    return list(self.__tabs_editors__)

  def getCurrent(self) -> Optional[CodeEditor]:
    """Gives the editor shown, or None."""
    index = self.__tabs_strip__.currentIndex()
    editors = self.getEditors()
    return editors[index] if 0 <= index < len(editors) else None

  def findEditor(self, path: str) -> Optional[CodeEditor]:
    """Gives the editor of a file, or None."""
    path = os.path.abspath(path)
    for editor in self.getEditors():
      if editor.getPath() == path:
        return editor
    return None

  def getStrip(self) -> TabStrip:
    """Gives the strip of tabs."""
    return self.__tabs_strip__

  def getLayout(self) -> QVBoxLayout:
    """Gives the layout, where the window puts its find bar."""
    return self.__tabs_layout__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPrepareAction(self, action: Callable[[CodeEditor], None]) -> None:
    """Sets the function that makes each new editor ready."""
    self.__prepare_action__ = action

  def setCurrentAction(self, action: Callable[[Optional[CodeEditor]], None]
                       ) -> None:
    """Sets the function told the editor shown, or None."""
    self.__current_action__ = action

  def setCloseQuestion(self, question: Callable[[CodeEditor], bool]) -> None:
    """Sets the function asked whether an editor not saved may close."""
    self.__close_question__ = question

  def setClosedAction(self, action: Callable[[CodeEditor], None]) -> None:
    """Sets the function told of an editor about to close, once it is
    sure to."""
    self.__closed_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteStrip(self) -> None:
    """A tab may have been chosen or moved: reads the order of the tabs
    by their tips, and shows the editor of the current one."""
    strip = self.__tabs_strip__
    byKey = {editor.getKey(): editor for editor in self.getEditors()}
    order = [byKey[strip.tabToolTip(i)] for i in range(strip.count())
             if strip.tabToolTip(i) in byKey]
    if len(order) == len(byKey):
      self.__tabs_editors__ = order
    current = self.getCurrent()
    if current is not None:
      self.__tabs_stack__.setCurrentWidget(current)
    else:
      self.__tabs_stack__.setCurrentWidget(self.__tabs_welcome__)
    self._noteCurrent()

  def _noteCurrent(self) -> None:
    """Tells the function of the current editor when it changed."""
    current = self.getCurrent()
    if current is self.__told_editor__:
      return
    self.__told_editor__ = current
    if self.__current_action__ is not None:
      self.__current_action__(current)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """No editors yet: the welcome shown."""
    super().__init__(parent)
    layout = QVBoxLayout(self)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    strip = TabStrip()
    strip.setNoteAction(self._noteStrip)
    strip.setCloseAction(lambda index: self.closeEditor(
        self.getEditors()[index]))
    stack = QStackedWidget()
    welcome = WelcomeView()
    stack.addWidget(welcome)
    layout.addWidget(strip)
    layout.addWidget(stack, 1)
    self.__tabs_strip__, self.__tabs_stack__ = strip, stack
    self.__tabs_welcome__, self.__tabs_layout__ = welcome, layout

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _addEditor(self, editor: CodeEditor) -> None:
    """Gives an editor its tab, with a button to close it, and shows
    it."""
    if self.__tabs_editors__ is None:
      self.__tabs_editors__ = []
    if self.__prepare_action__ is not None:
      self.__prepare_action__(editor)
    strip = self.__tabs_strip__
    index = strip.addTab(editor.getTitle())
    strip.setTabToolTip(index, editor.getKey())
    button = Button('×')
    button.setFlat(True)
    button.setFixedSize(QSize(18, 18))
    button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    button.setToolTip('Close  (Ctrl+W)')
    button.setAction(lambda: self.closeEditor(editor))
    strip.setTabButton(index, QTabBar.ButtonPosition.RightSide, button)
    self.__tabs_stack__.addWidget(editor)
    self.__tabs_editors__.append(editor)
    self.setCurrent(editor)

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

  def openFile(self, path: str) -> CodeEditor:
    """
    Shows the editor of a file, opening it if not open.

    Raises
    ------

    OSError
      The file cannot be read.
    UnicodeDecodeError
      The file is not UTF-8.
    """
    found = self.findEditor(path)
    if found is not None:
      self.setCurrent(found)
      return found
    editor = CodeEditor()
    editor.loadFile(path)
    self._addEditor(editor)
    return editor

  def newFile(self) -> CodeEditor:
    """Opens an editor of a new file of Python, not saved yet."""
    self.__untitled_count__ += 1
    editor = CodeEditor()
    editor.setUntitledName('Untitled-%d' % self.__untitled_count__)
    self._addEditor(editor)
    return editor

  def setCurrent(self, editor: CodeEditor) -> None:
    """Shows an editor, and gives it the keys."""
    index = self.getEditors().index(editor)
    self.__tabs_strip__.setCurrentIndex(index)
    self.__tabs_stack__.setCurrentWidget(editor)
    editor.setFocus()
    self._noteCurrent()

  def stepTab(self, step: int) -> None:
    """Shows the editor a number of tabs to the right, or left."""
    editors = self.getEditors()
    current = self.getCurrent()
    if current is None:
      return
    index = (editors.index(current) + step) % len(editors)
    self.setCurrent(editors[index])

  def closeEditor(self, editor: CodeEditor, ask: bool = True) -> bool:
    """Closes an editor, asking first when it is not saved; tells
    whether it closed."""
    question = self.__close_question__
    if ask and editor.isModified() and question is not None:
      if not question(editor):
        return False
    if self.__closed_action__ is not None:
      self.__closed_action__(editor)
    editors = self.getEditors()
    index = editors.index(editor)
    self.__tabs_strip__.removeTab(index)
    self.__tabs_stack__.removeWidget(editor)
    self.__tabs_editors__.remove(editor)
    editor.hide()
    editor.setParent(None)
    editor.deleteLater()
    self._noteStrip()
    current = self.getCurrent()
    if current is not None:
      current.setFocus()
    return True

  def renameKey(self, editor: CodeEditor) -> None:
    """Shows the new name and path of an editor's file, as after it is
    saved somewhere else."""
    index = self.getEditors().index(editor)
    self.__tabs_strip__.setTabToolTip(index, editor.getKey())
    self.updateTitles()

  def updateTitles(self) -> None:
    """Shows a dot on the tab of each editor not saved."""
    strip = self.__tabs_strip__
    for index, editor in enumerate(self.getEditors()):
      title = editor.getTitle() + (' •' if editor.isModified() else '')
      if strip.tabText(index) != title:
        strip.setTabText(index, title)
