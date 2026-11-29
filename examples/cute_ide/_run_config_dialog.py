"""RunConfigDialog edits the run configurations Cute IDE keeps."""
from __future__ import annotations

import os
import sys
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QDialog, QFileDialog, QFormLayout
from cutienator.QtWidgets import QHBoxLayout, QLabel, QLineEdit
from cutienator.QtWidgets import QPlainTextEdit, QSplitter, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Button, Row, RowList
from ._code_style import CodeStyle
from ._run_config import RunConfig

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional


class RunConfigDialog(QDialog):
  """
  Edits a list of run configurations: the list on the left, a row for
  each by its name and what it runs; the fields of the one chosen on the
  right. 'Add' makes one for the script given by 'setSuggestedScript',
  as the file shown; 'Copy' one like the chosen; 'Remove' takes the
  chosen away. 'OK' keeps the list, unless a configuration has no name,
  a name another has too, no script, arguments with a quote not closed,
  or an environment line that is no 'NAME=value': what is wrong is then
  said under the fields, and the dialog stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findProblem(configs: List[RunConfig]) -> str:
    """Gives what is wrong with a list of configurations, '' for
    nothing; see the class."""
    names = []  # type: List[str]
    for config in configs:
      name = config.getName().strip()
      if not name:
        return 'A configuration has no name.'
      if name in names:
        return "Two configurations are named '%s'." % name
      names.append(name)
      if not config.getScript().strip():
        return "'%s' runs no script." % name
      try:
        config.getArguments()
      except ValueError as refusal:
        return "The arguments of '%s': %s." % (name, refusal)
      try:
        config.getEnvironment()
      except ValueError as refusal:
        return "The environment of '%s': %s." % (name, refusal)
    return ''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __dialog_configs__ = None
  __shown_index__ = -1
  __suggested_script__ = ''
  __config_list__ = None
  __config_fields__ = None
  __problem_label__ = None
  __accepted_configs__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getConfigs(self) -> List[RunConfig]:
    """Gives the configurations as the dialog has them now, the fields
    shown taken in."""
    self._takeFields()
    return list(self.__dialog_configs__)

  def getAcceptedConfigs(self) -> Optional[List[RunConfig]]:
    """Gives the configurations 'OK' kept, or None while it was not
    clicked."""
    return self.__accepted_configs__

  def getField(self, name: str) -> QWidget:
    """Gives the field of one part of a configuration, as 'arguments'."""
    return self.__config_fields__[name]

  def getConfigList(self) -> RowList:
    """Gives the list of the configurations."""
    return self.__config_list__

  def getProblem(self) -> str:
    """Gives what is said to be wrong, '' for nothing."""
    return self.__problem_label__.text()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setConfigs(self, configs: List[RunConfig]) -> None:
    """Sets the configurations edited, copies of them; the first is
    shown."""
    self.__dialog_configs__ = [
        RunConfig.fromRecord(config.toRecord()) for config in configs]
    self.__shown_index__ = -1
    self._refreshList(0)

  def setSuggestedScript(self, path: str) -> None:
    """Sets the script 'Add' makes a configuration for."""
    self.__suggested_script__ = path or ''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showConfig(self, row: Row) -> None:
    """The list made a configuration current: what the fields hold goes
    to the one shown before, and the new one fills them."""
    self._takeFields()
    index = self.__config_list__.getCurrentIndex()
    self.__shown_index__ = index
    config = self.__dialog_configs__[index]
    fields = self.__config_fields__
    fields['name'].setText(config.getName())
    fields['script'].setText(config.getScript())
    fields['arguments'].setText(config.getArgumentText())
    fields['folder'].setText(config.getFolder())
    fields['environment'].setPlainText(config.getEnvironmentText())
    fields['python'].setText(config.getPython())
    self._enableFields(True)

  def _add(self) -> None:
    """'Add': a configuration for the script suggested."""
    self._takeFields()
    script = self.__suggested_script__
    config = RunConfig()
    config.setScript(script)
    config.setName(self._freeName(
        os.path.splitext(os.path.basename(script))[0] or 'Script'))
    self.__dialog_configs__.append(config)
    self._refreshList(len(self.__dialog_configs__) - 1)

  def _copy(self) -> None:
    """'Copy': a configuration like the one chosen, under a free name."""
    self._takeFields()
    index = self.__shown_index__
    if index < 0:
      return
    config = RunConfig.fromRecord(self.__dialog_configs__[index].toRecord())
    config.setName(self._freeName(config.getName()))
    self.__dialog_configs__.insert(index + 1, config)
    self._refreshList(index + 1)

  def _remove(self) -> None:
    """'Remove': the configuration chosen goes."""
    index = self.__shown_index__
    if index < 0:
      return
    del self.__dialog_configs__[index]
    self.__shown_index__ = -1
    self._refreshList(min(index, len(self.__dialog_configs__) - 1))

  def _browse(self, name: str) -> None:
    """'...' beside the script or the folder: asks for one."""
    field = self.__config_fields__[name]
    start = field.text() or self.__suggested_script__ or os.getcwd()
    if name == 'script':
      chosen = QFileDialog.getOpenFileName(self, 'Script', start)
    else:
      chosen = QFileDialog.getExistingDirectory(self, 'Working Folder',
                                                start)
    if chosen:
      field.setText(chosen)

  def _accept(self) -> None:
    """'OK': the list is kept when nothing is wrong with it."""
    configs = self.getConfigs()
    problem = self.findProblem(configs)
    self.__problem_label__.setText(problem)
    if problem:
      return
    for config in configs:
      config.setName(config.getName().strip())
    self.__accepted_configs__ = configs
    self.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, with no configurations until they are set."""
    super().__init__(parent)
    self.setWindowTitle('Run Configurations')
    self.__dialog_configs__ = []
    configs = RowList()
    configs.setEmptyText('No configuration. Add makes one for the file.')
    configs.setCurrentAction(self._showConfig)
    fields: Dict[str, QWidget] = dict()
    for name in ('name', 'script', 'arguments', 'folder', 'python'):
      fields[name] = QLineEdit()
    fields['environment'] = QPlainTextEdit()
    fields['environment'].setFont(CodeStyle.getFont())
    fields['arguments'].setPlaceholderText("--size 3 'two words'")
    fields['folder'].setPlaceholderText('The folder Cute IDE picks')
    fields['environment'].setPlaceholderText('NAME=value, one to a line')
    fields['python'].setPlaceholderText(sys.executable)
    buttons = dict(
        add=Button('Add'), copy=Button('Copy'), remove=Button('Remove'),
        script=Button('...'), folder=Button('...'), accept=Button('OK'),
        cancel=Button('Cancel'))
    buttons['add'].setAction(self._add)
    buttons['copy'].setAction(self._copy)
    buttons['remove'].setAction(self._remove)
    buttons['script'].setAction(lambda: self._browse('script'))
    buttons['folder'].setAction(lambda: self._browse('folder'))
    buttons['accept'].setAction(self._accept)
    buttons['cancel'].setAction(self.reject)
    buttons['accept'].setDefault(True)
    form = QFormLayout()
    form.addRow('Name:', fields['name'])
    places = (('script', 'Script:'), ('folder', 'Working folder:'))
    for name, label in places:
      line = QHBoxLayout()
      line.addWidget(fields[name], 1)
      line.addWidget(buttons[name])
      form.addRow(label, line)
      if name == 'script':
        form.addRow('Arguments:', fields['arguments'])
    form.addRow('Environment:', fields['environment'])
    form.addRow('Python:', fields['python'])
    right = QWidget()
    right.setLayout(form)
    left = QWidget()
    leftRows = QVBoxLayout(left)
    leftRows.setContentsMargins(0, 0, 0, 0)
    leftRows.addWidget(configs, 1)
    strip = QHBoxLayout()
    for name in ('add', 'copy', 'remove'):
      strip.addWidget(buttons[name])
    leftRows.addLayout(strip)
    splitter = QSplitter(Qt.Orientation.Horizontal)
    splitter.addWidget(left)
    splitter.addWidget(right)
    splitter.setSizes([280, 620])
    problem = QLabel('')
    problem.setStyleSheet('color: #ee6262;')
    bottom = QHBoxLayout()
    bottom.addWidget(problem, 1)
    bottom.addWidget(buttons['accept'])
    bottom.addWidget(buttons['cancel'])
    rows = QVBoxLayout(self)
    rows.addWidget(splitter, 1)
    rows.addLayout(bottom)
    self.__config_list__ = configs
    self.__config_fields__ = fields
    self.__problem_label__ = problem
    self.__dialog_buttons__ = buttons
    self._enableFields(False)
    self.resize(900, 460)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _takeFields(self) -> None:
    """What the fields hold goes to the configuration they show."""
    index = self.__shown_index__
    if index < 0 or index >= len(self.__dialog_configs__):
      return
    config = self.__dialog_configs__[index]
    fields = self.__config_fields__
    config.setName(fields['name'].text())
    config.setScript(fields['script'].text())
    config.setArgumentText(fields['arguments'].text())
    config.setFolder(fields['folder'].text())
    config.setEnvironmentText(fields['environment'].toPlainText())
    config.setPython(fields['python'].text())
    #  The list shows the name and what is run as the fields have them.
    self.__config_list__.setRows([
        Row(one.getName() or '(no name)', one.describe())
        for one in self.__dialog_configs__], keep=True)

  def _refreshList(self, current: int) -> None:
    """Lists the configurations again, one made current, or empties the
    fields when there are none."""
    rows = [
        Row(config.getName() or '(no name)', config.describe())
        for config in self.__dialog_configs__]
    self.__config_list__.setRows(rows)
    if rows:
      #  Shown here, not by the list: a list already at that row does
      #  not tell it again.
      index = max(0, min(current, len(rows) - 1))
      self.__config_list__.setCurrentIndex(index, tell=False)
      self._showConfig(rows[index])
      return
    self.__shown_index__ = -1
    for name, field in self.__config_fields__.items():
      if name == 'environment':
        field.setPlainText('')
      else:
        field.setText('')
    self._enableFields(False)

  def _enableFields(self, enabled: bool) -> None:
    """Lets the fields be typed in, or not while no configuration is
    shown."""
    for field in self.__config_fields__.values():
      field.setEnabled(enabled)

  def _freeName(self, name: str) -> str:
    """Gives a name no configuration has: the name, or it with a number
    after it, as 'tool 2'."""
    taken = {config.getName() for config in self.__dialog_configs__}
    if name not in taken:
      return name
    number = 2
    while '%s %d' % (name, number) in taken:
      number += 1
    return '%s %d' % (name, number)
