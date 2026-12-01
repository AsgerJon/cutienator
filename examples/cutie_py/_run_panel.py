"""RunPanel runs a program in CutiePy and shows what it writes: a file
of Python, or Python's own prompt."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ..cute_kit import IconStrip, SearchField
from ._ide_icons import IdeIcons
from ._output_view import OutputView
from ._script_runner import ScriptRunner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional


class RunPanel(QWidget):
  """
  A program run, and what it writes, in an 'OutputView', with a field
  under it for what to type to the program: Return sends the line, Up
  and Down go through the lines sent before. The buttons run again,
  stop and clear.

  The window has two: Run, for the files run, and Console, for Python's
  own interactive prompt, 'python -i', which reads the lines typed as
  code. Its prompts '>>> ' and '... ' come on the channel of errors, as
  Python writes them there when it is not at a terminal; the panel shows
  them gray.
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
  __panel_runner__ = None
  __panel_output__ = None
  __panel_input__ = None
  __panel_title__ = None
  __panel_strip__ = None
  __again_action__ = None
  __finish_action__ = None
  __panel_history__ = None
  __history_index__ = 0
  __console_mode__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRunner(self) -> ScriptRunner:
    """Gives the runner."""
    return self.__panel_runner__

  def getOutput(self) -> OutputView:
    """Gives the view of the output."""
    return self.__panel_output__

  def getInput(self) -> SearchField:
    """Gives the field of what to type to the program."""
    return self.__panel_input__

  def isRunning(self) -> bool:
    """Tells whether a program runs."""
    return self.__panel_runner__.isRunning()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setAgainAction(self, action: Callable[[], None]) -> None:
    """Sets the function the button that runs again calls."""
    self.__again_action__ = action

  def setFinishAction(self, action: Callable[[int, bool], None]) -> None:
    """Sets the function told the end of each run, its exit code and
    whether it crashed or was stopped."""
    self.__finish_action__ = action

  def setOpenAction(self, action: Callable[[str, int], None]) -> None:
    """Sets the function given the file and line of a link clicked."""
    self.__panel_output__.setOpenAction(action)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteOutput(self, text: str, kind: str) -> None:
    """Shows what the program wrote; in the console the prompts gray."""
    if self.__console_mode__ and kind == 'error':
      stripped = text.replace('>>> ', '').replace('... ', '')
      if not stripped.strip():
        self.__panel_output__.append(text, 'system')
        return
    self.__panel_output__.append(text, kind)

  def _noteFinish(self, code: int, crashed: bool, seconds: float) -> None:
    """Shows how the run ended."""
    if crashed:
      line = '\nStopped after %.2f s\n' % seconds
    else:
      line = '\nFinished with exit code %d in %.2f s\n' % (code, seconds)
    self.__panel_output__.append(line, 'system')
    title = self.__panel_title__.text().replace('Running', 'Ran')
    self.__panel_title__.setText(title)
    if self.__finish_action__ is not None:
      self.__finish_action__(code, crashed)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, console: bool = False,
               parent: Optional[QWidget] = None) -> None:
    """A panel of runs, or of the console."""
    super().__init__(parent)
    self.__console_mode__ = bool(console)
    self.__panel_history__ = []
    runner = ScriptRunner(self)
    runner.setOutputAction(self._noteOutput)
    runner.setFinishAction(self._noteFinish)
    strip = IconStrip()
    again = 'Start the console again' if console else (
        'Run again  (Ctrl+F5)')
    strip.addButton(IdeIcons.drawRerun, again, self._again)
    strip.addButton(IdeIcons.drawStop, 'Stop  (Ctrl+F2)', self.stop)
    strip.addButton(IdeIcons.drawClear, 'Clear', self.clear)
    title = QLabel('Python console' if console else 'Nothing run yet.')
    output = OutputView()
    field = SearchField()
    field.setPlaceholderText(
        '>>> Python here; Return runs it' if console else
        'Input to the program; Return sends it')
    field.setFont(output.font())
    Key = Qt.Key
    field.setKeyAction(Key.Key_Return, self.sendInput)
    field.setKeyAction(Key.Key_Enter, self.sendInput)
    field.setKeyAction(Key.Key_Up, lambda: self._recall(-1))
    field.setKeyAction(Key.Key_Down, lambda: self._recall(1))
    head = QHBoxLayout()
    head.setContentsMargins(4, 2, 4, 2)
    head.addWidget(strip)
    head.addWidget(title, 1)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(0, 0, 0, 0)
    rows.setSpacing(2)
    rows.addLayout(head)
    rows.addWidget(output, 1)
    rows.addWidget(field)
    self.__panel_runner__, self.__panel_strip__ = runner, strip
    self.__panel_title__, self.__panel_output__ = title, output
    self.__panel_input__ = field

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _again(self) -> None:
    """Runs again, or starts the console again."""
    if self.__again_action__ is not None:
      self.__again_action__()

  def _recall(self, step: int) -> None:
    """Puts a line sent before in the field."""
    history = self.__panel_history__
    if not history:
      return
    index = max(0, min(len(history), self.__history_index__ + step))
    self.__history_index__ = index
    field = self.__panel_input__
    field.setText(history[index] if index < len(history) else '')
    field.syncText()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """As high as the panels at the bottom."""
    return QSize(600, 220)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def run(self, program: str, arguments: List[str], folder: str,
          environment: Dict[str, str], title: str,
          shown: Optional[str] = None) -> None:
    """
    Runs a program, its title shown, what it writes shown under the
    runs before, after the command, or the line given in its place.

    Raises
    ------

    OSError
      The program did not start.
    """
    self.__panel_title__.setText('Running %s' % title)
    if shown is None:
      shown = ' '.join([program] + list(arguments))
    self.__panel_output__.append('%s\n' % shown, 'system')
    self.__panel_runner__.start(program, arguments, folder, environment)

  def sendInput(self) -> None:
    """Sends the line typed to the program, and shows it."""
    field = self.__panel_input__
    text = field.text()
    field.setText('')
    field.syncText()
    if text:
      self.__panel_history__.append(text)
    self.__history_index__ = len(self.__panel_history__)
    if not self.isRunning():
      self.__panel_output__.append('Nothing runs to read that.\n',
                                   'system')
      return
    self.__panel_output__.append(text + '\n', 'echo')
    self.__panel_runner__.write(text + '\n')

  def sendCode(self, code: str) -> None:
    """Sends lines of code to the console as Python's prompt needs
    them, and shows them: its empty lines left out, as an empty line ends
    a block there, and an empty line put after each block, before the
    next line that is not indented, unless that goes on with the block,
    as 'else' does."""
    lines = []
    for line in code.split('\n'):
      if not line.strip():
        continue
      indented = line[:1] in (' ', '\t')
      after = lines and lines[-1][:1] in (' ', '\t')
      if after and not indented and not re.match(
          r'(else|elif|except|finally)\b', line):
        lines.append('')
      lines.append(line)
    if lines and lines[-1][:1] in (' ', '\t'):
      lines.append('')
    text = '\n'.join(lines) + '\n'
    self.__panel_output__.append(text, 'echo')
    self.__panel_runner__.write(text)

  def stop(self) -> None:
    """Stops the program."""
    self.__panel_runner__.stop()

  def clear(self) -> None:
    """Clears the output."""
    self.__panel_output__.clear()
