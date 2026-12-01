"""ProjectDialog shows and edits the structure of a project: its kind, the
files and folders of its roles, and its environment of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtWidgets import QComboBox, QDialog, QFileDialog
from cutienator.QtWidgets import QFormLayout, QGridLayout, QGroupBox
from cutienator.QtWidgets import QHBoxLayout, QLabel, QLineEdit
from cutienator.QtWidgets import QMessageBox, QVBoxLayout, QWidget

from ..cute_kit import Button, Theme
from ._environment_manager import EnvironmentManager
from ._project_file import ProjectFile
from ._project_kind import ProjectKind
from ._project_templates import ProjectTemplates

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple


class ProjectDialog(QDialog):
  """
  The structure of a project, File > Project Structure: its kind; each
  role of its kind, see 'ProjectKind', with the file or folder it is,
  whether that is there, and buttons to choose another (Choose), to make
  it from its first text (Make, see 'ProjectTemplates', a license by the
  license and holder chosen) and to put it back where it usually is
  (Usual); and for a project of Python how its environment is made, see
  'EnvironmentManager', with what CutiePy finds of it.

  A role the project needs and lacks, the license, is told in red. The
  dialog edits a copy of the project: OK keeps it, see 'getProject';
  Make writes its file at once. Set Up Environment keeps it and asks the
  window to make the environment, see 'isSetupAsked'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  MANAGER_LABELS = (
      ('conda', 'conda or mamba, from conda-forge (recommended)'),
      ('venv', "Python's venv and pip (advanced)"),
      ('interpreter', 'A Python of my own (advanced)'),
  )

  #  Fallback Variables

  #  Private Variables
  __dialog_project__ = None
  __kind_box__ = None
  __role_rows__ = None
  __license_box__ = None
  __holder_field__ = None
  __manager_box__ = None
  __interpreter_field__ = None
  __environment_note__ = None
  __environment_group__ = None
  __setup_asked__ = False
  __dialog_accepted__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getProject(self) -> ProjectFile:
    """Gives the project as the dialog has it now."""
    return self.__dialog_project__

  def isAccepted(self) -> bool:
    """Tells whether OK or Set Up Environment closed the dialog."""
    return self.__dialog_accepted__

  def isSetupAsked(self) -> bool:
    """Tells whether Set Up Environment closed the dialog."""
    return self.__setup_asked__

  def getRowTexts(self) -> Dict[str, Tuple[str, str]]:
    """Gives, by the key of each role shown, the path shown and what is
    told of it."""
    return {key: (row[1].text(), row[2].text()) for key, row in
            self.__role_rows__.items() if not row[1].isHidden()}

  def getEnvironmentNote(self) -> str:
    """Gives what is told of the environment."""
    return self.__environment_note__.text()

  def getLicenseBox(self) -> QComboBox:
    """Gives the box of the license a new LICENSE is written with."""
    return self.__license_box__

  def getKindBox(self) -> QComboBox:
    """Gives the box of the kind of the project."""
    return self.__kind_box__

  def getManagerBox(self) -> QComboBox:
    """Gives the box of how the environment is made."""
    return self.__manager_box__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, project: ProjectFile,
               parent: Optional[QWidget] = None) -> None:
    """The dialog of a copy of a project."""
    super().__init__(parent)
    copy = ProjectFile(project.getRoot())
    copy.setRecord(project.getRecord())
    self.__dialog_project__ = copy
    self.setWindowTitle('Project Structure - %s' % os.path.basename(
        project.getRoot()))
    self.setMinimumWidth(760)
    kinds = QComboBox()
    for name in ProjectKind.getNames():
      kinds.addItem(ProjectKind.getLabel(name))
    kinds.setCurrentIndex(ProjectKind.getNames().index(copy.getKind()))
    kinds.currentIndexChanged.connect(self._chooseKind)
    self.__kind_box__ = kinds
    top = QFormLayout()
    top.addRow('Folder:', QLabel(project.getRoot()))
    top.addRow('Kind:', kinds)
    layout = QVBoxLayout(self)
    layout.addLayout(top)
    layout.addWidget(self._buildRoles())
    layout.addWidget(self._buildEnvironment())
    ok, cancel = Button('OK'), Button('Cancel')
    setup = Button('Set Up Environment')
    ok.setAction(self._accept)
    cancel.setAction(self.reject)
    setup.setAction(self._askSetup)
    ok.setDefault(True)
    buttons = QHBoxLayout()
    buttons.addWidget(setup)
    buttons.addStretch(1)
    buttons.addWidget(ok)
    buttons.addWidget(cancel)
    layout.addLayout(buttons)
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _buildRoles(self) -> QGroupBox:
    """Makes the rows of the roles: every role of every kind, those the
    kind chosen lacks hidden."""
    group = QGroupBox('Files and folders')
    grid = QGridLayout(group)
    rows, seen = {}, set()
    for kind in ProjectKind.getNames():
      for role in ProjectKind.findRoles(kind):
        if role.getKey() in seen:
          continue
        seen.add(role.getKey())
        line = len(rows)
        label, path, state = QLabel(role.getLabel()), QLineEdit(), QLabel()
        label.setToolTip(role.getWords())
        path.setReadOnly(True)
        choose, make, usual = (Button('Choose...'), Button('Make'),
                               Button('Usual'))
        key = role.getKey()
        choose.setAction(lambda key=key: self._choose(key))
        make.setAction(lambda key=key: self._make(key))
        usual.setAction(lambda key=key: self._putUsual(key))
        for column, widget in enumerate((label, path, state, choose, make,
                                         usual)):
          grid.addWidget(widget, line, column)
        rows[key] = (label, path, state, choose, make, usual)
    grid.setColumnStretch(1, 1)
    self.__role_rows__ = rows
    licenses = QComboBox()
    for name, words in ProjectTemplates.findLicenses().items():
      licenses.addItem(words)
    holder = QLineEdit(ProjectTemplates.findHolder())
    line = QHBoxLayout()
    line.addWidget(QLabel('A new LICENSE:'))
    line.addWidget(licenses, 1)
    line.addWidget(QLabel('Holder:'))
    line.addWidget(holder, 1)
    grid.addLayout(line, len(rows), 0, 1, 6)
    self.__license_box__, self.__holder_field__ = licenses, holder
    return group

  def _buildEnvironment(self) -> QGroupBox:
    """Makes the part of the environment of Python."""
    group = QGroupBox('Environment of Python')
    managers = QComboBox()
    for _, label in self.MANAGER_LABELS:
      managers.addItem(label)
    names = [name for name, _ in self.MANAGER_LABELS]
    managers.setCurrentIndex(names.index(
        self.__dialog_project__.getManager()))
    managers.currentIndexChanged.connect(self._chooseManager)
    interpreter = QLineEdit(self.__dialog_project__.getInterpreter())
    interpreter.setPlaceholderText('The path of the Python of your own')
    interpreter.textChanged.connect(self._typeInterpreter)
    browse = Button('...')
    browse.setAction(self._browseInterpreter)
    line = QHBoxLayout()
    line.addWidget(interpreter, 1)
    line.addWidget(browse)
    note = QLabel()
    note.setWordWrap(True)
    form = QFormLayout(group)
    form.addRow('Made by:', managers)
    form.addRow('Python:', line)
    form.addRow(note)
    self.__manager_box__, self.__interpreter_field__ = managers, interpreter
    self.__environment_note__ = note
    self.__environment_group__ = group
    return group

  def refresh(self) -> None:
    """Shows the project as it is now: each role's path and whether it
    is there, and what is found of the environment."""
    project = self.__dialog_project__
    keys = [role.getKey() for role in project.getRoles()]
    root = project.getRoot()
    red, green = Theme.getColor('red').name(), Theme.getColor(
        'green').name()
    for key, row in self.__role_rows__.items():
      shown = key in keys
      for widget in row:
        widget.setHidden(not shown)
      if not shown:
        continue
      label, path, state, _, make, usual = row
      role = ProjectKind.findRole(project.getKind(), key)
      where = os.path.relpath(project.findRolePath(key), root)
      there = project.findExisting(key) is not None
      path.setText(where.replace(os.sep, '/'))
      if there:
        state.setText('there')
        state.setStyleSheet('color: %s' % green)
      elif role.isRequired():
        state.setText('missing: needed')
        state.setStyleSheet('color: %s; font-weight: bold' % red)
      else:
        state.setText('not there')
        state.setStyleSheet('')
      label.setText(role.getLabel() + (' *' if role.isRequired() else ''))
      make.setEnabled(not there and not os.path.exists(
          project.findRolePath(key)))
      usual.setEnabled(key in project.getMarks())
    self.__environment_group__.setHidden(project.getKind() != 'python')
    self.__interpreter_field__.setEnabled(
        project.getManager() == 'interpreter')
    self.__environment_note__.setText(self.describeEnvironment())

  def describeEnvironment(self) -> str:
    """Tells what CutiePy finds of the environment of the project."""
    project = self.__dialog_project__
    manager = project.getManager()
    python = EnvironmentManager.findInterpreter(project)
    words = []
    if manager == 'interpreter':
      words.append('The project runs with %s.' % python if python else
                   'Choose the Python the project runs with.')
    else:
      prefix = EnvironmentManager.findPrefix(project)
      if python:
        words.append('The environment is made, in %s.' % prefix)
      else:
        words.append('The environment is not made yet: Set Up '
                     'Environment makes it in %s.' % prefix)
      if manager == 'conda':
        tool = EnvironmentManager.findConda()
        words.append('It is made by %s.' % tool if tool else
                     'There is no mamba, micromamba or conda here: '
                     'install Miniforge, from https://conda-forge.org/'
                     'download/, or choose venv.')
        note = EnvironmentManager.findLicenseNote(project)
        if note is not None:
          words.append(note)
    return ' '.join(words)

  def _chooseKind(self, index: int) -> None:
    """Sets the kind chosen."""
    self.__dialog_project__.setKind(ProjectKind.getNames()[index])
    self.refresh()

  def _chooseManager(self, index: int) -> None:
    """Sets how the environment is made, as chosen."""
    self.__dialog_project__.setManager(self.MANAGER_LABELS[index][0])
    self.refresh()

  def _typeInterpreter(self, text: str) -> None:
    """Sets the Python of the user's own, as typed."""
    self.__dialog_project__.setInterpreter(text.strip())
    self.__environment_note__.setText(self.describeEnvironment())

  def _browseInterpreter(self) -> None:
    """Asks for the Python of the user's own."""
    chosen, _ = QFileDialog.getOpenFileName(
        self, 'The Python of the Project', self.__interpreter_field__.text()
        or os.path.expanduser('~'))
    if chosen:
      self.__interpreter_field__.setText(chosen)

  def _choose(self, key: str) -> None:
    """Asks for the file or the folder of a role."""
    project = self.__dialog_project__
    role = ProjectKind.findRole(project.getKind(), key)
    title = 'The %s of the Project' % role.getLabel()
    if role.isFolder():
      chosen = QFileDialog.getExistingDirectory(self, title,
                                                project.getRoot())
    else:
      chosen, _ = QFileDialog.getOpenFileName(self, title,
                                              project.getRoot())
    if chosen:
      self.markRole(key, chosen)

  def markRole(self, key: str, path: str) -> bool:
    """Marks a path for a role, telling why not where it cannot be;
    tells whether it was marked."""
    try:
      self.__dialog_project__.markRole(key, path)
    except ValueError as refusal:
      QMessageBox.warning(self, 'Project Structure', str(refusal))
      return False
    self.refresh()
    return True

  def _putUsual(self, key: str) -> None:
    """Puts a role back where it usually is."""
    self.__dialog_project__.clearRole(key)
    self.refresh()

  def findLicense(self) -> str:
    """Gives the name of SPDX of the license chosen for a new LICENSE."""
    names = list(ProjectTemplates.findLicenses())
    return names[self.__license_box__.currentIndex()]

  def _make(self, key: str) -> None:
    """Makes the file or folder of a role from its first text."""
    project = self.__dialog_project__
    try:
      ProjectTemplates.makeFile(
          project.findRolePath(key), key,
          os.path.basename(project.getRoot()), self.findLicense(),
          self.__holder_field__.text().strip())
    except (OSError, KeyError) as refusal:
      QMessageBox.warning(self, 'Project Structure', str(refusal))
    self.refresh()

  def _accept(self) -> None:
    """Closes the dialog, keeping the project as it is now."""
    self.__dialog_accepted__ = True
    self.accept()

  def _askSetup(self) -> None:
    """Keeps the project and asks the window to make its environment."""
    self.__setup_asked__ = True
    self._accept()

  def findAbsent(self) -> List[str]:
    """Gives the keys of the roles of the project that are not there."""
    project = self.__dialog_project__
    return [role.getKey() for role in project.getRoles()
            if project.findExisting(role.getKey()) is None]
