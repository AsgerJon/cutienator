"""DebugPanel shows a program run under the debugger of CutiePy: where
it stopped, its frames and variables, and what it writes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QHBoxLayout, QLabel, QSplitter, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import IconStrip, Row, RowList, SearchField
from ._code_style import CodeStyle
from ._debug_session import DebugSession
from ._ide_icons import IdeIcons
from ._output_view import OutputView

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

  Place = Callable[[str, int], None]
  Settings = Dict[str, Dict[int, Dict[str, str]]]


class DebugPanel(QWidget):
  """
  A program run under the debugger: at the top the buttons, Resume,
  Pause, Step Over, Step Into, Step Out and Stop, and how it goes; under
  them the frames where it stopped, innermost first, the variables of
  the frame chosen, and what the program writes; at the bottom a field
  that, while the program is stopped, evaluates a line of Python in the
  frame chosen, and while it runs, sends the program a line to read;
  Shift+Return there watches the line instead.

  The watches are expressions shown above the variables of the frame
  chosen, each with what it gives there, at every stop; choosing one
  takes it out, back into the field to change. What a breakpoint that
  logs writes is in the output of the program, in its order.

  A frame chosen shows its variables and its place, by the function of
  places; the window shows where the program stopped, told by the
  function of stops, with the file and line, or None when it goes on.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  REASONS = {'breakpoint': 'at a breakpoint', 'step': 'after a step',
             'pause': 'paused', 'exception': 'at an exception'}

  #  Fallback Variables

  #  Private Variables
  __panel_session__ = None
  __panel_title__ = None
  __panel_frames__ = None
  __panel_variables__ = None
  __panel_output__ = None
  __panel_input__ = None
  __frame_index__ = 0
  __place_action__ = None
  __stop_action__ = None
  __again_action__ = None
  __panel_title_text__ = ''
  __panel_watches__ = None
  __watches_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSession(self) -> DebugSession:
    """Gives the session of the program run."""
    return self.__panel_session__

  def getFrames(self) -> RowList:
    """Gives the list of the frames."""
    return self.__panel_frames__

  def getVariables(self) -> RowList:
    """Gives the list of the variables."""
    return self.__panel_variables__

  def getOutput(self) -> OutputView:
    """Gives the view of what the program writes."""
    return self.__panel_output__

  def getInput(self) -> SearchField:
    """Gives the field of what to evaluate, or to send."""
    return self.__panel_input__

  def getTitle(self) -> str:
    """Gives the text at the top: how the program goes."""
    return self.__panel_title__.text()

  def isRunning(self) -> bool:
    """Tells whether a program runs under the debugger."""
    return self.__panel_session__.isRunning()

  def isStopped(self) -> bool:
    """Tells whether the program is stopped at a line."""
    return self.__panel_session__.getStopped() is not None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPlaceAction(self, action: Place) -> None:
    """Sets the function given the file and line of a frame chosen, and
    of a link in the output clicked."""
    self.__place_action__ = action
    self.__panel_output__.setOpenAction(action)

  def setStopAction(self, action: Callable[[Optional[str], int], None]
                    ) -> None:
    """Sets the function told the file and line the program stopped at,
    or None and 0 when it goes on or ends."""
    self.__stop_action__ = action

  def setAgainAction(self, action: Callable[[], None]) -> None:
    """Sets the function the button that runs again calls."""
    self.__again_action__ = action

  def getWatches(self) -> List[str]:
    """Gives the expressions watched, in order."""
    return list(self.__panel_watches__ or ())

  def setWatches(self, watches: List[str]) -> None:
    """Sets the expressions watched, tells the program running, and
    shows them anew where it is stopped."""
    self.__panel_watches__ = [str(text) for text in watches if str(
        text).strip()]
    session = self.__panel_session__
    session.sendWatches(self.__panel_watches__)
    if self.isStopped():
      session.send({'do': 'frame', 'index': self.__frame_index__})
    if self.__watches_action__ is not None:
      self.__watches_action__(self.getWatches())

  def setWatchesAction(self, action: Callable[[List[str]], None]) -> None:
    """Sets the function told the watches after they change."""
    self.__watches_action__ = action

  def _setTitle(self, text: str) -> None:
    """Shows how the program goes."""
    self.__panel_title__.setText(text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteEvent(self, record: Dict[str, Any]) -> None:
    """The agent told something: where the program stopped, that it
    goes on, the variables of a frame, or what a line gave."""
    event = record.get('event')
    if event == 'stopped':
      self._showStop(record)
    elif event == 'running':
      self.__panel_frames__.setRows([])
      self.__panel_variables__.setRows([])
      self._setTitle('Running %s' % self.__panel_title_text__)
      self._noteInputMode()
      self._tellStop(None, 0)
    elif event == 'frame':
      self.__frame_index__ = int(record.get('index', 0))
      self._showVariables(record.get('variables', ()),
                          record.get('watches', ()))

    elif event == 'value':
      self.__panel_output__.append('%s = %s\n' % (
          record.get('text', ''), record.get('value', '')), 'echo')

  def _noteOutput(self, text: str, kind: str) -> None:
    """Shows what the program wrote."""
    self.__panel_output__.append(text, kind)

  def _noteFinish(self, code: int, crashed: bool, seconds: float) -> None:
    """Shows how the program ended."""
    if crashed:
      line = '\nStopped after %.2f s\n' % seconds
    else:
      line = '\nFinished with exit code %d in %.2f s\n' % (code, seconds)
    self.__panel_output__.append(line, 'system')
    self._setTitle('Ran %s' % self.__panel_title_text__)
    self.__panel_frames__.setRows([])
    self.__panel_variables__.setRows([])
    self._noteInputMode()
    self._tellStop(None, 0)

  def _noteInputMode(self) -> None:
    """Says what the field at the bottom does now."""
    self.__panel_input__.setPlaceholderText(
        'Evaluate in the frame chosen; Return runs it' if self.isStopped()
        else 'Input to the program; Return sends it')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A panel with nothing debugged yet."""
    super().__init__(parent)
    session = DebugSession(self)
    session.setEventAction(self._noteEvent)
    session.setOutputAction(self._noteOutput)
    session.setFinishAction(self._noteFinish)
    strip = IconStrip()
    strip.addButton(IdeIcons.drawRerun, 'Debug again', self._again)
    strip.addButton(IdeIcons.drawResume, 'Resume  (F9)', self.resume)
    strip.addButton(IdeIcons.drawPause, 'Pause', self.pause)
    strip.addButton(IdeIcons.drawStepOver, 'Step Over  (F8)', self.stepOver)
    strip.addButton(IdeIcons.drawStepInto, 'Step Into  (F7)', self.stepInto)
    strip.addButton(IdeIcons.drawStepOut, 'Step Out  (Shift+F8)',
                    self.stepOut)
    strip.addButton(IdeIcons.drawStop, 'Stop  (Ctrl+F2)', self.stop)
    strip.addButton(IdeIcons.drawClear, 'Clear', self.clear)
    title = QLabel('Nothing debugged yet.')
    frames, variables = RowList(), RowList()
    frames.setEmptyText('No frames: the program is not stopped.')
    frames.setChooseAction(self._chooseFrame)
    frames.setSingleClick(True)
    variables.setEmptyText('No variables.')
    variables.setChooseAction(self._chooseVariable)
    output = OutputView()
    splitter = QSplitter(Qt.Orientation.Horizontal)
    for index, (widget, stretch) in enumerate(((frames, 2), (variables, 3),
                                               (output, 4))):
      splitter.addWidget(widget)
      splitter.setStretchFactor(index, stretch)
    field = SearchField()
    field.setFont(output.font())
    field.setKeyAction(Qt.Key.Key_Return, self.sendInput)
    field.setKeyAction(Qt.Key.Key_Enter, self.sendInput)
    field.setKeyAction(Qt.Key.Key_Return, self._watchInput, True)
    field.setKeyAction(Qt.Key.Key_Enter, self._watchInput, True)
    head = QHBoxLayout()
    head.setContentsMargins(4, 2, 4, 2)
    head.addWidget(strip)
    head.addWidget(title, 1)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(0, 0, 0, 0)
    rows.setSpacing(2)
    rows.addLayout(head)
    rows.addWidget(splitter, 1)
    rows.addWidget(field)
    self.__panel_session__, self.__panel_title__ = session, title
    self.__panel_frames__, self.__panel_variables__ = frames, variables
    self.__panel_output__, self.__panel_input__ = output, field
    self.__panel_watches__ = []
    self._noteInputMode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _tellStop(self, path: Optional[str], line: int) -> None:
    """Tells the window where the program stopped, or that it did
    not."""
    if self.__stop_action__ is not None:
      self.__stop_action__(path, line)

  def _showStop(self, record: Dict[str, Any]) -> None:
    """Shows where the program stopped: its frames, the variables of the
    innermost, and why."""
    frames = record.get('frames') or []
    rows = []
    for index, (function, path, line) in enumerate(frames):
      rows.append(Row(function, '%s:%d' % (os.path.basename(path), line),
                      ('F', 'cyan' if index else 'yellow'),
                      (index, path, line)))
    self.__panel_frames__.setRows(rows)
    self.__panel_frames__.setCurrentIndex(0, False)
    self.__frame_index__ = 0
    self._showVariables(record.get('variables', ()),
                        record.get('watches', ()))
    reason = self.REASONS.get(record.get('reason'), 'stopped')
    where = '' if not frames else ' in %s, line %d' % (
        os.path.basename(frames[0][1]), frames[0][2])
    self._setTitle('Stopped %s%s' % (reason, where))
    if record.get('text'):
      self.__panel_output__.append('%s\n' % record['text'], 'error')
    self._noteInputMode()
    if frames:
      self._tellStop(frames[0][1], frames[0][2])

  def _showVariables(self, variables: List[List[str]],
                     watches: List[List[str]] = ()) -> None:
    """Shows the watches of a frame, each what it gives, and its
    variables: each its name and value, and its type."""
    rows = [Row('%s = %s' % (text, value), 'watch', ('w', 'cyan'), (
        'watch', text)) for text, value in watches]
    rows.extend(Row('%s = %s' % (name, value), kind, ('v', 'yellow'), (
        'variable', name)) for name, kind, value in variables)
    self.__panel_variables__.setRows(rows)

  def _chooseVariable(self, row: Row) -> None:
    """A watch chosen is taken out, its text put in the field."""
    kind, text = row.getPayload()
    if kind != 'watch':
      return
    self.setWatches([one for one in self.getWatches() if one != text])
    self.__panel_input__.setText(text)
    self.__panel_input__.syncText()
    self.__panel_input__.setFocus()

  def addWatch(self, text: str) -> None:
    """Watches an expression, once."""
    text = text.strip()
    if text and text not in self.getWatches():
      self.setWatches(self.getWatches() + [text])

  def _watchInput(self) -> None:
    """Shift+Return in the field: its line is watched."""
    field = self.__panel_input__
    text = field.text()
    field.setText('')
    field.syncText()
    self.addWatch(text)

  def _chooseFrame(self, row: Row) -> None:
    """Shows the variables and the place of a frame chosen."""
    index, path, line = row.getPayload()
    if self.isStopped():
      self.__panel_session__.send({'do': 'frame', 'index': index})
    if self.__place_action__ is not None:
      self.__place_action__(path, line)

  def _again(self) -> None:
    """Debugs the program again."""
    if self.__again_action__ is not None:
      self.__again_action__()

  def _go(self, do: str) -> None:
    """Tells the program stopped how to go on."""
    if self.isStopped():
      self.__panel_session__.send({'do': do})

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

  def debug(self, program: str, arguments: List[str], folder: str,
            environment: Dict[str, str], breaks: Dict[str, List[int]],
            title: str, settings: Optional[Settings] = None) -> None:
    """
    Runs a program under the debugger, its title shown, what it writes
    shown under the runs before, stopping at the breakpoints as their
    settings say, the watches given it; see 'DebugSession.start'.

    Raises
    ------

    OSError
      The debugger cannot listen, or the program did not start.
    """
    self.__panel_title_text__ = title
    self._setTitle('Running %s' % title)
    shown = ' '.join([program] + list(arguments))
    self.__panel_output__.append('Debugging %s\n' % shown, 'system')
    self.__panel_session__.start(program, arguments, folder, environment,
                                 breaks, settings, self.getWatches())
    self._noteInputMode()

  def sendBreaks(self, path: str, lines: List[int],
                 settings: Optional[Dict[int, Dict[str, str]]] = None
                 ) -> None:
    """Tells the program running the breakpoints of a file, its lines
    from 1, with the condition and the message of those that have
    them."""
    self.__panel_session__.sendBreaks(path, lines, settings)

  def sendInput(self) -> None:
    """Evaluates the line typed in the frame chosen, while the program
    is stopped; else sends it to the program to read."""
    field = self.__panel_input__
    text = field.text()
    field.setText('')
    field.syncText()
    if not self.isRunning():
      self.__panel_output__.append('Nothing runs to read that.\n',
                                   'system')
      return
    if self.isStopped():
      if text.strip():
        self.__panel_session__.send({'do': 'evaluate', 'text': text,
                                     'index': self.__frame_index__})
      return
    self.__panel_output__.append(text + '\n', 'echo')
    self.__panel_session__.write(text + '\n')

  def resume(self) -> None:
    """Goes on to the next breakpoint."""
    self._go('continue')

  def pause(self) -> None:
    """Stops the program running at its next line."""
    if self.isRunning() and not self.isStopped():
      self.__panel_session__.send({'do': 'pause'})

  def stepOver(self) -> None:
    """Goes to the next line of the function stopped in."""
    self._go('next')

  def stepInto(self) -> None:
    """Goes to the next line, into a function called."""
    self._go('step')

  def stepOut(self) -> None:
    """Goes on until the function stopped in returns."""
    self._go('return')

  def stop(self) -> None:
    """Stops the program."""
    self.__panel_session__.stop()

  def clear(self) -> None:
    """Clears the output."""
    self.__panel_output__.clear()

  def applyStyle(self) -> None:
    """Takes the font of 'CodeStyle', as after a zoom."""
    self.__panel_output__.applyStyle()
    self.__panel_input__.setFont(CodeStyle.getFont())
