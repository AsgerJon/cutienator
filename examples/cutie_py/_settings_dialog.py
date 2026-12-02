"""SettingsDialog is where the user of CutiePy chooses the style of
code, the actions on save, auto-save, AI completion and the keys of the
commands."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import json
import os
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QColor, QKeySequence, QPixmap
from cutienator.QtWidgets import QCheckBox, QColorDialog, QComboBox, QDialog
from cutienator.QtWidgets import QFileDialog, QFormLayout, QHBoxLayout
from cutienator.QtWidgets import QKeySequenceEdit
from cutienator.QtWidgets import QLabel, QLineEdit
from cutienator.QtWidgets import QPlainTextEdit, QScrollArea, QSpinBox
from cutienator.QtWidgets import QSplitter
from cutienator.QtWidgets import QTabWidget
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button, Row, RowList
from ._code_editor import CodeEditor
from ._code_formatter import CodeFormatter
from ._code_style import CodeStyle
from ._color_scheme import ColorScheme
from ._fuzzy_match import FuzzyMatch
from ._inspections import Inspections
from ._live_templates import LiveTemplates
from ._ide_settings import IdeSettings
from ._managed_pins import ManagedPins
from ._python_highlighter import PythonHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence, Tuple

  from cutienator.QtCore import QTimerEvent

  from ._ai_memory import AiMemory
  from ._ai_runtime import AiRuntime


class SettingsDialog(QDialog):
  """
  The settings of an 'IdeSettings' in seven pages: Code Style, with a
  sample of code reformatted to the style as it is set; Color Scheme, the
  colors of code and of the editor and the font of code, shown at once in a
  sample, and in the editors when OK keeps them; Actions on Save; System,
  auto-save and the start window; AI Completion, with what CutiePy
  downloaded for the language model it runs itself, from 'setAiRuntime',
  and the buttons to download it and to delete it; Inspections, each check
  of 'Inspections' with a check box, its code or name and what it means,
  found by a line of text; and Keymap, the commands of the menus with their
  keys, given by 'setCommands', found by their names or their keys. A
  command chosen takes the keys pressed in the box of keys, which are taken
  from any other command that has them, as Qt runs neither of two commands
  of the same keys. The commands of 'setSuggestionCommands' take their keys
  only while the model offers code, and before any other command, so they
  share keys with the others and take them only from each other. OK keeps
  what is set, Cancel leaves it, and Reset to Defaults sets every setting
  back, the keys included.

  Each setting has one widget, by its name: a 'QSpinBox' for a number,
  bounded as the setting is, a 'QCheckBox' for a yes or no, a
  'QPlainTextEdit' for the text of the notice, and a 'QComboBox' for
  where the notice goes and for a setting of texts, as who runs the
  language model. Qt would tell of each change by a signal; the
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
                 'when OK keeps it. A scheme CutiePy comes with keeps its '
                 'name when changed, and Restore takes the change back; '
                 'Save As makes a scheme of your own of what is shown. A '
                 'background of a kind of line may be none, for the '
                 'ground of the editor.')
  #  The pictures of a scheme in a folder shown under the box of
  #  schemes, and their size.
  THUMBNAILS = 7
  THUMBNAIL_WIDTH = 60
  THUMBNAIL_HEIGHT = 90
  INSPECTION_HELP = ('Check what is inspected; Space turns the row chosen '
                     'on or off. What you changed of CutiePy\'s own is '
                     'blue, and Reset to Default takes it back. A profile '
                     'is a set of such changes: Copy makes one of yours '
                     'from the one shown, named as typed; the one chosen '
                     'here is used when OK keeps it.')
  #  What an exported profile of inspections is marked by, and its form.
  PROFILE_MARK = 'cutiePyInspectionProfile'
  #  The mark of profiles exported under CutiePy's former name, Cute IDE,
  #  still taken.
  FORMER_PROFILE_MARK = 'cuteIdeInspectionProfile'
  TEMPLATES_HELP = ("In a body, $NAME$ is a field to fill in, Tab going "
                    'on to the next; a field written twice is filled in '
                    'both places. $END$ is where the cursor ends, $$ a '
                    'dollar. A tab at the start of a line is a step of '
                    'indentation. Tab after the word, in a file of '
                    'Python, makes the template.')
  KEYMAP_HELP = ('Choose a command, click the box and press its keys. '
                 'Keys another command has are taken from it. A command '
                 'whose keys you changed is marked blue. The keys of a '
                 'suggested word and line act only while code is '
                 'offered, before any other command of the same keys.')

  #  Fallback Variables

  #  Private Variables
  __dialog_fields__ = None
  #  The values of a setting of texts, by the place in its box of each.
  __dialog_choices__ = None
  #  What runs the server of the language model, and the line telling
  #  what it does.
  __dialog_runtime__ = None
  __runtime_note__ = None
  __runtime_buttons__ = None
  #  What remembers the suggestions kept, and the line counting them.
  __dialog_memory__ = None
  __history_note__ = None
  __history_button__ = None
  __dialog_preview__ = None
  __dialog_highlighter__ = None
  __dialog_accepted__ = False
  __shown_settings__ = None
  __timer_id__ = None
  #  The keys of the commands changed, and those CutiePy gives them.
  __dialog_keymap__ = None
  #  The user's live templates as the page Live Templates holds them,
  #  and its widgets: the words, the word and the body, the note.
  __dialog_templates__ = None
  __template_list__ = None
  __template_word__ = None
  __template_body__ = None
  __template_note__ = None
  __template_buttons__ = None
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
  #  The page Inspections: the profiles as edited, by name, and the one
  #  chosen; the list of the inspections and the text they are found by;
  #  the inspection or group shown at the right, as ('key', 'E302') or
  #  ('group', 'PEP 8'), and its widgets: title, words, severity, the
  #  row of each option, by key and name, and Reset to Default.
  __inspection_profiles__ = None
  __inspection_profile__ = None
  __profile_names__ = None
  __profile_line__ = None
  __profile_note__ = None
  __inspection_list__ = None
  __inspection_search__ = None
  __inspection_filter__ = None
  __inspection_shown__ = None
  __inspection_title__ = None
  __inspection_words__ = None
  __inspection_severity__ = None
  __severity_row__ = None
  __option_fields__ = None
  __inspection_reset__ = None
  #  Python holds the buttons of the page.
  __inspection_buttons__ = None
  #  The page Color Scheme: its widgets, the schemes of the user and the
  #  one chosen, its colors as edited, the scheme and font shown, and
  #  those in use when the dialog opened, given back by Cancel.
  __scheme_names__ = None
  #  The line telling of the scheme in a folder chosen, the folder of
  #  the one shown in the sample, and the one in use before.
  __pack_note__ = None
  __pack_previewed__ = ''
  __pack_original__ = None
  __pack_pictures__ = None
  #  The note and pictures together, hidden for a scheme without art.
  __pack_strip__ = None
  #  The split between the colors of the scheme and its sample.
  __scheme_split__ = None
  #  The tabs of the pages.
  __dialog_tabs__ = None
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

  def getInspectionList(self) -> RowList:
    """Gives the list of the groups and inspections, each row with a
    check box."""
    return self.__inspection_list__

  def getInspectionProfiles(self) -> Dict[str, Dict[str, Any]]:
    """Gives the profiles of inspections as edited, by name."""
    return copy.deepcopy(self.__inspection_profiles__)

  def getInspectionProfile(self) -> str:
    """Gives the name of the profile of inspections chosen."""
    return self.__inspection_profile__

  def getProfileNames(self) -> QComboBox:
    """Gives the box of the profiles of inspections."""
    return self.__profile_names__

  def getProfileLine(self) -> QLineEdit:
    """Gives the line a new name of a profile is typed in."""
    return self.__profile_line__

  def getProfileNote(self) -> QLabel:
    """Gives the line telling what was done to the profiles."""
    return self.__profile_note__

  def getSeverityBox(self) -> QComboBox:
    """Gives the box of the severity of the inspection shown."""
    return self.__inspection_severity__

  def getOptionField(self, key: str, name: str) -> QWidget:
    """Gives the field of an option of an inspection: a check box, a
    box of a number or a line of text."""
    return self.__option_fields__[key, name][1]

  def getInspectionReset(self) -> Button:
    """Gives the button Reset to Default of the inspection shown."""
    return self.__inspection_reset__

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
    if name in self.__dialog_choices__:
      return self.__dialog_choices__[name][widget.currentIndex()]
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
    values['liveTemplates'] = dict(self.__dialog_templates__)
    profiles = copy.deepcopy(self.__inspection_profiles__)
    if not profiles.get(Inspections.DEFAULT, True):
      profiles.pop(Inspections.DEFAULT)
    values['inspectionProfiles'] = profiles
    values['inspectionProfile'] = self.__inspection_profile__
    values['colorScheme'] = self.__scheme_name__
    values['colorSchemes'] = self._keepScheme(self.__scheme_saved__)
    return IdeSettings(**values)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSettings(self, settings: IdeSettings) -> None:
    """Shows settings in the widgets."""
    for name, widget in self.__dialog_fields__.items():
      value = settings.get(name)
      if name in self.__dialog_choices__:
        widget.setCurrentIndex(self.__dialog_choices__[name].index(value))
      elif isinstance(widget, QSpinBox):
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
    self.__dialog_templates__ = settings.get('liveTemplates')
    self._refreshTemplates()
    profiles = settings.get('inspectionProfiles')
    profiles.setdefault(Inspections.DEFAULT, {})
    self.__inspection_profiles__ = profiles
    self.__inspection_profile__ = settings.get('inspectionProfile')
    self._fillProfileNames()
    self._showInspections()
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

  def setAiRuntime(self, runtime: AiRuntime) -> None:
    """Sets what runs the server of the language model, whose downloads
    the page of AI completion shows, makes and deletes."""
    self.__dialog_runtime__ = runtime
    self._pollRuntime()

  def setAiMemory(self, memory: AiMemory) -> None:
    """Sets what remembers the suggestions kept, which the page of AI
    completion counts and deletes."""
    self.__dialog_memory__ = memory
    self._pollRuntime()

  def setCommands(self, defaults: Dict[str, str]) -> None:
    """Sets the commands the page Keymap lists, in their order, each
    with the keys CutiePy gives it, in Qt's portable text."""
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
    self.__dialog_choices__ = {}
    self.__scheme_original__ = (CodeStyle.getScheme(),
                                CodeStyle.getFontFamily())
    self.__pack_original__ = CodeStyle.getSchemePack()
    self.__dialog_keymap__ = {}
    self.__default_keys__ = {}
    tabs = QTabWidget()
    self.__dialog_tabs__ = tabs
    tabs.addTab(self._buildStyle(), 'Code Style')
    tabs.addTab(self._buildScheme(), 'Color Scheme')
    tabs.addTab(self._buildActions(), 'Actions on Save')
    tabs.addTab(self._buildSystem(), 'System')
    tabs.addTab(self._buildRemote(), 'Remote')
    tabs.addTab(self._buildAi(), 'AI Completion')
    tabs.addTab(self._buildInspections(), 'Inspections')
    tabs.addTab(self._buildTemplates(), 'Live Templates')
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

  def _addChoice(self, form: QFormLayout, name: str, label: str,
                 texts: Sequence[str]) -> QComboBox:
    """Puts the box of a setting of texts in a form, each value of it
    shown as the text at its place."""
    values = IdeSettings.FIELDS[name][1]
    box = QComboBox()
    for text in texts:
      box.addItem(text)
    self.__dialog_fields__[name] = box
    self.__dialog_choices__[name] = values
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
    self._addCheck(form, 'hoverDocs', 'The mouse resting on a class or '
                   'function shows what it accepts')
    self._addSpin(form, 'hoverDelay', 'After resting for:', ' ms')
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
                  'or on closing, CutiePy first:')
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
                  'files of Python. When CutiePy saves by itself, it '
                  'does none of them.')
    return page

  def _buildSystem(self) -> QWidget:
    """Makes the page of the system: auto-save, and how CutiePy
    begins."""
    page = QWidget()
    form = QFormLayout(page)
    self._addCheck(form, 'autoSaveIdle', 'Save the files changed when '
                   'typing stops')
    self._addSpin(form, 'autoSaveSeconds', 'After:', ' seconds')
    self._addCheck(form, 'autoSaveFocus', 'Save the files changed when '
                   'CutiePy loses the focus to another program')
    self._addCheck(form, 'startWindow', 'Begin with the start window, to '
                   'choose a project, rather than the last project')
    self._addNote(form, 'Files not saved yet, which have no name, are '
                  'left for you to save.')
    return page

  def _buildRemote(self) -> QWidget:
    """Makes the page of the runs on a remote machine, see
    'RemoteRun'."""
    page = QWidget()
    form = QFormLayout(page)
    self._addNote(form, 'Run File on Remote Machine copies the project '
                  'there by rsync and runs the file there by ssh, its '
                  'output here. It needs sh, ssh and rsync here, and '
                  'gcloud for an instance of Google Cloud.')
    for name, label, shown in (
        ('gcloudInstance', 'Instance of Google Cloud:',
         'None: the machine below'),
        ('gcloudZone', 'Its zone:', "The zone of gcloud's settings"),
        ('remoteHost', 'Machine:', 'user@host, or the user of the instance'),
        ('remoteSsh', 'Options of ssh:', '-i ~/.ssh/key -p 2222'),
        ('remoteFolder', 'Copy the project into:', 'cutiepy-runs'),
        ('remotePython', 'Python there:', 'python3'),
        ('remoteExclude', 'Leave out:', '.git __pycache__'),
        ('remoteKeepAlive', 'Every minute there run:',
         'touch /run/deadhand')):
      line = QLineEdit()
      line.setPlaceholderText(shown)
      self.__dialog_fields__[name] = line
      form.addRow(label, line)
    self._addCheck(form, 'gcloudStart', 'Start the instance where it is '
                   'stopped')
    self._addCheck(form, 'gcloudStop', 'Stop the instance after each run')
    self._addNote(form, 'Only the project is copied, under its own name; '
                  'what is gone here is deleted there. The program there '
                  'writes its errors with its output, and stops when Stop '
                  'is pressed here.')
    return page

  def _buildAi(self) -> QWidget:
    """Makes the page of the completion by a language model, in a
    scroll area."""
    page = QWidget()
    form = QFormLayout(page)
    self._addCheck(form, 'aiComplete', 'Offer how to go on with the code, '
                   'from a language model on this machine')
    self._addChoice(form, 'aiMode', 'Run by:', (
        "CutiePy, with llama.cpp's server it downloads",
        'A server of my own (advanced)'))
    self._addChoice(form, 'aiManagedModel', 'Model:', [
        ManagedPins.MODELS[name][0] for name in ManagedPins.MODELS])
    self._addCheck(form, 'aiGpu', 'Run it on the GPU, where there is one; '
                   'else it runs light, on the processor')
    self._addChoice(form, 'aiChatModel', 'AI Chat asks:', [
        'The model of the completion'] + [
        ManagedPins.CHAT_MODELS[name][0] for name in
        ManagedPins.CHAT_MODELS])
    self._addNote(form, 'The models of the completion fill in code and '
                  'answer a chat poorly; an instruct model, chosen for AI '
                  'Chat, runs in a server of its own, and is downloaded at '
                  'the first question.')
    note = QLabel('')
    note.setWordWrap(True)
    self.__runtime_note__ = note
    form.addRow(note)
    download, delete = (Button('Download Now'),
                        Button('Delete Downloaded Files'))
    download.setAction(self._downloadModel)
    delete.setAction(self._deleteDownloads)
    holder = QWidget()
    line = QHBoxLayout(holder)
    line.setContentsMargins(0, 0, 0, 0)
    line.addWidget(download)
    line.addWidget(delete)
    line.addStretch(1)
    form.addRow(holder)
    self.__runtime_buttons__ = (download, delete)
    self._addNote(form, '<b>Without a GPU, choose 0.5B.</b> On the '
                  'processor it answers in about a second a key; 1.5B '
                  'takes more than two, 7B far longer (8 processors, '
                  'measured). It runs light there: half the processors, '
                  'below your other programs, about 12,000 letters of '
                  'history, and small questions that give the line at the '
                  'cursor within 1.5 seconds.')
    self._addNote(form, "CutiePy runs llama.cpp's server on this machine "
                  'only, behind a new key at each start, and stops it '
                  'when it closes. Nothing is downloaded until you ask; '
                  'each download is checked against its SHA-256. A '
                  'server of your own:')
    for name, label, shown in (
        ('aiServer', 'Server:', 'http://127.0.0.1:1234/v1'),
        ('aiModel', 'Model:', 'The first the server has')):
      line = QLineEdit()
      line.setPlaceholderText(shown)
      self.__dialog_fields__[name] = line
      form.addRow(label, line)
    self._addSpin(form, 'aiDelay', 'Ask after typing stops for:', ' ms')
    self._addSpin(form, 'aiMaxTokens', 'Let it write at most:', ' tokens')
    self._addCheck(form, 'aiPackages', 'Show the model the packages the '
                   'project imports, and the names they offer')
    self._addCheck(form, 'aiLearn', 'Learn from the suggestions kept: '
                   'show the model those most like the code')
    self._addSpin(form, 'aiKeepSeconds', 'Kept when it still stands after:',
                  ' seconds')
    self._addSpin(form, 'aiHistoryChars', 'Show the model at most:',
                  ' letters of them')
    history = QLabel('')
    history.setWordWrap(True)
    self.__history_note__ = history
    forget = Button('Delete History')
    forget.setAction(self._deleteHistory)
    self.__history_button__ = forget
    form.addRow(history)
    form.addRow(forget)
    self._addNote(form, 'No training: the suggestions you kept go before '
                  'each question, the oldest first, so the server reads '
                  'them from its cache and only one kept since anew. Cute '
                  'IDE runs its model with room for some 86,000 letters '
                  'of them (7B: 37,000); without a GPU keep it small, as '
                  'a long prompt slows each answer.')
    self._addNote(form, 'For a server of your own: an API as OpenAI\'s, as '
                  'LM Studio, llama.cpp\'s server and Ollama give; a '
                  'model of code that fills in the middle, as '
                  'Qwen2.5-Coder, fits best. Tab takes what is offered, '
                  'Esc drops it. What is kept and erased is remembered '
                  'in ai_memory.jsonl beside the session.')
    #  The page is taller than the dialog: in a scroll area its notes keep
    #  the height their wrapped lines need, where squeezed they overlap.
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(page)
    return scroll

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
    #  A name of Python's, so the sample has its kinds of lines, blocks
    #  and windows; its windows are granted as 'preview.Greeter'.
    preview.setUntitledName('preview.py')
    preview.applySettings(IdeSettings())
    preview.setPlainText(self.PREVIEW)
    preview.setReadOnly(True)
    #  The handle between the colors and the sample moves the split.
    columns = QSplitter(Qt.Orientation.Horizontal)
    columns.setChildrenCollapsible(False)
    columns.addWidget(scroll)
    columns.addWidget(preview)
    columns.setStretchFactor(0, 3)
    columns.setStretchFactor(1, 2)
    columns.setSizes([3000, 2000])
    self.__scheme_split__ = columns
    note = QLabel(self.SCHEME_HELP)
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    packNote = QLabel('')
    packNote.setWordWrap(True)
    packNote.setStyleSheet('color: #8a8a92;')
    self.__pack_note__ = packNote
    holder = QWidget()
    held = QVBoxLayout(holder)
    held.setContentsMargins(0, 0, 0, 0)
    held.addWidget(packNote)
    strip = QHBoxLayout()
    pictures = []
    for _ in range(self.THUMBNAILS):
      picture = QLabel()
      picture.setFixedSize(self.THUMBNAIL_WIDTH, self.THUMBNAIL_HEIGHT)
      strip.addWidget(picture)
      pictures.append(picture)
    strip.addStretch(1)
    held.addLayout(strip)
    holder.setVisible(False)
    self.__pack_pictures__ = pictures
    self.__pack_strip__ = holder
    rows = QVBoxLayout(page)
    rows.addLayout(top)
    rows.addWidget(holder)
    rows.addWidget(columns, 1)
    rows.addWidget(note)
    self.__scheme_names__ = names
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
    """Gives the family of the font of code of the scheme chosen, the
    first of its fonts the machine has; '' for the fixed font of the
    system."""
    try:
      fonts = ColorScheme.getFonts(self.__scheme_name__,
                                   self.__scheme_saved__)
    except KeyError:
      fonts = ()
    return CodeStyle.findFamily(fonts)

  def _keepScheme(self, saved: Dict[str, Dict[str, str]]
                  ) -> Dict[str, Dict[str, str]]:
    """Gives the schemes of the user with the one chosen as edited,
    kept as what differs from the preset it is made from."""
    kept = {name: dict(colors) for name, colors in saved.items()}
    name = self.__scheme_name__
    base = ColorScheme.getBase(name, saved)
    changes = ColorScheme.findChanges(self.__scheme_working__, base)
    if ColorScheme.isBuiltIn(name):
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

  def _showSchemePack(self) -> None:
    """Shows what the scheme chosen carries besides its colors, where it
    is one in a folder or made from one, see 'ColorScheme.getPack': its
    pictures in the sample, its author and what it says of itself, and
    its pictures under the box of schemes; nothing for another. Shown
    in 'CodeStyle' until the dialog closes."""
    try:
      pack = ColorScheme.getPack(self.__scheme_name__,
                                 self.__scheme_saved__)
    except KeyError:
      pack = None
    folder = None if pack is None else pack.getFolder()
    if folder == self.__pack_previewed__:
      return
    self.__pack_previewed__ = folder
    told = ''
    if pack is not None:
      family = CodeStyle.findFamily(pack.getFonts())
      told = '%s%s%s Font: %s.' % (pack.getName(), (
          ', by %s' % pack.getAuthor()) if pack.getAuthor() else '', (
          ': %s' % pack.getDescription()) if pack.getDescription()
                         else '.', family or (
          'the fixed font of the system%s' % (
              ', as this machine has none of %s' % ', '.join(
                  pack.getFonts()) if pack.getFonts() else '')))
      if pack.isPlaceholder():
        told += (' Placeholder art, drawn by code. An artist\'s own is '
                 'welcome in its place: see the scheme Example, and '
                 'examples/cutie_py/schemes/Example/README.txt.')
    self.__pack_note__.setText(told)
    shown = pack.findPictures()[:self.THUMBNAILS] if pack else []
    for number, label in enumerate(self.__pack_pictures__):
      if number < len(shown):
        label.setPixmap(QPixmap(shown[number]).scaled(
            self.THUMBNAIL_WIDTH, self.THUMBNAIL_HEIGHT,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation))
        label.setToolTip(os.path.relpath(shown[number], folder))
      else:
        label.clear()
        label.setToolTip('')
      label.setVisible(number < len(shown))
    self.__pack_strip__.setVisible(pack is not None)
    CodeStyle.setSchemePack(pack)
    self.__scheme_preview__.viewport().update()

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
    self.__scheme_working__ = ColorScheme.getBaseColors(base)
    self._showScheme()
    self.__scheme_note__.setText("'%s' has the colors of '%s' again." % (
        name, base))

  def _deleteScheme(self) -> None:
    """Deletes a scheme of the user, and chooses the default one."""
    name = self.__scheme_name__
    if ColorScheme.isBuiltIn(name):
      self.__scheme_note__.setText("A scheme CutiePy comes with, or one "
                                   "in a folder, is not deleted; Restore "
                                   "takes back what you changed of it.")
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
    """Makes the page of the inspections, as PyCharm's: the profile and
    what is done with it at the top; at the left, the groups and their
    inspections, each with a check box, found by a line of text; at the
    right, the one chosen: what it means, its severity, its options and
    Reset to Default."""
    page = QWidget()
    names = QComboBox()
    line = QLineEdit()
    line.setPlaceholderText('Name of a profile')
    buttons = {text: Button(text) for text in (
        'Copy', 'Rename', 'Delete', 'Export...', 'Import...',
        'House Style')}
    buttons['House Style'].setToolTip(
        'Makes the profile House Style, the style of the house on, and '
        'sets Code Style to an indent of 2 and lines of 77.')
    buttons['House Style'].setAction(self.addHouseStyle)
    buttons['Copy'].setAction(self._copyProfile)
    buttons['Rename'].setAction(self._renameProfile)
    buttons['Delete'].setAction(self._deleteProfile)
    buttons['Export...'].setAction(self._askExport)
    buttons['Import...'].setAction(self._askImport)
    top = QHBoxLayout()
    top.addWidget(QLabel('Profile:'))
    top.addWidget(names, 1)
    top.addWidget(line)
    for button in buttons.values():
      top.addWidget(button)
    note = QLabel('')
    note.setWordWrap(True)
    note.setStyleSheet('color: #8a8a92;')
    note.setVisible(False)
    search = QLineEdit()
    search.setPlaceholderText('Find an inspection by its code or words')
    rows = RowList()
    rows.setEmptyText('No inspection matches.')
    rows.setCheckAction(self._checkInspection)
    rows.setCurrentAction(lambda row: self._showInspection(
        row.getPayload()))
    left = QWidget()
    leftRows = QVBoxLayout(left)
    leftRows.setContentsMargins(0, 0, 0, 0)
    leftRows.addWidget(search)
    leftRows.addWidget(rows, 1)
    resetAll = Button('Reset Profile')
    resetAll.setAction(self._resetProfile)
    leftRows.addWidget(resetAll)
    right = QWidget()
    detail = QVBoxLayout(right)
    title = QLabel('')
    title.setWordWrap(True)
    words = QLabel('')
    words.setWordWrap(True)
    severity = QComboBox()
    for value in Inspections.SEVERITIES:
      severity.addItem(Inspections.NAMES[value])
    severityRow = QWidget()
    severityLine = QHBoxLayout(severityRow)
    severityLine.setContentsMargins(0, 0, 0, 0)
    severityLine.addWidget(QLabel('Severity:'))
    severityLine.addWidget(severity, 1)
    detail.addWidget(title)
    detail.addWidget(words)
    detail.addWidget(severityRow)
    fields = {}
    for key, options in Inspections.OPTIONS.items():
      for option in options:
        name, label, default = option[:3]
        holder = QWidget()
        held = QHBoxLayout(holder)
        held.setContentsMargins(0, 0, 0, 0)
        if isinstance(default, bool):
          field = QCheckBox(label)
          held.addWidget(field)
        else:
          field = QSpinBox() if isinstance(default, int) else QLineEdit()
          if isinstance(default, int):
            field.setRange(option[3], option[4])
          held.addWidget(QLabel('%s:' % label))
          held.addWidget(field, 1)
        holder.setVisible(False)
        detail.addWidget(holder)
        fields[key, name] = (holder, field)
    reset = Button('Reset to Default')
    reset.setAction(self._resetShown)
    detail.addWidget(reset)
    detail.addStretch(1)
    split = QSplitter(Qt.Orientation.Horizontal)
    split.setChildrenCollapsible(False)
    split.addWidget(left)
    split.addWidget(right)
    split.setStretchFactor(0, 3)
    split.setStretchFactor(1, 2)
    split.setSizes([3000, 2000])
    told = QLabel(self.INSPECTION_HELP)
    told.setWordWrap(True)
    told.setStyleSheet('color: #8a8a92;')
    column = QVBoxLayout(page)
    column.addLayout(top)
    column.addWidget(note)
    column.addWidget(split, 1)
    column.addWidget(told)
    self.__profile_names__, self.__profile_line__ = names, line
    self.__profile_note__ = note
    self.__inspection_list__ = rows
    self.__inspection_search__ = search
    self.__inspection_filter__ = ''
    self.__inspection_title__, self.__inspection_words__ = title, words
    self.__inspection_severity__ = severity
    self.__severity_row__ = severityRow
    self.__option_fields__ = fields
    self.__inspection_reset__ = reset
    self.__inspection_buttons__ = [*buttons.values(), resetAll, reset]
    self.__inspection_profiles__ = {Inspections.DEFAULT: {}}
    self.__inspection_profile__ = Inspections.DEFAULT
    return page

  def showInspection(self, key: str) -> None:
    """
    Shows the page Inspections with an inspection chosen, as Alt+Enter's
    Edit Inspection Settings asks.

    Raises
    ------

    KeyError
      There is no inspection of the key.
    """
    Inspections.getEntry(key)
    tabs = self.__dialog_tabs__
    tabs.setCurrentIndex([tabs.tabText(index) for index in range(
        tabs.count())].index('Inspections'))
    self.__inspection_search__.setText('')
    self.__inspection_filter__ = ''
    self.__inspection_shown__ = ('key', key)
    self._showInspections()

  def _tellProfile(self, text: str) -> None:
    """Says what was done to the profiles under them; the line is hidden
    while it says nothing."""
    self.__profile_note__.setText(text)
    self.__profile_note__.setVisible(bool(text))

  def _getProfile(self) -> Dict[str, Any]:
    """Gives the profile chosen, as edited."""
    return self.__inspection_profiles__[self.__inspection_profile__]

  def _setProfile(self, profile: Dict[str, Any]) -> None:
    """Puts the profile chosen as edited, and shows it."""
    self.__inspection_profiles__[self.__inspection_profile__] = profile
    self._showInspections()

  def _fillProfileNames(self) -> None:
    """Fills the box of profiles, 'Default' first, the one chosen
    current."""
    names = self.__profile_names__
    names.clear()
    shown = [Inspections.DEFAULT] + sorted(
        name for name in self.__inspection_profiles__
        if name != Inspections.DEFAULT)
    for name in shown:
      names.addItem(name)
    names.setCurrentIndex(shown.index(self.__inspection_profile__))

  def _findRows(self) -> List[Row]:
    """Gives the rows of the groups and inspections the text typed
    finds: a group, checked when all of its inspections are on, partly
    when some are, then its inspections; what the profile changes of
    CutiePy's own blue, a group too when it changes any of its own."""
    profile, text = self._getProfile(), self.__inspection_filter__
    rows = []
    for group in Inspections.GROUPS:
      entries = [entry for entry in Inspections.getEntries(group)
                 if not text or text in ' '.join(
                     (entry[0], entry[2], entry[3])).lower()]
      if not entries:
        continue
      every = Inspections.getEntries(group)
      on = sum(1 for entry in every
               if Inspections.isOn(profile, entry[0]))
      check = True if on == len(every) else 'partial' if on else False
      changed = any(Inspections.isChanged(profile, entry[0])
                    for entry in every)
      rows.append(Row(group, '%d of %d on' % (on, len(every)),
                      payload=('group', group), bold=True, check=check,
                      color='blue' if changed else None))
      for entry in entries:
        key = entry[0]
        shown = entry[2] if group == 'Python' else '%s  %s' % (
            key, entry[2])
        rows.append(Row(
            shown, Inspections.NAMES[Inspections.getSeverity(
                profile, key)], payload=('key', key), indent=1,
            check=Inspections.isOn(profile, key),
            color='blue' if Inspections.isChanged(profile, key) else None))
    return rows

  def _showInspections(self) -> None:
    """Shows the rows anew, the same one current, and what is chosen at
    the right."""
    rows = self._findRows()
    shown = self.__inspection_shown__
    self.__inspection_list__.setRows(rows, True)
    payloads = [row.getPayload() for row in rows]
    if shown in payloads:
      self.__inspection_list__.setCurrentIndex(payloads.index(shown),
                                               False)
    elif rows:
      self.__inspection_list__.setCurrentIndex(0, False)
      shown = payloads[0]
    self._showInspection(shown)

  def _showInspection(self, shown: Optional[Tuple[str, str]]) -> None:
    """Shows a group or an inspection at the right: for an inspection,
    its title, code and group, what it means, its severity and options
    as the profile has them; for a group, how many are on. Reset to
    Default is offered where the profile changes anything."""
    self.__inspection_shown__ = shown
    profile = self._getProfile()
    for holder, _ in self.__option_fields__.values():
      holder.setVisible(False)
    if shown is None:
      self.__inspection_title__.setText('')
      self.__inspection_words__.setText('')
      self.__severity_row__.setVisible(False)
      self.__inspection_reset__.setEnabled(False)
      return
    kind, name = shown
    if kind == 'group':
      entries = Inspections.getEntries(name)
      on = sum(1 for entry in entries
               if Inspections.isOn(profile, entry[0]))
      self.__inspection_title__.setText('<b>%s</b>' % name)
      self.__inspection_words__.setText(
          '%d inspections, %d of them on. Reset to Default takes back '
          'what the profile changes of each.' % (len(entries), on))
      self.__severity_row__.setVisible(False)
      self.__inspection_reset__.setEnabled(any(
          Inspections.isChanged(profile, entry[0]) for entry in entries))
      return
    key, group, title, words = Inspections.getEntry(name)[:4]
    self.__inspection_title__.setText('<b>%s</b><br><span style="color: '
                                      '#8a8a92;">%s, %s</span>' % (
                                          title, key, group))
    extra = {'E111': ' It follows the indentation of the file, or of Code '
                     'Style.',
             'E501': ' It follows the line length of Code Style.'}
    self.__inspection_words__.setText(words + extra.get(key, ''))
    self.__severity_row__.setVisible(True)
    self.__inspection_severity__.setCurrentIndex(
        Inspections.SEVERITIES.index(Inspections.getSeverity(profile,
                                                             key)))
    for option in Inspections.getOptions(key):
      holder, field = self.__option_fields__[key, option[0]]
      value = Inspections.getOption(profile, key, option[0])
      if isinstance(field, QCheckBox):
        field.setChecked(value)
      elif isinstance(field, QSpinBox):
        field.setValue(value)
      else:
        field.setText(value)
        field.setStyleSheet('')
      holder.setVisible(True)
    self.__inspection_reset__.setEnabled(
        Inspections.isChanged(profile, key))

  def _checkInspection(self, row: Row) -> None:
    """Turns an inspection on or off, or a group: all on, or all off
    when all were on."""
    profile = self._getProfile()
    kind, name = row.getPayload()
    keys = [name] if kind == 'key' else [
        entry[0] for entry in Inspections.getEntries(name)]
    on = not all(Inspections.isOn(profile, key) for key in keys)
    for key in keys:
      profile = Inspections.changeProfile(profile, key, 'on', on)
    self._setProfile(profile)

  def _resetShown(self) -> None:
    """Takes back what the profile changes of the inspection shown, or
    of each inspection of the group shown."""
    shown = self.__inspection_shown__
    if shown is None:
      return
    kind, name = shown
    keys = [name] if kind == 'key' else [
        entry[0] for entry in Inspections.getEntries(name)]
    profile = self._getProfile()
    for key in keys:
      profile = Inspections.resetProfile(profile, key)
    self._setProfile(profile)

  def _resetProfile(self) -> None:
    """Takes back everything the profile chosen changes."""
    self._setProfile({})
    self._tellProfile("'%s' is as CutiePy has it." %
                      self.__inspection_profile__)

  def _pollInspections(self) -> None:
    """Follows the page: another profile chosen, the text typed, the
    severity or an option of the inspection shown changed. A text option
    Python cannot read as a regular expression is red, and not kept."""
    chosen = self.__profile_names__.currentText()
    if chosen and chosen != self.__inspection_profile__:
      self.__inspection_profile__ = chosen
      self._tellProfile('')
      self._showInspections()
    text = self.__inspection_search__.text().strip().lower()
    if text != self.__inspection_filter__:
      self.__inspection_filter__ = text
      self._showInspections()
    shown = self.__inspection_shown__
    if shown is None or shown[0] != 'key':
      return
    key = shown[1]
    profile = self._getProfile()
    changed = profile
    severity = Inspections.SEVERITIES[
        self.__inspection_severity__.currentIndex()]
    if severity != Inspections.getSeverity(profile, key):
      changed = Inspections.changeProfile(changed, key, 'severity',
                                          severity)
    for option in Inspections.getOptions(key):
      field = self.__option_fields__[key, option[0]][1]
      if isinstance(field, QCheckBox):
        value = field.isChecked()
      elif isinstance(field, QSpinBox):
        value = field.value()
      else:
        value = field.text()
        try:
          Inspections.checkOption(option, value, key)
        except ValueError:
          field.setStyleSheet('color: #ee6262;')
          continue
        field.setStyleSheet('')
      if value != Inspections.getOption(changed, key, option[0]):
        changed = Inspections.changeProfile(changed, key, 'options',
                                            value, option[0])
    if changed != profile:
      self._setProfile(changed)

  def _findNewName(self, wanted: str) -> Optional[str]:
    """Gives the name typed, or one made from what is wanted, when no
    profile has it yet; None, and says so, when one has."""
    typed = self.__profile_line__.text().strip()
    name = typed or wanted
    if name in self.__inspection_profiles__:
      self._tellProfile(
          "A profile '%s' is there already; type another name." % name)
      return None
    return name

  def _copyProfile(self) -> None:
    """Makes a profile of the one chosen, named as typed, or as the one
    chosen with ' copy', and chooses it."""
    old = self.__inspection_profile__
    name = self._findNewName('%s copy' % old)
    if name is None:
      return
    self.__inspection_profiles__[name] = copy.deepcopy(self._getProfile())
    self.__inspection_profile__ = name
    self.__profile_line__.clear()
    self._fillProfileNames()
    self._showInspections()
    self._tellProfile("'%s' is made from '%s'." % (name, old))

  def addHouseStyle(self) -> None:
    """Makes the profile House Style anew, see 'Inspections.HOUSE', and
    chooses it; and sets Code Style to the house's: an indent of 2 and
    lines of 77."""
    name = Inspections.HOUSE
    self.__inspection_profiles__[name] = copy.deepcopy(
        Inspections.HOUSE_PROFILE)
    self.__inspection_profile__ = name
    self._fillProfileNames()
    self._showInspections()
    self.__dialog_fields__['indentSize'].setValue(2)
    self.__dialog_fields__['maxLineLength'].setValue(77)
    self._tellProfile("'%s' is made and chosen; Code Style is set to an "
                      'indent of 2 and lines of 77.' % name)

  def _renameProfile(self) -> None:
    """Names the profile chosen as typed; not 'Default'."""
    old = self.__inspection_profile__
    if old == Inspections.DEFAULT:
      self._tellProfile("'Default' keeps its name; Copy makes "
                        'one to name.')
      return
    if not self.__profile_line__.text().strip():
      self._tellProfile('Type the new name first.')
      return
    name = self._findNewName(old)
    if name is None:
      return
    self.__inspection_profiles__[name] = (
        self.__inspection_profiles__.pop(old))
    self.__inspection_profile__ = name
    self.__profile_line__.clear()
    self._fillProfileNames()
    self._tellProfile("'%s' is named '%s'." % (old, name))

  def _deleteProfile(self) -> None:
    """Deletes the profile chosen, and chooses 'Default'; not
    'Default'."""
    old = self.__inspection_profile__
    if old == Inspections.DEFAULT:
      self._tellProfile("'Default' cannot be deleted; Reset "
                        'Profile takes back its changes.')
      return
    self.__inspection_profiles__.pop(old)
    self.__inspection_profile__ = Inspections.DEFAULT
    self._fillProfileNames()
    self._showInspections()
    self._tellProfile("'%s' is deleted." % old)

  def exportProfile(self, path: str) -> None:
    """
    Writes the profile chosen to a file, as JSON, with its name.

    Raises
    ------

    OSError
      The file cannot be written.
    """
    record = {self.PROFILE_MARK: 1, 'name': self.__inspection_profile__,
              'inspections': self._getProfile()}
    with open(path, 'w', encoding='utf-8') as file:
      json.dump(record, file, indent=2, sort_keys=True)
      file.write('\n')
    self._tellProfile("'%s' is written to %s." % (
        self.__inspection_profile__, path))

  def importProfile(self, path: str) -> str:
    """
    Reads a profile exported to a file and makes it one of the
    profiles, named as typed, else as in the file, and chooses it.
    Gives its name.

    Raises
    ------

    OSError
      The file cannot be read.
    ValueError
      The file holds no profile of inspections of CutiePy, or a
      profile there is already has the name.
    """
    with open(path, encoding='utf-8') as file:
      try:
        record = json.load(file)
      except ValueError as refusal:
        raise ValueError('%s is no JSON: %s' % (path, refusal))
    marked = isinstance(record, dict) and 1 in (
        record.get(self.PROFILE_MARK), record.get(self.FORMER_PROFILE_MARK))
    if not marked or not isinstance(record.get('name'), str):
      raise ValueError('%s holds no profile of inspections of CutiePy.'
                       % path)
    typed = self.__profile_line__.text().strip()
    name = typed or record['name']
    if name in self.__inspection_profiles__:
      raise ValueError("A profile '%s' is there already; type another "
                       'name to import it as.' % name)
    profile = Inspections.checkProfiles({name: record.get(
        'inspections')})[name]
    self.__inspection_profiles__[name] = profile
    self.__inspection_profile__ = name
    self.__profile_line__.clear()
    self._fillProfileNames()
    self._showInspections()
    self._tellProfile("'%s' is read from %s." % (name, path))
    return name

  def _askExport(self) -> None:
    """Asks where to write the profile chosen, and writes it there."""
    path = QFileDialog.getSaveFileName(
        self, 'Export Profile', '%s.json' % self.__inspection_profile__)
    if not path:
      return
    try:
      self.exportProfile(path)
    except OSError as refusal:
      self._tellProfile(str(refusal))

  def _askImport(self) -> None:
    """Asks for a file of a profile exported, and reads it."""
    path = QFileDialog.getOpenFileName(self, 'Import Profile', '')
    if not path:
      return
    try:
      self.importProfile(path)
    except (OSError, ValueError) as refusal:
      self._tellProfile(str(refusal))

  def _buildTemplates(self) -> QWidget:
    """Makes the page of the live templates: the words at the left, the
    word chosen and its body at the right."""
    page = QWidget()
    words = RowList()
    words.setEmptyText('No templates.')
    words.setCurrentAction(lambda row: self._showTemplate(row.getPayload()))
    word = QLineEdit()
    word.setPlaceholderText('The word Tab makes into the template')
    body = QPlainTextEdit()
    body.setFont(CodeStyle.getFont())
    body.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    keep, remove, restore = (Button('Keep Template'), Button('Remove'),
                             Button("Restore CutiePy's"))
    keep.setAction(self.keepTemplate)
    remove.setAction(self.removeTemplate)
    restore.setAction(self.restoreTemplate)
    buttons = QHBoxLayout()
    for button in (keep, remove, restore):
      buttons.addWidget(button)
    buttons.addStretch(1)
    note = QLabel('')
    note.setWordWrap(True)
    guide = QLabel(self.TEMPLATES_HELP)
    guide.setWordWrap(True)
    guide.setStyleSheet('color: #8a8a92;')
    right = QWidget()
    column = QVBoxLayout(right)
    column.setContentsMargins(0, 0, 0, 0)
    column.addWidget(QLabel('Word:'))
    column.addWidget(word)
    column.addWidget(QLabel('Body:'))
    column.addWidget(body, 1)
    column.addLayout(buttons)
    column.addWidget(note)
    column.addWidget(guide)
    splitter = QSplitter(Qt.Orientation.Horizontal)
    splitter.addWidget(words)
    splitter.addWidget(right)
    splitter.setStretchFactor(1, 2)
    rows = QVBoxLayout(page)
    rows.addWidget(splitter)
    self.__template_list__, self.__template_word__ = words, word
    self.__template_body__, self.__template_note__ = body, note
    self.__template_buttons__ = [keep, remove, restore]
    return page

  def _refreshTemplates(self, chosen: Optional[str] = None) -> None:
    """Lists the words of the templates, CutiePy's and the user's, each
    with what it is, the word chosen current, else the first."""
    own = self.__dialog_templates__
    rows = []
    for word in sorted(set(LiveTemplates.BUILT_IN) | set(own)):
      if word in own and not own[word]:
        detail = "CutiePy's, removed"
      elif word in own and word in LiveTemplates.BUILT_IN:
        detail = "CutiePy's, changed"
      elif word in own:
        detail = 'yours'
      else:
        detail = LiveTemplates.describe(word)
      rows.append(Row(word, detail, payload=word))
    listed = self.__template_list__
    listed.setRows(rows)
    names = [row.getPayload() for row in rows]
    if rows:
      listed.setCurrentIndex(names.index(chosen) if chosen in names else 0)

  def _showTemplate(self, word: str) -> None:
    """Shows a template: its word and its body, CutiePy's where the
    user removed it."""
    own = self.__dialog_templates__
    body = own.get(word) or LiveTemplates.BUILT_IN.get(word, ('', ''))[1]
    self.__template_word__.setText(word)
    self.__template_body__.setPlainText(body)

  def getTemplates(self) -> Dict[str, str]:
    """Gives the user's live templates as the page holds them."""
    return dict(self.__dialog_templates__)

  def getTemplateNote(self) -> str:
    """Gives what the page of the templates says."""
    return self.__template_note__.text()

  def keepTemplate(self) -> None:
    """Keeps the word and the body written as a template of the user,
    where the word is a name and the body's fields are sound; one the
    same as CutiePy's is CutiePy's again."""
    word = self.__template_word__.text().strip()
    body = self.__template_body__.toPlainText()
    if not word.isidentifier():
      self.__template_note__.setText("'%s' is no word Tab can follow: a "
                                     'word is a name.' % word)
      return
    if not body:
      self.__template_note__.setText('The body is empty; Remove takes a '
                                     'template away.')
      return
    try:
      LiveTemplates.expand(body, '', '  ')
    except ValueError as refusal:
      self.__template_note__.setText(str(refusal))
      return
    if body == LiveTemplates.BUILT_IN.get(word, ('', None))[1]:
      self.__dialog_templates__.pop(word, None)
    else:
      self.__dialog_templates__[word] = body
    self.__template_note__.setText("'%s' kept." % word)
    self._refreshTemplates(word)

  def removeTemplate(self) -> None:
    """Takes the template of the word written away: the user's, or
    one of CutiePy's, which Restore brings back."""
    word = self.__template_word__.text().strip()
    if word in LiveTemplates.BUILT_IN:
      self.__dialog_templates__[word] = ''
    else:
      self.__dialog_templates__.pop(word, None)
    self.__template_note__.setText("'%s' removed." % word)
    self._refreshTemplates(word)

  def restoreTemplate(self) -> None:
    """Brings CutiePy's template of the word written back."""
    word = self.__template_word__.text().strip()
    if word not in LiveTemplates.BUILT_IN:
      self.__template_note__.setText("CutiePy has no template '%s'." % word)
      return
    self.__dialog_templates__.pop(word, None)
    self.__template_note__.setText("CutiePy's '%s' is back." % word)
    self._refreshTemplates(word)
    self._showTemplate(word)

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
    """Gives the command chosen the keys CutiePy gives it."""
    name = self.__keymap_shown__
    if name is not None:
      self._changeKeys(self.__default_keys__[name])

  def _restoreKeymap(self) -> None:
    """Gives every command the keys CutiePy gives it."""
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

  def _pollRuntime(self) -> None:
    """Tells on the page of AI completion how much of the model chosen
    in its box is still to download, and how much all the downloads
    take on the disk."""
    memory, history = self.__dialog_memory__, self.__history_note__
    if memory is not None and history is not None:
      try:
        told = '%d suggestions kept, %d erased, in %s.' % (
            memory.countKept(), memory.countErased(), memory.getPath())
      except ValueError as refusal:
        told = str(refusal)
      if history.text() != told:
        history.setText(told)
    runtime, note = self.__dialog_runtime__, self.__runtime_note__
    if runtime is None or note is None:
      return
    model = self._readValue('aiManagedModel')
    try:
      if runtime.isDownloading():
        text = 'Downloading: %s.' % runtime.poll()[1]
      else:
        pending = runtime.countPending(model)
        text = ('This model is downloaded.' if not pending else
                'This model needs %d MB more downloaded.' % (
                  -(-pending // 1000000)))
      text += (' Downloaded so far, the server and every model: %d MB,'
               ' in %s.' % (-(-runtime.countDownloaded() // 1000000),
                            runtime.getInstall().getRoot()))
    except ValueError as refusal:
      text = str(refusal)
    if note.text() != text:
      note.setText(text)

  def _downloadModel(self) -> None:
    """Downloads llama.cpp's server and the model chosen in the box."""
    runtime = self.__dialog_runtime__
    if runtime is None or runtime.isDownloading():
      return
    try:
      runtime.download(self._readValue('aiManagedModel'))
    except ValueError as refusal:
      self.__runtime_note__.setText(str(refusal))

  def _deleteHistory(self) -> None:
    """Deletes every suggestion remembered, kept and erased alike."""
    if self.__dialog_memory__ is not None:
      self.__dialog_memory__.forget()
      self._pollRuntime()

  def _deleteDownloads(self) -> None:
    """Stops the server and deletes all it downloaded."""
    runtime = self.__dialog_runtime__
    if runtime is None:
      return
    freed = runtime.deleteDownloads()
    self.__runtime_note__.setText('Deleted %d MB.' % (
        -(-freed // 1000000)))

  def timerEvent(self, event: QTimerEvent) -> None:
    """Reformats the sample when the settings changed, and follows the
    page of the keys."""
    self.refreshPreview()
    self._pollKeymap()
    self._pollInspections()
    self._pollScheme()
    self._showSchemePack()
    self._pollRuntime()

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
      CodeStyle.setSchemePack(self.__pack_original__)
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
