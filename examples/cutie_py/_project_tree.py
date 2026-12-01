"""ProjectTree shows the files of the folder open in CutiePy."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QFile, Qt
from cutienator.QtWidgets import QApplication, QInputDialog, QMessageBox
from cutienator.QtWidgets import QTreeView, QWidget

from ..cute_kit import Command, Menu
from ._project_files_model import ProjectFilesModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtCore import QModelIndex

  from ._project_file import ProjectFile
  from cutienator.QtGui import QContextMenuEvent, QKeyEvent, QMouseEvent

  Change = Callable[[str, str, Optional[str]], None]


class ProjectTree(QTreeView):
  """
  The files of the folder open, as Qt's own 'QFileSystemModel' gives
  them, which reads folders as they are opened and follows what changes
  on the disk. A double click or Return opens a file. The menu of the
  right button makes files and folders, renames them, moves them to the
  trash of the system, and copies a path; and marks a file or a folder
  for a role in the project, see 'ProjectFile', by Mark As, the roles
  that fit it offered, the one it has checked. The files and folders of
  the roles are drawn bold in their colors, see 'ProjectFilesModel'.

  The window is told of each change it makes, by the function of
  changes: 'created', 'renamed' or 'removed', with the path, and the new
  path of a rename, so it can follow with its editors and its index.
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
  __tree_model__ = None
  __tree_root__ = None
  __open_action__ = None
  __change_action__ = None
  __tree_menu__ = None
  __tree_commands__ = None
  __menu_target__ = None
  __mark_menu__ = None
  __mark_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getModel(self) -> ProjectFilesModel:
    """Gives the model of the files."""
    return self.__tree_model__

  def getProject(self) -> Optional[ProjectFile]:
    """Gives the project whose roles the tree shows, or None."""
    return self.__tree_model__.getProject()

  def getMarkMenu(self) -> Menu:
    """Gives the menu Mark As of the menu of the right button."""
    self._getMenu()
    return self.__mark_menu__

  def getRoot(self) -> Optional[str]:
    """Gives the folder shown."""
    return self.__tree_root__

  def _getFolder(self) -> str:
    """Gives the folder the menu works in: the one clicked, the one of
    the file clicked, or the root."""
    target = self.__menu_target__
    if target is None:
      return self.__tree_root__
    return target if os.path.isdir(target) else os.path.dirname(target)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRoot(self, folder: str) -> None:
    """Shows the files of a folder."""
    folder = os.path.abspath(folder)
    self.__tree_root__ = folder
    model = self.__tree_model__
    model.setRootPath(folder)
    self.setRootIndex(model.index(folder))

  def setOpenAction(self, action: Callable[[str], None]) -> None:
    """Sets the function given the path of a file to open."""
    self.__open_action__ = action

  def setProject(self, project: Optional[ProjectFile]) -> None:
    """Sets the project whose roles the tree shows, and draws them."""
    self.__tree_model__.setProject(project)
    self.viewport().update()

  def setMarkAction(self, action: Callable[[str, Optional[str]], None]
                    ) -> None:
    """Sets the function given the key of a role and the path marked
    for it, or None to take the mark away."""
    self.__mark_action__ = action

  def setChangeAction(self, action: Change) -> None:
    """Sets the function told of each change made; see the class."""
    self.__change_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _tell(self, kind: str, path: str, new: Optional[str] = None) -> None:
    """Tells the function of changes."""
    if self.__change_action__ is not None:
      self.__change_action__(kind, path, new)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A tree of no folder yet."""
    super().__init__(parent)
    model = ProjectFilesModel(self)
    self.__tree_model__ = model
    self.setModel(model)
    for column in (1, 2, 3):
      self.setColumnHidden(column, True)
    self.setHeaderHidden(True)
    self.setAnimated(False)
    self.setIndentation(14)
    self.setUniformRowHeights(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getMenu(self) -> Menu:
    """Gives the menu of the right button, made once."""
    if self.__tree_menu__ is not None:
      return self.__tree_menu__
    menu = Menu('Files', self)
    commands = {}
    for key, text, action in (
        ('python', 'New Python File...', lambda: self.newFile(True)),
        ('file', 'New File...', lambda: self.newFile(False)),
        ('folder', 'New Folder...', self.newFolder),
        ('line1', None, None),
        ('rename', 'Rename...', self.renameTarget),
        ('delete', 'Move to Trash', self.deleteTarget),
        ('line2', None, None),
        ('copy', 'Copy Path', self.copyPath),
        ('line3', None, None)):
      if text is None:
        commands[key] = menu.addSeparator()
        continue
      command = Command(text, menu)
      command.setAction(action)
      menu.addAction(command)
      commands[key] = command
    marks = Menu('Mark As', menu)
    marks.setToolTipsVisible(True)
    menu.addMenu(marks)
    self.__mark_menu__ = marks
    self.__tree_menu__, self.__tree_commands__ = menu, commands
    return menu

  def fillMarkMenu(self, target: Optional[str]) -> None:
    """Fills the menu Mark As for a file or a folder: each role of the
    project that fits it, the one it has checked, and Unmark where it is
    marked; nothing where there is no project or no target."""
    self._getMenu()
    marks = self.__mark_menu__
    marks.clear()
    project = self.getProject()
    if project is None or target is None:
      marks.menuAction().setVisible(False)
      return
    marks.menuAction().setVisible(True)
    folder, now = os.path.isdir(target), project.findRoleAt(target)
    for role in project.getRoles():
      if role.isFolder() != folder:
        continue
      command = Command(role.getLabel(), marks)
      command.setCheckable(True)
      command.setChecked(now is not None and now.getKey() == role.getKey())
      command.setToolTip(role.getWords())
      command.setAction(lambda key=role.getKey(): self.markTarget(key))
      marks.addAction(command)
    if now is not None:
      marks.addSeparator()
      command = Command('Unmark %s' % now.getLabel(), marks)
      command.setAction(lambda key=now.getKey(): self._mark(key, None))
      marks.addAction(command)

  def markTarget(self, key: str) -> None:
    """Marks the file or folder the menu was opened on for a role."""
    if self.__menu_target__ is not None:
      self._mark(key, self.__menu_target__)

  def _mark(self, key: str, path: Optional[str]) -> None:
    """Tells the function of marks of a mark, and draws the tree anew."""
    if self.__mark_action__ is not None:
      self.__mark_action__(key, path)
    self.viewport().update()

  def _ask(self, title: str, label: str, text: str = '') -> Optional[str]:
    """Asks for a name; gives None when cancelled or empty."""
    answer, ok = QInputDialog.getText(self, title, label, text=text)
    answer = answer.strip()
    return answer if ok and answer else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    """Opens the file double clicked; a folder opens as Qt does."""
    index = self.indexAt(event.position().toPoint())
    if index.isValid() and not self.__tree_model__.isDir(index):
      self._open(index)
      return
    super().mouseDoubleClickEvent(event)

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Opens the current file by Return."""
    Key = Qt.Key
    if event.key() in (Key.Key_Return.value, Key.Key_Enter.value):
      index = self.currentIndex()
      if index.isValid() and not self.__tree_model__.isDir(index):
        self._open(index)
        return
    super().keyPressEvent(event)

  def contextMenuEvent(self, event: QContextMenuEvent) -> None:
    """Shows the menu of the files, for the one under the mouse."""
    index = self.indexAt(event.pos())
    target = self.__tree_model__.filePath(index) if index.isValid() else None
    self.__menu_target__ = target
    menu = self._getMenu()
    for key in ('rename', 'delete', 'copy', 'line1', 'line2', 'line3'):
      self.__tree_commands__[key].setVisible(target is not None)
    self.fillMarkMenu(target)
    menu.exec(event.globalPos())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _open(self, index: QModelIndex) -> None:
    """Gives the path of a file to the function of opening."""
    if self.__open_action__ is not None:
      self.__open_action__(self.__tree_model__.filePath(index))

  def selectPath(self, path: str) -> None:
    """Makes the row of a file current and shows it."""
    index = self.__tree_model__.index(path)
    if index.isValid():
      self.setCurrentIndex(index)
      self.scrollTo(index)

  def newFile(self, python: bool) -> None:
    """Asks for a name and makes an empty file of it, and opens it; a
    file of Python gets '.py' when no suffix is given."""
    title = 'New Python File' if python else 'New File'
    name = self._ask(title, 'Name of the file:')
    if name is None:
      return
    if python and not os.path.splitext(name)[1]:
      name += '.py'
    path = os.path.join(self._getFolder(), name)
    if os.path.exists(path):
      QMessageBox.warning(self, title, "'%s' is there already." % name)
      return
    with open(path, 'x', encoding='utf-8'):
      pass
    self._tell('created', path)
    if self.__open_action__ is not None:
      self.__open_action__(path)

  def newFolder(self) -> None:
    """Asks for a name and makes a folder of it."""
    name = self._ask('New Folder', 'Name of the folder:')
    if name is None:
      return
    path = os.path.join(self._getFolder(), name)
    if os.path.exists(path):
      QMessageBox.warning(self, 'New Folder', "'%s' is there already." % (
          name,))
      return
    os.makedirs(path)
    self._tell('created', path)

  def renameTarget(self) -> None:
    """Asks for a new name of the file or folder clicked."""
    old = self.__menu_target__
    if old is None:
      return
    name = self._ask('Rename', 'New name:', os.path.basename(old))
    if name is None or name == os.path.basename(old):
      return
    new = os.path.join(os.path.dirname(old), name)
    if os.path.exists(new):
      QMessageBox.warning(self, 'Rename', "'%s' is there already." % name)
      return
    os.rename(old, new)
    self._tell('renamed', old, new)

  def deleteTarget(self) -> None:
    """Moves the file or folder clicked to the trash, once asked."""
    path = self.__menu_target__
    if path is None:
      return
    box = QMessageBox(self)
    box.setIcon(QMessageBox.Icon.Warning)
    box.setWindowTitle('Move to Trash')
    box.setText("Move '%s' to the trash?" % os.path.basename(path))
    Role = QMessageBox.ButtonRole
    box.addButton('Move to Trash', Role.DestructiveRole)
    cancel = box.addButton('Cancel', Role.RejectRole)
    box.setDefaultButton(cancel)
    box.setEscapeButton(cancel)
    box.exec()
    clicked = box.clickedButton()
    if clicked is None:
      return
    if box.buttonRole(clicked) is not Role.DestructiveRole:
      return
    if not QFile(path).moveToTrash():
      QMessageBox.warning(self, 'Move to Trash',
                          "'%s' could not be moved to the trash." % path)
      return
    self._tell('removed', path)

  def copyPath(self) -> None:
    """Puts the path clicked on the clipboard."""
    if self.__menu_target__ is not None:
      QApplication.clipboard().setText(self.__menu_target__)
