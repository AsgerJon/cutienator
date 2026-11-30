"""EditorTabs holds the editors of the files open in Cute IDE, in one
group of tabs or several, split side by side or one over the other."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QSplitter, QVBoxLayout, QWidget

from ._code_editor import CodeEditor
from ._editor_group import EditorGroup

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

  from cutienator.QtCore import QPoint

  from ._tab_strip import TabStrip


class EditorTabs(QWidget):
  """
  The editors of the files open, in 'EditorGroup's: one at first, more
  when split, side by side ('right') or one over the other ('down'),
  in a splitter whose handles the user drags. One group is active: the
  one whose editor last took the keys. Files open in it, and the
  commands of the window act on its editor shown.

  'split' shows the editor shown again in a new group, as a twin of it
  (see 'CodeEditor.createTwin'): one file, two views. 'moveEditor'
  moves an editor to another group. A group left with no editors goes,
  unless it is the last; 'unsplit' moves the tabs of a group into the
  one before it.

  'getEditors' gives one editor for each file open, which is what the
  window saves, asks about and keeps marks of; 'getViews' gives every
  editor, twins too, which is what takes settings, colors and fonts.

  The window gives it functions: one that makes each new editor ready
  (its keys and actions), one told the editor shown when it changes,
  one asked whether an editor not saved may be closed, which may save
  it first, one told of a file about to close, and one given an editor
  whose tab was clicked by the right button, with the place on the
  screen.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  ORIENTATIONS = {'right': Qt.Orientation.Horizontal,
                  'down': Qt.Orientation.Vertical}

  #  Fallback Variables

  #  Private Variables
  __tabs_groups__ = None
  __active_group__ = None
  __tabs_splitter__ = None
  __tabs_layout__ = None
  __untitled_count__ = 0
  __told_editor__ = None
  __prepare_action__ = None
  __current_action__ = None
  __close_question__ = None
  __closed_action__ = None
  __menu_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getGroups(self) -> List[EditorGroup]:
    """Gives the groups, the first at the left or the top."""
    return list(self.__tabs_groups__)

  def getActive(self) -> EditorGroup:
    """Gives the group files open in."""
    return self.__active_group__

  def getOrientation(self) -> str:
    """Gives 'right' when the groups are side by side, 'down' when one
    is over the other."""
    if self.__tabs_splitter__.orientation() == Qt.Orientation.Vertical:
      return 'down'
    return 'right'

  def getViews(self) -> List[CodeEditor]:
    """Gives every editor, group by group, in the order of their tabs."""
    return [editor for group in self.__tabs_groups__
            for editor in group.getEditors()]

  def getEditors(self) -> List[CodeEditor]:
    """Gives an editor of each file open: the one in the active group
    where it has one, else the first; in the order of the views."""
    active = self.__active_group__.getEditors()
    chosen, seen = [], set()  # type: List[CodeEditor], set
    for editor in self.getViews():
      family = editor.getFamily()
      if id(family[0]) in seen:
        continue
      seen.add(id(family[0]))
      chosen.append(next((one for one in family if one in active), editor))
    return chosen

  def getCurrent(self) -> Optional[CodeEditor]:
    """Gives the editor shown in the active group, or None."""
    return self.__active_group__.getCurrent()

  def getShown(self) -> List[CodeEditor]:
    """Gives the editor shown in each group that has one."""
    return [group.getCurrent() for group in self.__tabs_groups__
            if group.getCurrent() is not None]

  def findEditor(self, path: str) -> Optional[CodeEditor]:
    """Gives the editor of a file, the one in the active group where it
    has one, or None."""
    return self.findKey(os.path.abspath(path))

  def findKey(self, key: str) -> Optional[CodeEditor]:
    """Gives the editor of a file by its path or the name of a file not
    saved yet, the one in the active group where it has one, or None."""
    found = self.__active_group__.findEditor(key)
    if found is not None:
      return found
    for group in self.__tabs_groups__:
      found = group.findEditor(key)
      if found is not None:
        return found
    return None

  def findGroup(self, editor: CodeEditor) -> EditorGroup:
    """
    Gives the group of an editor.

    Raises
    ------

    ValueError
      The editor is in no group.
    """
    for group in self.__tabs_groups__:
      if editor in group.getEditors():
        return group
    raise ValueError('The editor of %s is in no group.' % editor.getKey())

  def getStrip(self) -> TabStrip:
    """Gives the strip of tabs of the active group."""
    return self.__active_group__.getStrip()

  def getLayout(self) -> QVBoxLayout:
    """Gives the layout, where the window puts its find bar."""
    return self.__tabs_layout__

  def getSplitter(self) -> QSplitter:
    """Gives the splitter holding the groups."""
    return self.__tabs_splitter__

  def getRecord(self) -> Dict[str, Any]:
    """Gives the groups as the session keeps them: how they are split,
    the files of each by path, each with the place of its cursor, the
    file shown in each, and which group is active; files not saved yet
    are left out, and a group left with none."""
    groups = []
    for group in self.__tabs_groups__:
      files = [[editor.getPath(), editor.textCursor().position()]
               for editor in group.getEditors()
               if editor.getPath() is not None]
      if not files:
        continue
      current = group.getCurrent()
      groups.append({'files': files, 'current': None if current is None
                     else current.getPath()})
    active = self.__tabs_groups__.index(self.__active_group__)
    return {'orientation': self.getOrientation(), 'groups': groups,
            'active': min(active, max(len(groups) - 1, 0))}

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
    """Sets the function told of the last editor of a file about to
    close, once it is sure to."""
    self.__closed_action__ = action

  def setMenuAction(self, action: Callable[[CodeEditor, QPoint], None]
                    ) -> None:
    """Sets the function given an editor whose tab was clicked by the
    right button, and the place on the screen; the editor is shown
    first."""
    self.__menu_action__ = action

  def setActive(self, group: EditorGroup) -> None:
    """Makes a group the one files open in, and tells of its editor."""
    self.__active_group__ = group
    self._noteCurrent()

  def setOrientation(self, orientation: str) -> None:
    """
    Puts the groups side by side, by 'right', or one over the other, by
    'down'.

    Raises
    ------

    KeyError
      The orientation is neither.
    """
    if orientation not in self.ORIENTATIONS:
      raise KeyError("Groups go 'right' or 'down', not %r." % orientation)
    wanted = self.ORIENTATIONS[orientation]
    if self.__tabs_splitter__.orientation() != wanted:
      self.__tabs_splitter__.setOrientation(wanted)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteGroup(self, group: EditorGroup) -> None:
    """A tab of a group was chosen: that group is the active one."""
    self.__active_group__ = group
    current = group.getCurrent()
    if current is not None:
      current.setFocus()
    self._noteCurrent()

  def _noteFocus(self, editor: CodeEditor) -> None:
    """An editor took the keys: its group is the active one."""
    for group in self.__tabs_groups__:
      if group.getCurrent() is editor:
        self.__active_group__ = group
        break
    self._noteCurrent()

  def _noteMenu(self, editor: CodeEditor, point: QPoint) -> None:
    """A tab was clicked by the right button: its editor is shown, and
    the function of menus is told."""
    self.setCurrent(editor)
    if self.__menu_action__ is not None:
      self.__menu_action__(editor, point)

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
    """One group, with no editors: the welcome shown."""
    super().__init__(parent)
    layout = QVBoxLayout(self)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    splitter = QSplitter(Qt.Orientation.Horizontal)
    splitter.setChildrenCollapsible(False)
    layout.addWidget(splitter, 1)
    self.__tabs_splitter__, self.__tabs_layout__ = splitter, layout
    self.__tabs_groups__ = []
    self.__active_group__ = self._addGroup()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _addGroup(self, after: Optional[EditorGroup] = None) -> EditorGroup:
    """Makes a group, after a group or last, and gives the groups even
    shares of the room."""
    group = EditorGroup()
    group.setNoteAction(self._noteGroup)
    group.setCloseAction(self.closeEditor)
    group.setMenuAction(self._noteMenu)
    groups = self.__tabs_groups__
    index = len(groups) if after is None else groups.index(after) + 1
    groups.insert(index, group)
    self.__tabs_splitter__.insertWidget(index, group)
    self._evenOut()
    return group

  def _dropGroup(self, group: EditorGroup) -> None:
    """Takes away a group with no editors, unless it is the last; the
    one before it, or after, is active if it was."""
    groups = self.__tabs_groups__
    if len(groups) < 2 or group.getEditors():
      return
    index = groups.index(group)
    groups.remove(group)
    group.hide()
    group.setParent(None)
    group.deleteLater()
    if self.__active_group__ is group:
      self.__active_group__ = groups[max(index - 1, 0)]
    self._evenOut()

  def _evenOut(self) -> None:
    """Gives each group an even share of the room."""
    splitter, count = self.__tabs_splitter__, len(self.__tabs_groups__)
    room = (splitter.width() if self.getOrientation() == 'right'
            else splitter.height())
    splitter.setSizes([max(room // count, 1)] * count)

  def _addEditor(self, editor: CodeEditor,
                 group: Optional[EditorGroup] = None) -> None:
    """Makes a new editor ready, gives it a tab in a group, the active
    one by default, and shows it."""
    if self.__prepare_action__ is not None:
      self.__prepare_action__(editor)
    editor.setFocusAction(self._noteFocus)
    group = self.__active_group__ if group is None else group
    current = group.getCurrent()
    index = None
    if current is not None:
      index = group.getEditors().index(current) + 1
    group.addEditor(editor, index)
    self.setCurrent(editor)

  def _dropView(self, editor: CodeEditor) -> None:
    """Takes an editor out of its group and its family, and lets it go;
    a group left with none goes too, unless it is the last."""
    group = self.findGroup(editor)
    group.removeEditor(editor)
    editor.leaveFamily()
    editor.hide()
    editor.setParent(None)
    editor.deleteLater()
    if not group.getEditors():
      self._dropGroup(group)
    self._noteCurrent()
    current = self.getCurrent()
    if current is not None:
      current.setFocus()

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
    Shows the editor of a file: the one in the active group, else one
    in another group, else a new one in the active group.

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
    """Opens an editor of a new file of Python, not saved yet, in the
    active group."""
    self.__untitled_count__ += 1
    editor = CodeEditor()
    editor.setUntitledName('Untitled-%d' % self.__untitled_count__)
    self._addEditor(editor)
    return editor

  def setCurrent(self, editor: CodeEditor) -> None:
    """Shows an editor, makes its group the active one, and gives it
    the keys."""
    group = self.findGroup(editor)
    group.setCurrent(editor)
    self.__active_group__ = group
    editor.setFocus()
    self._noteCurrent()

  def stepTab(self, step: int) -> None:
    """Shows the editor a number of tabs to the right, or left, in the
    active group."""
    chosen = self.__active_group__.stepTab(step)
    if chosen is not None:
      self.setCurrent(chosen)

  def stepGroup(self, step: int) -> None:
    """Makes the group a number of groups after, or before, the active
    one, and gives its editor the keys."""
    groups = self.__tabs_groups__
    index = groups.index(self.__active_group__)
    group = groups[(index + step) % len(groups)]
    current = group.getCurrent()
    if current is not None:
      self.setCurrent(current)
    else:
      self.setActive(group)

  def closeEditor(self, editor: CodeEditor, ask: bool = True) -> bool:
    """Closes an editor, asking first when it is the last of its file
    and not saved; tells whether it closed. An editor whose file shows
    in another group closes without asking."""
    if len(editor.getFamily()) > 1:
      self._dropView(editor)
      return True
    question = self.__close_question__
    if ask and editor.isModified() and question is not None:
      if not question(editor):
        return False
    if self.__closed_action__ is not None:
      self.__closed_action__(editor)
    self._dropView(editor)
    return True

  def closeOthers(self, editor: CodeEditor) -> bool:
    """Closes the other editors of an editor's group, asking as
    'closeEditor' does; tells whether all closed."""
    group = self.findGroup(editor)
    for other in group.getEditors():
      if other is not editor and not self.closeEditor(other):
        return False
    return True

  def closeGroup(self, group: EditorGroup) -> bool:
    """Closes the editors of a group, asking as 'closeEditor' does;
    tells whether all closed."""
    for editor in group.getEditors():
      if not self.closeEditor(editor):
        return False
    return True

  def split(self, orientation: str) -> Optional[CodeEditor]:
    """
    Shows the editor shown again, as a twin, in a new group after the
    active one, 'right' of it or 'down' under it, and gives the twin;
    None when no editor is shown. Every group then goes that way.

    Raises
    ------

    KeyError
      The orientation is neither 'right' nor 'down'.
    """
    self.setOrientation(orientation)
    current = self.getCurrent()
    if current is None:
      return None
    group = self._addGroup(self.__active_group__)
    twin = current.createTwin()
    self._addEditor(twin, group)
    return twin

  def moveEditor(self, editor: CodeEditor, group: EditorGroup) -> None:
    """Moves an editor into a group, after the editor shown there, and
    shows it; where the group shows its file already, the editor closes
    and that one shows. A group left with none goes."""
    source = self.findGroup(editor)
    if source is group:
      self.setCurrent(editor)
      return
    relative = group.findRelative(editor)
    if relative is not None:
      self._dropView(editor)
      self.setCurrent(relative)
      return
    source.removeEditor(editor)
    current = group.getCurrent()
    index = None
    if current is not None:
      index = group.getEditors().index(current) + 1
    group.addEditor(editor, index)
    if not source.getEditors():
      self._dropGroup(source)
    self.setCurrent(editor)

  def splitAndMove(self, orientation: str) -> bool:
    """
    Moves the editor shown into a new group after the active one,
    'right' of it or 'down' under it; tells whether it did, which it
    does not where the editor is alone in its group.

    Raises
    ------

    KeyError
      The orientation is neither 'right' nor 'down'.
    """
    self.setOrientation(orientation)
    current = self.getCurrent()
    if current is None or len(self.__active_group__.getEditors()) < 2:
      return False
    group = self._addGroup(self.__active_group__)
    self.moveEditor(current, group)
    return True

  def moveToOpposite(self) -> bool:
    """Moves the editor shown into the next group; tells whether it
    did, which it does not with one group or no editor shown."""
    current = self.getCurrent()
    if current is None or len(self.__tabs_groups__) < 2:
      return False
    groups = self.__tabs_groups__
    index = groups.index(self.__active_group__)
    self.moveEditor(current, groups[(index + 1) % len(groups)])
    return True

  def unsplit(self, group: Optional[EditorGroup] = None) -> bool:
    """Moves the tabs of a group, the active one by default, into the
    group before it, or after it for the first, and takes it away;
    tells whether it did, which it does not with one group."""
    group = self.__active_group__ if group is None else group
    groups = self.__tabs_groups__
    if len(groups) < 2:
      return False
    index = groups.index(group)
    target = groups[index - 1] if index else groups[1]
    shown = group.getCurrent()
    for editor in group.getEditors():
      self.moveEditor(editor, target)
    self._dropGroup(group)
    if shown is not None and shown in target.getEditors():
      self.setCurrent(shown)
    elif shown is not None:
      relative = target.findRelative(shown)
      if relative is not None:
        self.setCurrent(relative)
    return True

  def unsplitAll(self) -> bool:
    """Moves every tab into the first group; tells whether there was
    more than one."""
    if len(self.__tabs_groups__) < 2:
      return False
    while len(self.__tabs_groups__) > 1:
      self.unsplit(self.__tabs_groups__[-1])
    return True

  def setRecord(self, record: Dict[str, Any],
                opened: Callable[[str], Optional[CodeEditor]]) -> None:
    """
    Puts the files open into the groups of a record of 'getRecord':
    'opened' opens a file in the active group, or shows it, and gives its
    editor, or None when it cannot. A file of a group already open in
    another is shown in both. Files not in the record stay in the first
    group.

    Raises
    ------

    KeyError
      The record's orientation is neither 'right' nor 'down'.
    """
    self.setOrientation(str(record.get('orientation', 'right')))
    for number, entry in enumerate(record.get('groups', ())):
      if number:
        self.__active_group__ = self._addGroup()
      group = self.__active_group__
      for path, position in entry.get('files', ()):
        editor = group.findEditor(os.path.abspath(path))
        other = self.findEditor(path)
        if editor is None and other is not None and number:
          editor = other.createTwin()
          self._addEditor(editor, group)
        elif editor is None:
          editor = opened(path)
          if editor is None:
            continue
          if editor not in group.getEditors():
            self.moveEditor(editor, group)
        cursor = editor.textCursor()
        cursor.setPosition(min(int(position),
                               editor.document().characterCount() - 1))
        editor.setTextCursor(cursor)
        editor.centerCursor()
      current = entry.get('current')
      shown = None if current is None else group.findEditor(
          os.path.abspath(current))
      if shown is not None:
        group.setCurrent(shown)
    groups = self.__tabs_groups__
    active = int(record.get('active', 0))
    chosen = groups[active] if 0 <= active < len(groups) else groups[0]
    current = chosen.getCurrent()
    if current is not None:
      self.setCurrent(current)
    else:
      self.setActive(chosen)

  def renameKey(self, editor: CodeEditor) -> None:
    """Shows the new name and path of an editor's file, as after it is
    saved somewhere else, in every group showing it."""
    for view in editor.getFamily():
      self.findGroup(view).renameKey(view)
    self.updateTitles()

  def updateTitles(self) -> None:
    """Shows a dot on the tab of each editor not saved."""
    for group in self.__tabs_groups__:
      group.updateTitles()
