"""NewProjectDialog asks for the name and place of a new project of Cute
IDE, and what to put in it, and makes it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtWidgets import QComboBox, QDialog, QFileDialog
from cutienator.QtWidgets import QFormLayout, QHBoxLayout, QLabel
from cutienator.QtWidgets import QLineEdit, QMessageBox, QVBoxLayout

from ..cute_kit import Button, CheckBox, SearchField, Theme
from ._environment_manager import EnvironmentManager
from ._project_kind import ProjectKind
from ._project_maker import ProjectMaker
from ._project_templates import ProjectTemplates

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtWidgets import QWidget


class NewProjectDialog(QDialog):
  """
  The name of the project and the folder to make it in, the place by
  default the folder of the last project; under them the folder that
  will be made, or, in red, what keeps it from being made, as typed;
  its kind, see 'ProjectKind'; its license, which every project has,
  and the holder of the copyright; and what to put in it: the files and
  folders of the roles of its kind, a first script, a repository of
  git; and for Python how its environment is made: by conda or mamba
  from conda-forge, in the panel Run once it opens (see
  'isSetupAsked'), by venv now, or later. Create makes it, see
  'ProjectMaker'; then 'getMade' gives the folder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The roles put in by default.
  CHECKED = ('readme', 'gitignore', 'sources', 'tests', 'pyproject',
             'condaEnvironment')

  #  Fallback Variables

  #  Private Variables
  __name_field__ = None
  __place_field__ = None
  __path_label__ = None
  __project_checks__ = None
  __create_button__ = None
  __made_folder__ = None
  __kind_box__ = None
  __license_box__ = None
  __holder_field__ = None
  __environment_box__ = None
  __role_checks__ = None
  __setup_asked__ = False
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
    """Gives the boxes of what to put in, by 'main' and 'git', and by
    the keys of the roles, as 'readme'."""
    made = dict(self.__project_checks__)
    made.update(self.__role_checks__)
    return made

  def getKindBox(self) -> QComboBox:
    """Gives the box of the kind of the project."""
    return self.__kind_box__

  def getLicenseBox(self) -> QComboBox:
    """Gives the box of the license."""
    return self.__license_box__

  def getEnvironmentBox(self) -> QComboBox:
    """Gives the box of how the environment is made: conda in the panel
    Run once open, venv now, or later."""
    return self.__environment_box__

  def isSetupAsked(self) -> bool:
    """Tells whether the environment of conda is to be made once the
    project is open."""
    return self.__setup_asked__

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
              'git': CheckBox('A git repository')}
    checks['main'].setChecked(True)
    checks['git'].setChecked(ProjectMaker.hasGit())
    checks['git'].setEnabled(ProjectMaker.hasGit())
    if not ProjectMaker.hasGit():
      checks['git'].setText('A git repository (git is not installed)')
    kinds = QComboBox()
    for kind in ProjectKind.getNames():
      kinds.addItem(ProjectKind.getLabel(kind))
    kinds.currentIndexChanged.connect(self._chooseKind)
    licenses = QComboBox()
    for words in ProjectTemplates.findLicenses().values():
      licenses.addItem(words)
    holder = QLineEdit(ProjectTemplates.findHolder())
    environments = QComboBox()
    tool = EnvironmentManager.findConda()
    environments.addItem('conda or mamba, from conda-forge, made once it '
                         'opens (recommended)' if tool else
                         'conda or mamba, from conda-forge (none found '
                         'here: install Miniforge)')
    environments.addItem("Python's venv, made now (advanced)")
    environments.addItem('Later, in Project Structure')
    environments.setCurrentIndex(0 if tool else 1)
    form = QFormLayout()
    form.addRow('Name:', name)
    form.addRow('Make it in:', row)
    form.addRow('', label)
    form.addRow('Kind:', kinds)
    form.addRow('License:', licenses)
    form.addRow('Holder:', holder)
    roles = {}
    for kind in ProjectKind.getNames():
      for role in ProjectKind.findRoles(kind):
        if role.isRequired() or role.getKey() in roles:
          continue
        box = CheckBox('%s: %s' % (role.getLabel(), role.getPath()))
        box.setToolTip(role.getWords())
        box.setChecked(role.getKey() in self.CHECKED)
        roles[role.getKey()] = box
        form.addRow('', box)
    for check in checks.values():
      form.addRow('', check)
    form.addRow('Environment:', environments)
    self.__kind_box__, self.__license_box__ = kinds, licenses
    self.__holder_field__, self.__environment_box__ = holder, environments
    self.__role_checks__ = roles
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
    self._chooseKind(0)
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
    kind = ProjectKind.getNames()[self.__kind_box__.currentIndex()]
    license = list(ProjectTemplates.findLicenses())[
        self.__license_box__.currentIndex()]
    roles = [key for key, box in self.__role_checks__.items()
             if box.isChecked() and not box.isHidden()]
    python = kind == 'python'
    environment = self.__environment_box__.currentIndex()
    try:
      ProjectMaker.make(name, place, checks['main'].isChecked(),
                        checks['git'].isChecked(),
                        python and environment == 1, kind, license,
                        self.__holder_field__.text().strip(), roles)
    except (ValueError, OSError) as refusal:
      QMessageBox.warning(self, 'New Project', 'The project was not made '
                          'whole: %s' % refusal)
      return
    self.__made_folder__ = os.path.join(os.path.abspath(place), name)
    self.__setup_asked__ = python and environment == 0 and (
        EnvironmentManager.findConda() is not None)
    self.accept()

  def _chooseKind(self, index: int) -> None:
    """Shows what fits the kind chosen: the roles of Python, the first
    script and the environment for Python alone."""
    kind = ProjectKind.getNames()[index]
    keys = [role.getKey() for role in ProjectKind.findRoles(kind)]
    for key, box in self.__role_checks__.items():
      box.setHidden(key not in keys)
    python = kind == 'python'
    self.__project_checks__['main'].setHidden(not python)
    self.__environment_box__.setEnabled(python)
