"""SettingsDialog is where the user of Cute IDE chooses the style of
code, the actions on save, auto-save, AI completion and the keys of the
commands."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QColor, QFontDatabase, QKeySequence
from cutienator.QtWidgets import QCheckBox, QColorDialog, QComboBox, QDialog
from cutienator.QtWidgets import QFormLayout, QHBoxLayout, QKeySequenceEdit
from cutienator.QtWidgets import QLabel, QLineEdit
from cutienator.QtWidgets import QPlainTextEdit, QScrollArea, QSpinBox
from cutienator.QtWidgets import QTabWidget
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button, Row, RowList
from ._code_editor import CodeEditor
from ._code_formatter import CodeFormatter
from ._code_style import CodeStyle
from ._color_scheme import ColorScheme
from ._fuzzy_match import FuzzyMatch
from ._inspections import Inspections
from ._ide_settings import IdeSettings
from ._python_highlighter import PythonHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence, Tuple

  from cutienator.QtCore import QTimerEvent


class SettingsDialog(QDialog):
  """
  The settings of an 'IdeSettings' in seven pages: Code Style, with a
  sample of code reformatted to the style as it is set; Color Scheme,
  the colors of code and of the editor and the font of code, shown at
  once in a sample, and in the editors when OK keeps them; Actions on
  Save; Auto-Save; AI Completion; Inspections, each check of
  'Inspections' with a check box, its code or name and what it means,
  found by a line of text; and Keymap, the commands of the menus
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
  PREVIEW = (
      '"""A greeting, to show the colors."""\n'
      'import sys\n'
      '\n'
      '\n'
      '# Who is greeted, and how often.\n'
      '@dataclass\n'
      'class Greeter(Base):\n'
      '    """Says hello to whom it is given."""\n'
      '    count: int = 0  # how many said\n'
      '\n'
      '    def __init__(self, name=None):\n'
      "        self.name = name or 'you'\n"
      '\n'
      '    def greet(self, times=2):\n'
      "        words = [f'hello {self.name}'] * times\n"
      '        print(len(words), True, 0x1F, 3.14)\n'
      '        return " ".join(words)\n')
  SCHEME_HELP = ('A change shows in the sample at once, and in the editors '
                 'when OK keeps it. A scheme Cute IDE comes with keeps its '
                 'name when changed, and Restore takes the change back; '
                 'Save As makes a scheme of your own of what is shown. A '
                 'background of a kind of line may be none, for the '
                 'ground of the editor.')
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
  #  The box and the line of explanation of each inspection, by key, the
  #  heading of each group, and the text they were found by.
  __inspection_boxes__ = None
  __inspection_headings__ = None
  __inspection_search__ = None
  __inspection_filter__ = None
  __inspection_buttons__ = None
  #  The page Color Scheme: its widgets, the schemes of the user and the
  #  one chosen, its colors as edited, the scheme and font shown, and
  #  those in use when the dialog opened, given back by Cancel.
  __scheme_names__ = None
  __scheme_fonts__ = None
  __scheme_fields__ = None
  __scheme_line__ = None
  __scheme_note__ = None
  __scheme_preview__ = None
  __scheme_buttons__ = None
  __scheme_saved__ = None
  __scheme_name__ = None
  __scheme_working__ = None
  __scheme_shown__ = None
  __scheme_original__ = None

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

  def getSchemeNames(self) -> QComboBox:
    """Gives the list of the color schemes to choose from."""
    return self.__scheme_names__

  def getSchemeField(self, name: str) -> QLineEdit:
    """Gives the line holding a color of the scheme, by its name, as
    'keyword': '#e26c9a'."""
    return self.__scheme_fields__[name][1]

  def getSchemeStyle(self, name: str) -> Tuple[QCheckBox, QCheckBox]:
    """Gives the check boxes Bold and Italic of a kind of code."""
    return self.__scheme_fields__[name][2:]

  def getSchemeNameLine(self) -> QLineEdit:
    """Gives the line of the name Save As saves the scheme under."""
    return self.__scheme_line__

  def getSchemeNote(self) -> QLabel:
    """Gives the line telling what became of the scheme."""
    return self.__scheme_note__

  def getSchemePreview(self) -> CodeEditor:
    """Gives the sample of code drawn in the scheme, an editor that only
    shows."""
    return self.__scheme_preview__

  def getFontChoice(self) -> QComboBox:
    """Gives the list of the fonts of code to choose from."""
    return self.__scheme_fonts__

  def getInspectionBox(self, key: str) -> QCheckBox:
    """Gives the check box of an inspection, by its key, as 'E302'."""
    return self.__inspection_boxes__[key][0]

  def getInspectionSearch(self) -> QLineEdit:
    """Gives the line of text the inspections are found by."""
    return self.__inspection_search__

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
    chosen = {}
    for key, (box, _) in self.__inspection_boxes__.items():
      if box.isChecked() != Inspections.getEntry(key)[5]:
        chosen[key] = 'on' if box.isChecked() else 'off'
    values['inspections'] = chosen
    values['colorScheme'] = self.__scheme_name__
    values['colorSchemes'] = self._keepScheme(self.__scheme_saved__)
    values['codeFont'] = self._readFamily()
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
    chosen = settings.get('inspections')
    for key, (box, _) in self.__inspection_boxes__.items():
      box.setChecked(Inspections.isOn(chosen, key))
    self.__scheme_saved__ = settings.get('colorSchemes')
    self.__scheme_name__ = settings.get('colorScheme')
    try:
      self.__scheme_working__ = ColorScheme.getScheme(
          self.__scheme_name__, self.__scheme_saved__)
    except (KeyError, ValueError) as refusal:
      self.__scheme_note__.setText(str(refusal))
      self.__scheme_name__ = ColorScheme.DEFAULT
      self.__scheme_working__ = ColorScheme.getScheme(
          ColorScheme.DEFAULT, self.__scheme_saved__)
    self._fillSchemeNames()
    self._showScheme()
    fonts, family = self.__scheme_fonts__, settings.get('codeFont')
    index = fonts.findText(family) if family else 0
    if index < 0:
      fonts.addItem(family)
      index = fonts.count() - 1
    fonts.setCurrentIndex(index)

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
    self.__scheme_original__ = (CodeStyle.getScheme(),
                                CodeStyle.getFontFamily())
    self.__dialog_keymap__ = {}
    self.__default_keys__ = {}
    tabs = QTabWidget()
    tabs.addTab(self._buildStyle(), 'Code Style')
    tabs.addTab(self._buildScheme(), 'Color Scheme')
    tabs.addTab(self._buildActions(), 'Actions on Save')
    tabs.addTab(self._buildAutoSave(), 'Auto-Save')
    tabs.addTab(self._buildAi(), 'AI Completion')
    tabs.addTab(self._buildInspections(), 'Inspections')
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

  def _buildScheme(self) -> QWidget:
    """Makes the page of the color scheme and the font of code: the
    scheme chosen, restored, deleted or saved under a name; each color
    with its swatch, its value and, for a kind of code, bold and
    italic; and a sample of code drawn so."""
    page = QWidget()
    names, line = QComboBox(), QLineEdit()
    line.setPlaceholderText('Name of a scheme of your own')
    restore, delete, saveAs = (Button('Restore'), Button('Delete'),
                               Button('Save As'))
    restore.setAction(self._restoreScheme)
    delete.setAction(self._deleteScheme)
    saveAs.setAction(self._saveSchemeAs)
    top = QHBoxLayout()
    top.addWidget(QLabel('Scheme:'))
    top.addWidget(names, 1)
    for widget in (restore, delete, line, saveAs):
      top.addWidget(widget)
    fonts = QComboBox()
    fonts.addItem('The fixed font of the system')
    for family in QFontDatabase.families():
      if QFontDatabase.isFixedPitch(family):
        fonts.addItem(family)
    fontLine = QHBoxLayout()
    fontLine.addWidget(QLabel('Font of code:'))
    fontLine.addWidget(fonts, 1)
    inner = QWidget()
    colors = QVBoxLayout(inner)
    fields, buttons, group = {}, [restore, delete, saveAs], None
    for name, inGroup, title in ColorScheme.ENTRIES:
      if inGroup != group:
        group = inGroup
        colors.addWidget(QLabel('<b>%s</b>' % group))
      row = QHBoxLayout()
      row.addWidget(QLabel(title), 1)
      bold = italic = None
      if name in ColorScheme.STYLED:
        bold, italic = QCheckBox('Bold'), QCheckBox('Italic')
        row.addWidget(bold)
        row.addWidget(italic)
      swatch, value = Button(''), QLineEdit()
      swatch.setFixedWidth(36)
      swatch.setAction(lambda name=name: self._pickColor(name))
      value.setFixedWidth(84)
      row.addWidget(swatch)
      row.addWidget(value)
      colors.addLayout(row)
      fields[name] = (swatch, value, bold, italic)
      buttons.append(swatch)
    colors.addStretch(1)
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(inner)
    preview = CodeEditor()
    preview.applySettings(IdeSettings())
    preview.setPlainText(self.PREVIEW)
    preview.setReadOnly(True)
    columns = QHBoxLayout()
    columns.addWidget(scroll, 3)
    columns.addWidget(preview, 2)
    note = QLabel(self.SCHEME_HELP)
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    rows = QVBoxLayout(page)
    rows.addLayout(top)
    rows.addLayout(fontLine)
    rows.addLayout(columns, 1)
    rows.addWidget(note)
    self.__scheme_names__, self.__scheme_fonts__ = names, fonts
    self.__scheme_fields__, self.__scheme_line__ = fields, line
    self.__scheme_note__, self.__scheme_preview__ = note, preview
    self.__scheme_buttons__ = buttons
    return page

  def _fillSchemeNames(self) -> None:
    """Lists the schemes, the one chosen current."""
    names = self.__scheme_names__
    names.clear()
    for name in ColorScheme.getNames(self.__scheme_saved__):
      names.addItem(name)
    names.setCurrentIndex(names.findText(self.__scheme_name__))

  def _showScheme(self) -> None:
    """Shows the colors of the scheme as edited in their fields."""
    for name, (swatch, value, bold, italic) in (
        self.__scheme_fields__.items()):
      rgb, isBold, isItalic = ColorScheme.readLook(
          name, self.__scheme_working__[name])
      value.setText(ColorScheme.writeLook(rgb))
      swatch.setStyleSheet(self._paintSwatch(rgb))
      if bold is not None:
        bold.setChecked(isBold)
        italic.setChecked(isItalic)

  def _readFamily(self) -> str:
    """Gives the family of the font of code chosen, '' for the fixed font
    of the system."""
    fonts = self.__scheme_fonts__
    return '' if fonts.currentIndex() <= 0 else fonts.currentText()

  def _keepScheme(self, saved: Dict[str, Dict[str, str]]
                  ) -> Dict[str, Dict[str, str]]:
    """Gives the schemes of the user with the one chosen as edited,
    kept as what differs from the preset it is made from."""
    kept = {name: dict(colors) for name, colors in saved.items()}
    name = self.__scheme_name__
    base = ColorScheme.getBase(name, saved)
    changes = ColorScheme.findChanges(self.__scheme_working__, base)
    if name in ColorScheme.PRESETS:
      if changes:
        kept[name] = changes
      else:
        kept.pop(name, None)
    else:
      changes[ColorScheme.BASE] = base
      kept[name] = changes
    return kept

  def _pollScheme(self) -> None:
    """Follows the page: another scheme chosen, a color, bold or italic
    changed, another font; shows what is set in the sample, and in
    'CodeStyle' until the dialog closes."""
    chosen = self.__scheme_names__.currentText()
    if chosen and chosen != self.__scheme_name__:
      self.__scheme_saved__ = self._keepScheme(self.__scheme_saved__)
      self.__scheme_name__ = chosen
      self.__scheme_working__ = ColorScheme.getScheme(
          chosen, self.__scheme_saved__)
      self._showScheme()
    for name, (swatch, value, bold, italic) in (
        self.__scheme_fields__.items()):
      look = value.text().strip()
      if bold is not None:
        look += (' bold' if bold.isChecked() else '') + (
            ' italic' if italic.isChecked() else '')
      try:
        rgb, _, _ = ColorScheme.readLook(name, look)
      except ValueError:
        value.setStyleSheet('color: #ee6262;')
        continue
      value.setStyleSheet('')
      if look != self.__scheme_working__[name]:
        self.__scheme_working__[name] = look
        swatch.setStyleSheet(self._paintSwatch(rgb))
    shown = (dict(self.__scheme_working__), self._readFamily())
    if shown == self.__scheme_shown__:
      return
    self.__scheme_shown__ = shown
    CodeStyle.setScheme(shown[0])
    CodeStyle.setFontFamily(shown[1])
    self.__scheme_preview__.applyStyle()
    self.__scheme_preview__.applyColors()
    self.__dialog_highlighter__.rehighlight()

  @staticmethod
  def _paintSwatch(rgb: Optional[Tuple[int, int, int]]) -> str:
    """Gives the style sheet of a swatch of a color, or of none."""
    if rgb is None:
      return 'background: transparent;'
    return 'background: %s;' % ColorScheme.writeLook(rgb)

  def _pickColor(self, name: str) -> None:
    """Lets the user pick a color in Qt's dialog of colors, from the
    color it has, or the ground of the editor for none."""
    rgb, _, _ = ColorScheme.readLook(name, self.__scheme_working__[name])
    if rgb is None:
      rgb, _, _ = ColorScheme.readLook(
          'background', self.__scheme_working__['background'])
    color = QColorDialog.getColor(QColor(*rgb), self)
    if color.isValid():
      self.__scheme_fields__[name][1].setText(color.name())

  def _restoreScheme(self) -> None:
    """Gives the scheme chosen the colors of the preset it is made
    from."""
    name = self.__scheme_name__
    base = ColorScheme.getBase(name, self.__scheme_saved__)
    self.__scheme_working__ = dict(ColorScheme.PRESETS[base])
    self._showScheme()
    self.__scheme_note__.setText("'%s' has the colors of '%s' again." % (
        name, base))

  def _deleteScheme(self) -> None:
    """Deletes a scheme of the user, and chooses the default one."""
    name = self.__scheme_name__
    if name in ColorScheme.PRESETS:
      self.__scheme_note__.setText("A scheme Cute IDE comes with is not "
                                   "deleted; Restore takes back what you "
                                   "changed of it.")
      return
    self.__scheme_saved__.pop(name, None)
    self.__scheme_name__ = ColorScheme.DEFAULT
    self.__scheme_working__ = ColorScheme.getScheme(
        ColorScheme.DEFAULT, self.__scheme_saved__)
    self._fillSchemeNames()
    self._showScheme()
    self.__scheme_note__.setText("'%s' is deleted." % name)

  def _saveSchemeAs(self) -> None:
    """Saves the scheme as shown under the name typed, as a scheme of
    the user, the one it was made from left as it was saved."""
    new = self.__scheme_line__.text().strip()
    if not new or new in ColorScheme.getNames(self.__scheme_saved__):
      self.__scheme_note__.setText('Type a name no scheme has yet.')
      return
    old = self.__scheme_name__
    base = ColorScheme.getBase(old, self.__scheme_saved__)
    changes = ColorScheme.findChanges(self.__scheme_working__, base)
    changes[ColorScheme.BASE] = base
    self.__scheme_saved__[new] = changes
    self.__scheme_name__ = new
    self._fillSchemeNames()
    self.__scheme_line__.clear()
    self.__scheme_note__.setText("Saved as '%s', made from '%s'." % (
        new, base))

  def _buildInspections(self) -> QWidget:
    """Makes the page of the inspections: each with a check box, its
    code or name, and what it means, by group, and a line of text to
    find them by."""
    page = QWidget()
    search = QLineEdit()
    search.setPlaceholderText('Find an inspection by its code or words')
    inner = QWidget()
    rows = QVBoxLayout(inner)
    boxes, headings, buttons = {}, {}, []
    for group in Inspections.GROUPS:
      heading = QLabel('<b>%s</b>' % group)
      every, none = Button('All On'), Button('All Off')
      every.setAction(lambda group=group: self._turnGroup(group, True))
      none.setAction(lambda group=group: self._turnGroup(group, False))
      line = QHBoxLayout()
      line.addWidget(heading)
      line.addStretch(1)
      line.addWidget(every)
      line.addWidget(none)
      rows.addLayout(line)
      headings[group] = heading
      buttons += [every, none]
      for key, _, title, explanation, severity, _ in (
          Inspections.getEntries(group)):
        shown = title if group != 'PEP 8' else '%s  %s' % (key, title)
        box = QCheckBox(shown)
        note = QLabel(explanation)
        note.setWordWrap(True)
        note.setContentsMargins(24, 0, 0, 6)
        note.setStyleSheet('color: #8a8a92;')
        rows.addWidget(box)
        rows.addWidget(note)
        boxes[key] = (box, note)
    rows.addStretch(1)
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(inner)
    note = QLabel('Uncheck what you do not want shown. E111 follows the '
                  'indentation of the file or of Code Style, E501 the '
                  'line length of Code Style.')
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    column = QVBoxLayout(page)
    column.addWidget(search)
    column.addWidget(scroll, 1)
    column.addWidget(note)
    self.__inspection_boxes__ = boxes
    self.__inspection_headings__ = headings
    self.__inspection_search__ = search
    self.__inspection_buttons__ = buttons
    self.__inspection_filter__ = ''
    return page

  def _turnGroup(self, group: str, on: bool) -> None:
    """Turns every inspection of a group on or off."""
    for entry in Inspections.getEntries(group):
      self.__inspection_boxes__[entry[0]][0].setChecked(on)

  def _pollInspections(self) -> None:
    """Shows only the inspections found by the text typed, by code,
    title or explanation, when the text changed."""
    text = self.__inspection_search__.text().strip().lower()
    if text == self.__inspection_filter__:
      return
    self.__inspection_filter__ = text
    for key, (box, note) in self.__inspection_boxes__.items():
      _, _, title, explanation, _, _ = Inspections.getEntry(key)
      shown = not text or text in ' '.join(
          (key, title, explanation)).lower()
      box.setVisible(shown)
      note.setVisible(shown)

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
    self._pollInspections()
    self._pollScheme()

  def done(self, code: int) -> None:
    """Stops asking the widgets as the dialog closes; unless OK closed
    it, gives 'CodeStyle' back the scheme and the font it had."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    if not self.__dialog_accepted__:
      scheme, family = self.__scheme_original__
      CodeStyle.setScheme(scheme)
      CodeStyle.setFontFamily(family)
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
