"""StartWindow is what CutiePy shows first: the projects opened before,
to choose one, and the ways to make a new one or open another."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QFont
from cutienator.QtWidgets import QFileDialog, QFrame, QHBoxLayout, QLabel
from cutienator.QtWidgets import QMessageBox, QVBoxLayout, QWidget

from ..cute_kit import Button, CheckBox, Row, RowList, SearchField, Theme
from ._fuzzy_match import FuzzyMatch
from ._ide_icons import IdeIcons
from ._new_project_dialog import NewProjectDialog
from ._project_maker import ProjectMaker

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional

  from ._session import Session


class StartWindow(QWidget):
  """
  The first window of CutiePy, before a project is open: at the left
  its name, New Project..., Open... and whether to show this window at
  start; at the right the projects opened before, the last first, with
  a field to find one by its name or folder. A click marks a project;
  Open Project, a double click or Return opens the one marked; one whose
  folder is gone is offered to be taken off the list, as Remove from
  List does for any.

  It reads the recent projects of a 'Session', and keeps the session's
  setting 'startWindow' and its list of projects there. The function of
  'setOpenAction' is given the folder to open.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def showPath(path: str) -> str:
    """Gives a path with the home folder as '~'."""
    home = os.path.expanduser('~')
    if path == home or path.startswith(home + os.sep):
      return '~' + path[len(home):]
    return path

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The colors of the badges of the projects, by their names.
  BADGES = ('blue', 'green', 'violet', 'orange', 'cyan', 'yellow')

  #  Fallback Variables

  #  Private Variables
  __start_session__ = None
  __open_action__ = None
  __setup_action__ = None
  __project_list__ = None
  __search_field__ = None
  __start_check__ = None
  #  Python keeps the buttons, or Qt's calls of their functions would
  #  find them gone.
  __start_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getList(self) -> RowList:
    """Gives the list of the projects."""
    return self.__project_list__

  def getSearchField(self) -> SearchField:
    """Gives the field that finds a project."""
    return self.__search_field__

  def getStartCheck(self) -> CheckBox:
    """Gives the box of whether to show this window at start."""
    return self.__start_check__

  def findRows(self, text: str) -> List[Row]:
    """Gives the rows of the projects opened before that match a text:
    their names by the letters typed in order, as 'FuzzyMatch' finds
    them, the best first; else their folders holding the text as typed.
    With no text, all of them, the last opened first."""
    rows = []
    for order, folder in enumerate(
        self.__start_session__.getRecentFolders()):
      name = os.path.basename(folder.rstrip(os.sep)) or folder
      shown = self.showPath(folder)
      score = 0.0
      if text:
        found = FuzzyMatch.score(text, name)
        if found is not None:
          score = found[0] + 1000.0
        elif text.lower() not in shown.lower():
          continue
      there = os.path.isdir(folder)
      color = self.BADGES[sum(map(ord, name)) % len(self.BADGES)]
      rows.append((-score, order, Row(
          name, shown if there else '%s  (not found)' % shown,
          (name[:1].upper(), color if there else 'muted'), folder)))
    rows.sort(key=lambda item: item[:2])
    return [row for _, _, row in rows]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSetupAction(self, action: Callable[[], None]) -> None:
    """Sets the function that makes the environment of the project just
    opened, called after New Project where it asks for it."""
    self.__setup_action__ = action

  def setOpenAction(self, action: Callable[[str], None]) -> None:
    """Sets the function given the folder of the project to open."""
    self.__open_action__ = action

  def setSession(self, session: Session) -> None:
    """Shows the projects of a session, and its setting of whether to
    show this window at start."""
    self.__start_session__ = session
    self.__start_check__.setChecked(
        session.getSettings().get('startWindow'))
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteCurrent(self) -> None:
    """Lets Open Project and Remove from List be pressed only while a
    project is marked."""
    marked = self.__project_list__.getCurrent() is not None
    for button in self.__start_buttons__[2:]:
      button.setEnabled(marked)

  def _noteStartCheck(self, checked: bool) -> None:
    """Keeps whether to show this window at start."""
    session = self.__start_session__
    session.setSettings(session.getSettings().replace(startWindow=checked))
    self._save()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The window, with no projects until 'setSession'."""
    super().__init__(parent)
    self.setWindowTitle('Welcome to CutiePy')
    self.setWindowIcon(IdeIcons.createAppIcon())
    self.resize(860, 540)
    side = QFrame()
    side.setAutoFillBackground(True)
    palette = side.palette()
    palette.setColor(side.backgroundRole(), Theme.getColor('window'))
    side.setPalette(palette)
    side.setFixedWidth(250)
    title = QLabel('CutiePy')
    font = QFont(title.font())
    font.setPointSizeF(font.pointSizeF() * 2.0)
    font.setBold(True)
    title.setFont(font)
    tagline = QLabel('A Python IDE, made with cutienator.')
    tagline.setWordWrap(True)
    tagline.setStyleSheet('color: %s' % Theme.getColor('muted').name())
    new, opened, removed = (Button('New Project...'), Button('Open...'),
                            Button('Remove from List'))
    chosen = Button('Open Project')
    new.setAction(self.newProject)
    opened.setAction(self.openOther)
    removed.setAction(self.removeCurrent)
    chosen.setAction(self._chooseCurrent)
    check = CheckBox('Show this window at start')
    check.setAction(self._noteStartCheck)
    left = QVBoxLayout(side)
    left.setContentsMargins(20, 24, 20, 20)
    left.addWidget(title)
    left.addWidget(tagline)
    left.addSpacing(24)
    left.addWidget(new)
    left.addWidget(opened)
    left.addStretch(1)
    left.addWidget(check)
    search = SearchField()
    search.setPlaceholderText('Find a project by its name or folder')
    search.setChangeAction(lambda text: self.refresh())
    search.setKeyAction(Qt.Key.Key_Down, lambda: self._stepList(1))
    search.setKeyAction(Qt.Key.Key_Up, lambda: self._stepList(-1))
    search.setKeyAction(Qt.Key.Key_Return, self._chooseCurrent)
    search.setKeyAction(Qt.Key.Key_Enter, self._chooseCurrent)
    projects = RowList()
    projects.setEmptyText('No projects yet: make one with New '
                          'Project..., or open a folder with Open....')
    projects.setChooseAction(self._choose)
    projects.setCurrentAction(lambda row: self._noteCurrent())
    under = QHBoxLayout()
    under.addWidget(removed)
    under.addStretch(1)
    under.addWidget(chosen)
    right = QVBoxLayout()
    right.setContentsMargins(16, 16, 16, 12)
    right.addWidget(search)
    right.addWidget(projects, 1)
    right.addLayout(under)
    layout = QHBoxLayout(self)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)
    layout.addWidget(side)
    layout.addLayout(right, 1)
    self.__project_list__, self.__search_field__ = projects, search
    self.__start_check__ = check
    self.__start_buttons__ = (new, opened, removed, chosen)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _save(self) -> None:
    """Writes the session, telling when it cannot."""
    try:
      self.__start_session__.save()
    except OSError as refusal:
      QMessageBox.warning(self, 'CutiePy', 'CutiePy could not write %s: '
                          '%s' % (self.__start_session__.getPath(),
                                  refusal))

  def _stepList(self, steps: int) -> None:
    """Moves the project chosen in the list, from the field."""
    self.__project_list__.moveCurrent(steps)

  def _chooseCurrent(self) -> None:
    """Opens the project chosen in the list, from the field."""
    row = self.__project_list__.getCurrent()
    if row is not None:
      self._choose(row)

  def _choose(self, row: Row) -> None:
    """Opens the project of a row; one whose folder is gone is offered
    to be taken off the list."""
    folder = row.getPayload()
    if not os.path.isdir(folder):
      answer = QMessageBox.question(
          self, 'CutiePy', "'%s' is not there any more. Take it off the "
          'list?' % folder)
      if answer == QMessageBox.StandardButton.Yes:
        self.removeFolder(folder)
      return
    self.openFolder(folder)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def refresh(self) -> None:
    """Shows the projects that match the text of the field, the first
    chosen."""
    rows = self.findRows(self.__search_field__.text())
    self.__project_list__.setRows(rows)
    if rows:
      self.__project_list__.setCurrentIndex(0, False)
    self._noteCurrent()

  def openFolder(self, folder: str) -> None:
    """Gives the folder of a project to the function of opening."""
    if self.__open_action__ is not None:
      self.__open_action__(os.path.abspath(folder))

  def openOther(self) -> None:
    """Asks for a folder, and opens it."""
    recent = self.__start_session__.getRecentFolders()
    chosen = QFileDialog.getExistingDirectory(
        self, 'Open', ProjectMaker.findPlace(recent))
    if chosen:
      self.openFolder(chosen)

  def newProject(self) -> None:
    """Asks for a new project, makes it, and opens it; makes its
    environment where New Project asks for it, see 'setSetupAction'."""
    recent = self.__start_session__.getRecentFolders()
    dialog = NewProjectDialog(ProjectMaker.findPlace(recent), self)
    dialog.exec()
    if dialog.getMade() is not None:
      self.openFolder(dialog.getMade())
      if dialog.isSetupAsked() and self.__setup_action__ is not None:
        self.__setup_action__()

  def removeFolder(self, folder: str) -> None:
    """Takes a project off the list; its folder stays as it is."""
    self.__start_session__.removeRecentFolder(folder)
    self._save()
    self.refresh()

  def removeCurrent(self) -> None:
    """Takes the project chosen off the list."""
    row = self.__project_list__.getCurrent()
    if row is not None:
      self.removeFolder(row.getPayload())
