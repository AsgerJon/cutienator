"""SettingsDialog is where the user of Cute IDE chooses the style of
code, the actions on save, auto-save, AI completion and the keys of the
commands."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QKeySequence
from cutienator.QtWidgets import QCheckBox, QComboBox, QDialog
from cutienator.QtWidgets import QFormLayout, QHBoxLayout, QKeySequenceEdit
from cutienator.QtWidgets import QLabel, QLineEdit
from cutienator.QtWidgets import QPlainTextEdit, QSpinBox, QTabWidget
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button, Row, RowList
from ._code_formatter import CodeFormatter
from ._code_style import CodeStyle
from ._fuzzy_match import FuzzyMatch
from ._ide_settings import IdeSettings
from ._python_highlighter import PythonHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence

  from cutienator.QtCore import QTimerEvent


class SettingsDialog(QDialog):
  """
  The settings of an 'IdeSettings' in five pages: Code Style, with a
  sample of code reformatted to the style as it is set; Actions on
  Save; Auto-Save; AI Completion; and Keymap, the commands of the menus
  with their keys, given by 'setCommands', found by their names or
  their keys. A command chosen takes the keys pressed in the box of
  keys, which are taken from any other command that has them, as Qt
  runs neither of two commands of the same keys. The commands of
  'setSuggestionCommands' take their keys only while the model offers
  code, and before any other command, so they share keys with the
  others and take them only from each other. OK keeps what is set,
  Cancel leaves it, and Reset to Defaults sets every setting back, the
  keys included.

  Each setting has one widget, by its name: a 'QSpinBox' for a number,
  bounded as the setting is, a 'QCheckBox' for a yes or no, a
  'QPlainTextEdit' for the text of the notice, and a 'QComboBox' for
  where the notice goes. Qt would tell of each change by a signal; the
  dialog asks its widgets on a timer, every 'TICK' milliseconds, and
  reformats the sample when the settings changed, finds the commands
  again when the text to find them by changed, and gives the command
  chosen the keys pressed.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  TICK = 250
  SAMPLE = (
      'import os\n'
      'class Greeter( object ):\n'
      '    """Says hello."""\n'
      '    count=0\n'
      '    def greet(self,name:str,times:int=1)->str:\n'
      "        words=[ 'hello' , name ]*times # said again\n"
      '        if not name : return None\n'
      "        return ' '.join(words)[ 1: -1 ]\n"
      '    def reset( self ):\n'
      '        self.count = -1\n'
      'def main():\n'
      "    print(Greeter().greet('you',times = 2))\n")
  PLACES = ('After the docstring of the module', 'At the top of the file')
  KEYMAP_HELP = ('Choose a command, click the box and press its keys. '
                 'Keys another command has are taken from it. A command '
                 'whose keys you changed is marked blue. The keys of a '
                 'suggested word and line act only while code is '
                 'offered, before any other command of the same keys.')

  #  Fallback Variables

  #  Private Variables
  __dialog_fields__ = None
  __dialog_preview__ = None
  __dialog_highlighter__ = None
  __dialog_accepted__ = False
  __shown_settings__ = None
  __timer_id__ = None
  #  The keys of the commands changed, and those Cute IDE gives them.
  __dialog_keymap__ = None
  __default_keys__ = None
  __keymap_search__ = None
  __keymap_list__ = None
  __keymap_edit__ = None
  __keymap_note__ = None
  #  The text the commands were found by, and the command chosen.
  __keymap_filter__ = None
  __keymap_shown__ = None
  #  The commands whose keys act only while the model offers code.
  __suggestion_commands__ = frozenset()
  #  Python holds the buttons, whose overrides die with the cute objects.
  __keymap_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getField(self, name: str) -> QWidget:
    """Gives the widget of a setting by its name."""
    return self.__dialog_fields__[name]

  def getPreview(self) -> QPlainTextEdit:
    """Gives the sample of code reformatted to the style."""
    return self.__dialog_preview__

  def isAccepted(self) -> bool:
    """Tells whether the dialog was closed by OK."""
    return self.__dialog_accepted__

  def getKeymapSearch(self) -> QLineEdit:
    """Gives the line of text the commands are found by."""
    return self.__keymap_search__

  def getKeymapList(self) -> RowList:
    """Gives the list of the commands and their keys."""
    return self.__keymap_list__

  def getKeyEdit(self) -> QKeySequenceEdit:
    """Gives the box the keys of the command chosen are pressed in."""
    return self.__keymap_edit__

  def getKeymapNote(self) -> QLabel:
    """Gives the line telling what became of the keys last set."""
    return self.__keymap_note__

  def getShownCommand(self) -> Optional[str]:
    """Gives the command whose keys are in the box, or None."""
    return self.__keymap_shown__

  def getKeys(self, name: str) -> str:
    """
    Gives the keys of a command as they are set here, in Qt's portable
    text, '' for none.

    Raises
    ------

    KeyError
      The command is neither in the keymap nor among the commands given.
    """
    if name in self.__dialog_keymap__:
      return self.__dialog_keymap__[name]
    return self.__default_keys__[name]

  def _readValue(self, name: str) -> Any:
    """Gives what the widget of a setting holds."""
    widget = self.__dialog_fields__[name]
    if isinstance(widget, QSpinBox):
      return widget.value()
    if isinstance(widget, QCheckBox):
      return widget.isChecked()
    if isinstance(widget, QComboBox):
      return widget.currentIndex() == 1
    if isinstance(widget, QLineEdit):
      return widget.text()
    return widget.toPlainText()

  def createSettings(self) -> IdeSettings:
    """Gives the settings as the widgets hold them."""
    values = {name: self._readValue(name)
              for name in self.__dialog_fields__}
    values['keymap'] = dict(self.__dialog_keymap__)
    return IdeSettings(**values)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSettings(self, settings: IdeSettings) -> None:
    """Shows settings in the widgets."""
    for name, widget in self.__dialog_fields__.items():
      value = settings.get(name)
      if isinstance(widget, QSpinBox):
        widget.setValue(value)
      elif isinstance(widget, QCheckBox):
        widget.setChecked(value)
      elif isinstance(widget, QComboBox):
        widget.setCurrentIndex(1 if value else 0)
      elif isinstance(widget, QLineEdit):
        widget.setText(value)
      else:
        widget.setPlainText(value)
    self.__dialog_keymap__ = settings.get('keymap')
    self._refreshKeymap(True)

  def setCommands(self, defaults: Dict[str, str]) -> None:
    """Sets the commands the page Keymap lists, in their order, each
    with the keys Cute IDE gives it, in Qt's portable text."""
    self.__default_keys__ = dict(defaults)
    self._refreshKeymap(False)

  def setSuggestionCommands(self, names: Sequence[str]) -> None:
    """Sets the commands whose keys act only while the model offers
    code, before the other commands; see the class."""
    self.__suggestion_commands__ = frozenset(names)
    self._refreshKeymap(True)

  def setKeys(self, name: str, keys: str) -> List[str]:
    """
    Gives a command keys, in Qt's portable text, '' for none, and takes
    them from every other command of its kind that has them; gives the
    commands they were taken from. Keys a command has of its own are not
    kept in the keymap.

    Raises
    ------

    KeyError
      The command is not among the commands given.
    """
    if name not in self.__default_keys__:
      raise KeyError("There is no command '%s'." % name)
    taken = []
    kind = name in self.__suggestion_commands__
    if keys:
      for other in self.__default_keys__:
        if other == name or (other in self.__suggestion_commands__) != kind:
          continue
        if self.getKeys(other) == keys:
          self._putKeys(other, '')
          taken.append(other)
    self._putKeys(name, keys)
    return taken

  def _putKeys(self, name: str, keys: str) -> None:
    """Keeps keys of a command in the keymap, unless they are its own."""
    if keys == self.__default_keys__[name]:
      self.__dialog_keymap__.pop(name, None)
    else:
      self.__dialog_keymap__[name] = keys

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, settings: IdeSettings,
               parent: Optional[QWidget] = None) -> None:
    """The dialog, showing settings."""
    super().__init__(parent)
    self.setWindowTitle('Settings')
    self.__dialog_fields__ = {}
    self.__dialog_keymap__ = {}
    self.__default_keys__ = {}
    tabs = QTabWidget()
    tabs.addTab(self._buildStyle(), 'Code Style')
    tabs.addTab(self._buildActions(), 'Actions on Save')
    tabs.addTab(self._buildAutoSave(), 'Auto-Save')
    tabs.addTab(self._buildAi(), 'AI Completion')
    tabs.addTab(self._buildKeymap(), 'Keymap')
    reset, accept, cancel = (Button('Reset to Defaults'), Button('OK'),
                             Button('Cancel'))
    reset.setAction(lambda: self.setSettings(IdeSettings()))
    accept.setAction(self._accept)
    cancel.setAction(self.reject)
    accept.setDefault(True)
    buttons = QHBoxLayout()
    buttons.addWidget(reset)
    buttons.addStretch(1)
    buttons.addWidget(accept)
    buttons.addWidget(cancel)
    rows = QVBoxLayout(self)
    rows.addWidget(tabs, 1)
    rows.addLayout(buttons)
    self.setSettings(settings)
    self.refreshPreview()
    self.__timer_id__ = self.startTimer(self.TICK)
    self.resize(860, 560)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _addSpin(self, form: QFormLayout, name: str, label: str,
               suffix: str = '') -> QSpinBox:
    """Puts the box of a number of a setting in a form."""
    field = IdeSettings.FIELDS[name]
    box = QSpinBox()
    box.setRange(field[1], field[2])
    if suffix:
      box.setSuffix(suffix)
    self.__dialog_fields__[name] = box
    form.addRow(label, box)
    return box

  def _addCheck(self, form: QFormLayout, name: str, label: str
                ) -> QCheckBox:
    """Puts the check box of a yes or no of a setting in a form."""
    box = QCheckBox(label)
    self.__dialog_fields__[name] = box
    form.addRow(box)
    return box

  @staticmethod
  def _addNote(form: QFormLayout, text: str) -> None:
    """Puts a line of explanation in a form."""
    note = QLabel(text)
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    form.addRow(note)

  def _buildStyle(self) -> QWidget:
    """Makes the page of the style of code, and its sample."""
    page = QWidget()
    form = QFormLayout()
    self._addSpin(form, 'indentSize', 'Indent:', ' spaces')
    self._addCheck(form, 'useTabs', 'Indent with tabs')
    self._addSpin(form, 'tabWidth', 'Tab width:', ' columns')
    self._addCheck(form, 'detectIndent',
                   'Edit a file with the indentation it has')
    self._addSpin(form, 'maxLineLength', 'Line length:', ' characters')
    self._addSpin(form, 'blankLinesTopLevel', 'Blank lines around a '
                  'class or function at the top:')
    self._addSpin(form, 'blankLinesNested', 'Around a class or function '
                  'inside one:')
    self._addSpin(form, 'keepBlankLines', 'Blank lines kept in a row, '
                  'at most:')
    self._addSpin(form, 'spacesBeforeComment', 'Spaces before a comment '
                  'after code:')
    self._addCheck(form, 'spacesAroundOperators', 'Spaces around '
                   'operators')
    self._addCheck(form, 'spaceAfterComma', 'A space after a comma')
    self._addSpin(form, 'stickyLines', 'Headers kept at the top of the '
                  'editor, at most:', ' lines')
    self._addNote(form, 'Code > Reformat Code, Ctrl+Alt+L, reformats the '
                  'file shown to this style; the sample shows how.')
    preview = QPlainTextEdit()
    preview.setReadOnly(True)
    preview.setFont(CodeStyle.getFont())
    preview.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    self.__dialog_highlighter__ = PythonHighlighter(preview.document())
    self.__dialog_preview__ = preview
    columns = QHBoxLayout(page)
    columns.addLayout(form)
    columns.addWidget(preview, 1)
    return page

  def _buildActions(self) -> QWidget:
    """Makes the page of the actions on save."""
    page = QWidget()
    form = QFormLayout(page)
    self._addNote(form, 'When you save a file, Ctrl+S, Save All, Save As, '
                  'or on closing, Cute IDE first:')
    self._addCheck(form, 'importsOnSave', 'Takes out the imports never '
                   'used')
    self._addCheck(form, 'noticeOnSave', 'Puts in the notice of '
                   'copyright and license, or brings its year up to date')
    self._addCheck(form, 'reformatOnSave', 'Reformats the code to the '
                   'style')
    self._addCheck(form, 'stripSpacesOnSave', 'Takes away the spaces at '
                   'the ends of lines')
    self._addCheck(form, 'newlineOnSave', 'Ends the file with one line '
                   'break')
    notice = QPlainTextEdit()
    notice.setFont(CodeStyle.getFont())
    notice.setMaximumHeight(110)
    self.__dialog_fields__['noticeText'] = notice
    form.addRow('Notice:', notice)
    self._addNote(form, 'Each line becomes a comment; $year, $author, the '
                  'name git knows you by, and $file are filled in.')
    place = QComboBox()
    for text in self.PLACES:
      place.addItem(text)
    self.__dialog_fields__['noticeAtTop'] = place
    form.addRow('Put the notice:', place)
    self._addNote(form, 'A file with no changes gets them too, and is '
                  'written if they change it. The first three are for '
                  'files of Python. When Cute IDE saves by itself, it '
                  'does none of them.')
    return page

  def _buildAutoSave(self) -> QWidget:
    """Makes the page of auto-save."""
    page = QWidget()
    form = QFormLayout(page)
    self._addCheck(form, 'autoSaveIdle', 'Save the files changed when '
                   'typing stops')
    self._addSpin(form, 'autoSaveSeconds', 'After:', ' seconds')
    self._addCheck(form, 'autoSaveFocus', 'Save the files changed when '
                   'Cute IDE loses the focus to another program')
    self._addNote(form, 'Files not saved yet, which have no name, are '
                  'left for you to save.')
    return page

  def _buildAi(self) -> QWidget:
    """Makes the page of the completion by a language model."""
    page = QWidget()
    form = QFormLayout(page)
    self._addCheck(form, 'aiComplete', 'Offer how to go on with the code, '
                   'from a language model on this machine')
    for name, label, shown in (
        ('aiServer', 'Server:', 'http://127.0.0.1:1234/v1'),
        ('aiModel', 'Model:', 'The first the server has')):
      line = QLineEdit()
      line.setPlaceholderText(shown)
      self.__dialog_fields__[name] = line
      form.addRow(label, line)
    self._addSpin(form, 'aiDelay', 'Ask after typing stops for:', ' ms')
    self._addSpin(form, 'aiMaxTokens', 'Let it write at most:', ' tokens')
    self._addCheck(form, 'aiLearn', 'Learn from the suggestions kept: '
                   'show the model those most like the code')
    self._addSpin(form, 'aiKeepSeconds', 'Kept when it still stands after:',
                  ' seconds')
    self._addSpin(form, 'aiExamples', 'Show the model at most:', ' kept')
    self._addNote(form, 'An API as OpenAI\'s, as LM Studio, llama.cpp\'s '
                  'server and Ollama give. Tab takes what is offered, Esc '
                  'drops it. A model of code that fills in the middle, as '
                  'Qwen2.5-Coder, fits best. What is kept and erased is '
                  'remembered in ai_memory.jsonl beside the session.')
    return page

  def _buildKeymap(self) -> QWidget:
    """Makes the page of the keys of the commands."""
    page = QWidget()
    search = QLineEdit()
    search.setPlaceholderText('Find a command by its name or its keys')
    commands = RowList()
    commands.setEmptyText('No command matches.')
    commands.setCurrentAction(
        lambda row: self._showCommand(row.getPayload()))
    edit = QKeySequenceEdit()
    edit.setMaximumSequenceLength(1)
    edit.setClearButtonEnabled(True)
    remove, restore, restoreAll = (Button('Remove Keys'),
                                   Button('Restore Keys'),
                                   Button('Restore All'))
    remove.setAction(lambda: self._changeKeys(''))
    restore.setAction(self._restoreKeys)
    restoreAll.setAction(self._restoreKeymap)
    keys = QHBoxLayout()
    keys.addWidget(QLabel('Keys:'))
    keys.addWidget(edit, 1)
    for button in (remove, restore, restoreAll):
      keys.addWidget(button)
    note = QLabel(self.KEYMAP_HELP)
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    rows = QVBoxLayout(page)
    rows.addWidget(search)
    rows.addWidget(commands, 1)
    rows.addLayout(keys)
    rows.addWidget(note)
    self.__keymap_search__, self.__keymap_list__ = search, commands
    self.__keymap_edit__, self.__keymap_note__ = edit, note
    self.__keymap_buttons__ = [remove, restore, restoreAll]
    return page

  def _refreshKeymap(self, keep: bool) -> None:
    """Lists the commands found by the text typed, by name or by keys,
    with their keys; the same row current when kept, else the first."""
    text = self.__keymap_search__.text()
    self.__keymap_filter__ = text
    rows = []
    for name in self.__default_keys__:
      keys = self.getKeys(name)
      score = FuzzyMatch.score(text, name)
      if score is None and not (text and text.lower() in keys.lower()):
        continue
      badge = ('K', 'blue' if name in self.__dialog_keymap__ else 'muted')
      detail = keys or 'no keys'
      if keys and name in self.__suggestion_commands__:
        detail += ', while code is offered'
      rows.append(Row(name, detail, badge, name,
                      places=score[1] if score else ()))
    commands = self.__keymap_list__
    commands.setRows(rows, keep)
    current = commands.getCurrent()
    self._showCommand(None if current is None else current.getPayload())

  def _showCommand(self, name: Optional[str]) -> None:
    """Shows the keys of a command in the box, or none."""
    edit = self.__keymap_edit__
    keys = '' if name is None else self.getKeys(name)
    if edit.keySequence().toString() != keys:
      edit.setKeySequence(QKeySequence.fromString(keys))
    edit.setEnabled(name is not None)
    self.__keymap_shown__ = name

  def _changeKeys(self, keys: str) -> None:
    """Gives the command chosen keys, and tells what became of them."""
    name = self.__keymap_shown__
    if name is None:
      return
    taken = self.setKeys(name, keys)
    self._refreshKeymap(True)
    if not keys:
      told = '%s has no keys now.' % name
    elif taken:
      told = '%s now has %s, taken from %s.' % (name, keys,
                                               ', '.join(taken))
    else:
      told = '%s now has %s.' % (name, keys)
    self.__keymap_note__.setText(told)

  def _restoreKeys(self) -> None:
    """Gives the command chosen the keys Cute IDE gives it."""
    name = self.__keymap_shown__
    if name is not None:
      self._changeKeys(self.__default_keys__[name])

  def _restoreKeymap(self) -> None:
    """Gives every command the keys Cute IDE gives it."""
    self.__dialog_keymap__ = {}
    self._refreshKeymap(True)
    self.__keymap_note__.setText('Every command has its own keys again.')

  def _pollKeymap(self) -> None:
    """Finds the commands again when the text typed changed, and gives
    the command chosen the keys pressed in the box."""
    if self.__keymap_search__.text() != self.__keymap_filter__:
      self._refreshKeymap(False)
    name = self.__keymap_shown__
    if name is None:
      return
    keys = self.__keymap_edit__.keySequence().toString()
    if keys != self.getKeys(name):
      self._changeKeys(keys)

  def _accept(self) -> None:
    """Closes the dialog, keeping what is set."""
    self.__dialog_accepted__ = True
    self.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Reformats the sample when the settings changed, and follows the
    page of the keys."""
    self.refreshPreview()
    self._pollKeymap()

  def done(self, code: int) -> None:
    """Stops asking the widgets as the dialog closes."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    super().done(code)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def refreshPreview(self) -> None:
    """Shows the sample reformatted to the style set, if it changed."""
    settings = self.createSettings()
    if settings == self.__shown_settings__:
      return
    self.__shown_settings__ = settings
    preview = self.__dialog_preview__
    preview.setTabStopDistance(CodeStyle.getAdvance() * (
        settings.get('tabWidth')))
    try:
      text = CodeFormatter(settings).reformat(self.SAMPLE)
    except (ValueError, RuntimeError) as refusal:
      text = str(refusal)
    preview.setPlainText(text)
