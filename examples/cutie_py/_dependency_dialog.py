"""DependencyDialog shows the packages a project imports, installed or
not, listed or not, and writes its requirements.txt and environment.yml."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtGui import QBrush
from cutienator.QtWidgets import QAbstractItemView, QComboBox, QDialog
from cutienator.QtWidgets import QHBoxLayout, QLabel, QMessageBox
from cutienator.QtWidgets import QTableWidget, QTableWidgetItem
from cutienator.QtWidgets import QVBoxLayout

from ..cute_kit import Button, Theme
from ._dependency_finder import DependencyFinder
from ._project_templates import ProjectTemplates

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

  from cutienator.QtWidgets import QWidget

  from ._project_file import ProjectFile

  Row = Dict[str, Any]


class DependencyDialog(QDialog):
  """
  The dependencies of a project, File > Dependencies: a row for each
  package its code imports or its files list, see 'DependencyFinder':
  the package, the modules of it imported, the version installed, its
  state (not installed red, not listed orange, listed, listed but not
  imported), its lines in 'requirements.txt' and 'environment.yml', and
  how many files import it.

  Write requirements.txt and Write environment.yml write those files of
  the project, where its roles say, from the rows, each with the
  version installed as Pin says; what a file listed is kept as written.
  Install Into the Environment closes the dialog and asks the window to
  make the environment from the files, see 'isInstallAsked'. The rows
  are read anew by the function given, after each write.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  COLUMNS = ('Package', 'Imported as', 'Installed', 'State',
             'requirements.txt', 'environment.yml', 'Files')
  PINS = (('>=', '>= the version installed'),
          ('==', '== the version installed'), ('', 'No version'))
  STATE_COLORS = {'not installed': 'red', 'not listed': 'orange',
                  'listed': 'green', 'listed, not imported': 'muted'}

  #  Fallback Variables

  #  Private Variables
  __dialog_project__ = None
  __rows_source__ = None
  __dialog_rows__ = None
  __dialog_table__ = None
  __pin_box__ = None
  __dialog_note__ = None
  __python_version__ = None
  __install_asked__ = False
  #  Python keeps the buttons, or Qt's calls of their functions would
  #  find them gone.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRows(self) -> List[Row]:
    """Gives the rows shown."""
    return list(self.__dialog_rows__)

  def getTable(self) -> QTableWidget:
    """Gives the table of the rows."""
    return self.__dialog_table__

  def getPinBox(self) -> QComboBox:
    """Gives the box of how versions are written."""
    return self.__pin_box__

  def getNote(self) -> str:
    """Gives what the dialog tells under the table."""
    return self.__dialog_note__.text()

  def isInstallAsked(self) -> bool:
    """Tells whether Install Into the Environment closed the dialog."""
    return self.__install_asked__

  def findPin(self) -> str:
    """Gives how versions are written: '>=', '==' or ''."""
    return self.PINS[self.__pin_box__.currentIndex()][0]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, project: ProjectFile, rows: Callable[[], List[Row]],
               python: str, parent: Optional[QWidget] = None) -> None:
    """The dialog of a project, its rows read by a function, for an
    environment of a version of Python, as '3.12'."""
    super().__init__(parent)
    self.__dialog_project__, self.__rows_source__ = project, rows
    self.__python_version__ = python
    self.setWindowTitle('Dependencies - %s' % os.path.basename(
        project.getRoot()))
    self.resize(940, 520)
    table = QTableWidget(0, len(self.COLUMNS))
    table.setHorizontalHeaderLabels(list(self.COLUMNS))
    table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(
        QAbstractItemView.SelectionBehavior.SelectRows)
    table.verticalHeader().setVisible(False)
    table.horizontalHeader().setStretchLastSection(True)
    pins = QComboBox()
    for _, label in self.PINS:
      pins.addItem(label)
    note = QLabel()
    note.setWordWrap(True)
    buttons = {}
    for key, text, action in (
        ('requirements', 'Write requirements.txt', self.writeRequirements),
        ('environment', 'Write environment.yml', self.writeEnvironment),
        ('install', 'Install Into the Environment', self._askInstall),
        ('again', 'Read Again', self.refresh),
        ('close', 'Close', self.reject)):
      button = Button(text)
      button.setAction(action)
      buttons[key] = button
    self.__dialog_buttons__ = buttons
    top = QHBoxLayout()
    top.addWidget(QLabel('Versions:'))
    top.addWidget(pins)
    top.addStretch(1)
    top.addWidget(buttons['again'])
    bottom = QHBoxLayout()
    for key in ('requirements', 'environment', 'install'):
      bottom.addWidget(buttons[key])
    bottom.addStretch(1)
    bottom.addWidget(buttons['close'])
    layout = QVBoxLayout(self)
    layout.addLayout(top)
    layout.addWidget(table, 1)
    layout.addWidget(note)
    layout.addLayout(bottom)
    self.__dialog_table__, self.__pin_box__ = table, pins
    self.__dialog_note__ = note
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def refresh(self) -> None:
    """Reads the rows anew and shows them, and what they tell."""
    rows = self.__rows_source__()
    self.__dialog_rows__ = rows
    table = self.__dialog_table__
    table.setRowCount(len(rows))
    counts = {}  # type: Dict[str, int]
    for line, row in enumerate(rows):
      state = DependencyFinder.describe(row)
      counts[state] = counts.get(state, 0) + 1
      cells = (row['package'], ', '.join(row['modules']),
               row['version'] or '', state, row['requirements'] or '',
               row['environment'] or '', str(len(set(row['files']))))
      for column, text in enumerate(cells):
        item = QTableWidgetItem(text)
        if column == 3:
          item.setForeground(QBrush(Theme.getColor(
              self.STATE_COLORS[state])))
        table.setItem(line, column, item)
    table.resizeColumnsToContents()
    if not rows:
      words = 'The code imports no package beyond Python\'s own library.'
    else:
      words = ', '.join('%d %s' % (count, state) for state, count in
                        sorted(counts.items()))
      if counts.get('not installed'):
        words += ('. Write the files, then Install Into the Environment '
                  'puts what they list into it.')
    self.__dialog_note__.setText(words + '.' if not words.endswith(
        '.') else words)

  def _writeFile(self, key: str, text: str) -> Optional[str]:
    """Writes the file of a role of the project; gives its path, or None
    where it could not, told."""
    path = self.__dialog_project__.findRolePath(key)
    try:
      with open(path, 'w', encoding='utf-8') as file:
        file.write(text)
    except OSError as refusal:
      QMessageBox.warning(self, 'Dependencies', str(refusal))
      return None
    self.refresh()
    return path

  def writeRequirements(self) -> Optional[str]:
    """Writes 'requirements.txt' from the rows; gives its path."""
    return self._writeFile('pipRequirements', DependencyFinder
                           .writeRequirements(self.__dialog_rows__,
                                              self.findPin()))

  def writeEnvironment(self) -> Optional[str]:
    """Writes 'environment.yml' from the rows; gives its path."""
    project = self.__dialog_project__
    name = ProjectTemplates.findSlug(os.path.basename(project.getRoot()))
    path = project.findExisting('condaEnvironment')
    return self._writeFile('condaEnvironment', DependencyFinder
                           .writeEnvironment(name, self.__python_version__,
                                             self.__dialog_rows__,
                                             self.findPin(), path))

  def _askInstall(self) -> None:
    """Closes the dialog, asking the window to install what the files
    list into the environment."""
    self.__install_asked__ = True
    self.accept()
