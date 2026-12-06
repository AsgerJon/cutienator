"""ProjectFilesModel is the model of the tree of files of a project: Qt's
own, with the files and folders of the roles of the project marked."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QModelIndex, Qt
from cutienator.QtGui import QFileSystemModel, QFont

from ..cute_kit import Theme
from ._git_panel import GitPanel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional

  from cutienator.QtCore import QObject

  from ._project_file import ProjectFile


class ProjectFilesModel(QFileSystemModel):
  """
  The files of the folder of a project, as Qt's 'QFileSystemModel'
  gives them, with the files and folders of the roles of the project,
  see 'ProjectFile', drawn bold in the color of their role and telling
  their role in their tip: the sources blue, the tests green, the
  license, readme and the like yellow, the configuration orange. Any
  other file git says changed is drawn in the color of its change, as
  the panel Git draws it, see 'setGitStates'.

  The colors and the font are kept by the theme and here for as long as
  the model is: Qt reads them from the values given when it draws.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The color of the theme of each role.
  COLORS = {
      'sources': 'blue', 'tests': 'green', 'license': 'yellow',
      'readme': 'yellow', 'contributing': 'yellow', 'gitignore': 'yellow',
      'pyproject': 'orange', 'condaEnvironment': 'orange',
      'pipRequirements': 'orange',
  }
  #  The roles of Qt drawn anew: the color, the font and the tip.
  ROLES = (Qt.ItemDataRole.ForegroundRole.value,
           Qt.ItemDataRole.FontRole.value,
           Qt.ItemDataRole.ToolTipRole.value)

  #  Fallback Variables

  #  Private Variables
  __model_project__ = None
  __model_font__ = None
  __model_git__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> Optional[ProjectFile]:
    """Gives the project whose roles are marked, or None."""
    return self.__model_project__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setGitStates(self, states: Dict[str, str]) -> bool:
    """Sets the changes git tells, the kind of each by the whole path of
    its file, as 'modified'; tells whether they changed."""
    if states == self.__model_git__:
      return False
    self.__model_git__ = dict(states)
    return True

  def setProject(self, project: Optional[ProjectFile]) -> None:
    """Sets the project whose roles are marked; the view draws them
    anew, see 'ProjectTree.setProject'."""
    self.__model_project__ = project

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QObject] = None) -> None:
    """The model of no folder yet, no project."""
    super().__init__(parent)
    font = QFont()
    font.setBold(True)
    self.__model_font__ = font

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def data(self, index: QModelIndex, role: int = 0) -> Any:
    """Gives what Qt gives, but for the name of a file or a folder of a
    role of the project: bold, in the color of the role, its role in its
    tip; the QColor, QFont or text itself, which Qt takes as a QVariant."""
    project = self.__model_project__
    if index.column() != 0 or role not in self.ROLES:
      return super().data(index, role)
    path = self.filePath(index)
    found = None if project is None else project.findRoleAt(path)
    if found is None:
      told = self._findGitData(path, role)
      return super().data(index, role) if told is None else told
    if role == self.ROLES[0]:
      return Theme.getColor(self.COLORS.get(found.getKey(), 'blue'))
    if role == self.ROLES[1]:
      return self.__model_font__
    return '%s: %s' % (found.getLabel(), found.getWords())

  def _findGitData(self, path: str, role: int) -> Any:
    """Gives the color and the tip of a file git says changed, or None
    where it did not, or for the font."""
    kind = (self.__model_git__ or {}).get(os.path.normpath(path))
    if kind is None or role == self.ROLES[1]:
      return None
    if role == self.ROLES[0]:
      return Theme.getColor(GitPanel.COLORS[kind])
    return '%s since the last commit' % kind.capitalize()
