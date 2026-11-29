"""SettingsDialog is where the user of Cute IDE chooses the style of
code, the actions on save and auto-save."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QCheckBox, QComboBox, QDialog
from cutienator.QtWidgets import QFormLayout, QHBoxLayout, QLabel
from cutienator.QtWidgets import QPlainTextEdit, QSpinBox, QTabWidget
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button
from ._code_formatter import CodeFormatter
from ._code_style import CodeStyle
from ._ide_settings import IdeSettings
from ._python_highlighter import PythonHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from cutienator.QtCore import QTimerEvent


class SettingsDialog(QDialog):
  """
  The settings of an 'IdeSettings' in three pages: Code Style, with a
  sample of code reformatted to the style as it is set; Actions on
  Save; and Auto-Save. OK keeps what is set, Cancel leaves it, and
  Reset to Defaults sets every setting back.

  Each setting has one widget, by its name: a 'QSpinBox' for a number,
  bounded as the setting is, a 'QCheckBox' for a yes or no, a
  'QPlainTextEdit' for the text of the notice, and a 'QComboBox' for
  where the notice goes. Qt would tell of each change by a signal; the
  dialog asks its widgets on a timer, every 'TICK' milliseconds, and
  reformats the sample when the settings changed.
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

  #  Fallback Variables

  #  Private Variables
  __dialog_fields__ = None
  __dialog_preview__ = None
  __dialog_highlighter__ = None
  __dialog_accepted__ = False
  __shown_settings__ = None
  __timer_id__ = None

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

  def _readValue(self, name: str) -> Any:
    """Gives what the widget of a setting holds."""
    widget = self.__dialog_fields__[name]
    if isinstance(widget, QSpinBox):
      return widget.value()
    if isinstance(widget, QCheckBox):
      return widget.isChecked()
    if isinstance(widget, QComboBox):
      return widget.currentIndex() == 1
    return widget.toPlainText()

  def createSettings(self) -> IdeSettings:
    """Gives the settings as the widgets hold them."""
    return IdeSettings(**{name: self._readValue(name)
                          for name in self.__dialog_fields__})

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
      else:
        widget.setPlainText(value)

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
    tabs = QTabWidget()
    tabs.addTab(self._buildStyle(), 'Code Style')
    tabs.addTab(self._buildActions(), 'Actions on Save')
    tabs.addTab(self._buildAutoSave(), 'Auto-Save')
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
    """Reformats the sample when the settings changed."""
    self.refreshPreview()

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
