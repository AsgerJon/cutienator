"""NewProjectDialog asks for the name and place of a new project of Cute
IDE, and what to put in it, and makes it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QFileDialog, QFormLayout
from cutienator.QtWidgets import QHBoxLayout, QLabel, QMessageBox
from cutienator.QtWidgets import QVBoxLayout

from ..cute_kit import Button, CheckBox, SearchField, Theme
from ._project_maker import ProjectMaker

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtWidgets import QWidget


class NewProjectDialog(QDialog):
  """
  The name of the project and the folder to make it in, the place by
  default the folder of the last project; under them the folder that
  will be made, or, in red, what keeps it from being made, as typed;
  and what to put in it: a first script, a repository of git, a
  virtual environment. Create makes it, see 'ProjectMaker'; then
  'getMade' gives the folder.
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
  __name_field__ = None
  __place_field__ = None
  __path_label__ = None
  __project_checks__ = None
  __create_button__ = None
  __made_folder__ = None
  #  Python keeps the buttons, or Qt's calls of their functions would
  #  find them gone.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getMade(self) -> Optional[str]:
    """Gives the folder of the project made, or None."""
    return self.__made_folder__

  def getNameField(self) -> SearchField:
    """Gives the field of the name."""
    return self.__name_field__

  def getPlaceField(self) -> SearchField:
    """Gives the field of the place."""
    return self.__place_field__

  def getChecks(self) -> dict:
    """Gives the boxes of what to put in, by 'main', 'git' and 'venv'."""
    return dict(self.__project_checks__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteTyped(self, _: str = '') -> None:
    """Shows the folder that will be made, or what keeps it from being
    made, and lets Create be pressed only when it can be."""
    name = self.__name_field__.text()
    place = self.__place_field__.text()
    problem = ProjectMaker.findProblem(name, place)
    label = self.__path_label__
    if problem is None:
      label.setText(os.path.join(place, name))
      label.setStyleSheet('color: %s' % Theme.getColor('muted').name())
    else:
      label.setText(problem)
      label.setStyleSheet('color: %s' % Theme.getColor('red').name())
    self.__create_button__.setEnabled(problem is None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, place: str, parent: Optional[QWidget] = None) -> None:
    """The dialog, its place filled in."""
    super().__init__(parent)
    self.setWindowTitle('New Project')
    self.setMinimumWidth(620)
    name, where = SearchField(), SearchField()
    name.setPlaceholderText('my_project')
    where.setText(place)
    name.setChangeAction(self._noteTyped)
    where.setChangeAction(self._noteTyped)
    browse = Button('...')
    browse.setAction(self._browse)
    row = QHBoxLayout()
    row.addWidget(where, 1)
    row.addWidget(browse)
    label = QLabel()
    label.setWordWrap(True)
    checks = {'main': CheckBox('A first script, main.py'),
              'git': CheckBox('A git repository'),
              'venv': CheckBox('A virtual environment of Python, in '
                               '.venv (takes some seconds)')}
    checks['main'].setChecked(True)
    checks['git'].setChecked(ProjectMaker.hasGit())
    checks['git'].setEnabled(ProjectMaker.hasGit())
    if not ProjectMaker.hasGit():
      checks['git'].setText('A git repository (git is not installed)')
    form = QFormLayout()
    form.addRow('Name:', name)
    form.addRow('Make it in:', row)
    form.addRow('', label)
    for check in checks.values():
      form.addRow('', check)
    create, cancel = Button('Create'), Button('Cancel')
    create.setAction(self._create)
    cancel.setAction(self.reject)
    create.setDefault(True)
    buttons = QHBoxLayout()
    buttons.addStretch(1)
    buttons.addWidget(create)
    buttons.addWidget(cancel)
    layout = QVBoxLayout(self)
    layout.addLayout(form)
    layout.addSpacing(8)
    layout.addLayout(buttons)
    self.__name_field__, self.__place_field__ = name, where
    self.__path_label__, self.__project_checks__ = label, checks
    self.__create_button__ = create
    self.__dialog_buttons__ = (browse, create, cancel)
    self._noteTyped()
    name.setFocus()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _browse(self) -> None:
    """Asks for the folder to make the project in."""
    chosen = QFileDialog.getExistingDirectory(
        self, 'Make the Project In', self.__place_field__.text())
    if chosen:
      self.__place_field__.setText(chosen)
      self.__place_field__.syncText()
      self._noteTyped()

  def _create(self) -> None:
    """Makes the project, and closes the dialog; tells what went wrong
    instead, and keeps it open."""
    name = self.__name_field__.text()
    place = self.__place_field__.text()
    checks = self.__project_checks__
    try:
      ProjectMaker.make(name, place, checks['main'].isChecked(),
                        checks['git'].isChecked(),
                        checks['venv'].isChecked())
    except (ValueError, OSError) as refusal:
      QMessageBox.warning(self, 'New Project', 'The project was not made '
                          'whole: %s' % refusal)
      return
    self.__made_folder__ = os.path.join(os.path.abspath(place), name)
    self.accept()
