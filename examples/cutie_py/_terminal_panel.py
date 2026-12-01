"""TerminalPanel is the terminal of CutiePy: a shell of the user's, in the
folder open, its keys typed straight into it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QGuiApplication, QKeySequence, QTextCursor
from cutienator.QtWidgets import QPlainTextEdit

from ._code_style import CodeStyle
from ._terminal_screen import TerminalScreen
from ._terminal_session import TerminalSession

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, Optional

  from cutienator.QtCore import QTimerEvent
  from cutienator.QtGui import QKeyEvent
  from cutienator.QtWidgets import QWidget


class TerminalPanel(QPlainTextEdit):
  """
  A shell, see 'TerminalSession', shown as 'TerminalScreen' keeps what
  it writes. The keys go to the shell as a terminal sends them: the
  arrows, Home, End and Delete as their codes, so the shell edits the
  line and walks its history; Tab, so it completes; Ctrl and a letter
  as its control code, Ctrl+C interrupting, Ctrl+D ending the input,
  Ctrl+L clearing. Ctrl+Shift+C copies what is selected, as Ctrl+C does
  where something is, and Ctrl+V and Ctrl+Shift+V paste.

  The panel asks the shell what it wrote every 'TICK' milliseconds.
  When the shell ends, it says how, and Return starts a new one, by the
  function of starting, see 'setStartAction'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  TICK = 30
  KEYS = {
      'Key_Return': b'\r', 'Key_Enter': b'\r', 'Key_Backspace': b'\x7f',
      'Key_Tab': b'\t', 'Key_Escape': b'\x1b', 'Key_Left': b'\x1b[D',
      'Key_Right': b'\x1b[C', 'Key_Up': b'\x1b[A', 'Key_Down': b'\x1b[B',
      'Key_Home': b'\x1b[H', 'Key_End': b'\x1b[F',
      'Key_Delete': b'\x1b[3~',
  }

  #  Fallback Variables

  #  Private Variables
  __terminal_session__ = None
  __terminal_screen__ = None
  __shown_lines__ = 0
  __timer_id__ = None
  __start_action__ = None
  __ended_told__ = False
  #  The values of 'KEYS' by the numbers of their keys.
  __key_bytes__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSession(self) -> TerminalSession:
    """Gives the shell."""
    return self.__terminal_session__

  def getScreen(self) -> TerminalScreen:
    """Gives what the shell wrote."""
    return self.__terminal_screen__

  def isRunning(self) -> bool:
    """Tells whether the shell runs."""
    return self.__terminal_session__.isRunning()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setStartAction(self, action: Callable[[], None]) -> None:
    """Sets what starts a new shell, after one ended."""
    self.__start_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A terminal with no shell yet."""
    super().__init__(parent)
    self.setReadOnly(True)
    self.setUndoRedoEnabled(False)
    self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    self.setTextInteractionFlags(
        Qt.TextInteractionFlag.TextSelectableByMouse
        | Qt.TextInteractionFlag.TextSelectableByKeyboard)
    self.setFont(CodeStyle.getFont())
    self.__terminal_session__ = TerminalSession()
    self.__terminal_screen__ = TerminalScreen()
    self.__key_bytes__ = {getattr(Qt.Key, name).value: data
                          for name, data in self.KEYS.items()}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _render(self) -> None:
    """Shows the lines the shell wrote since the last time, and the line
    it is writing, the cursor where the shell's is."""
    screen = self.__terminal_screen__
    lines = screen.getLines()
    document = self.document()
    cursor = QTextCursor(document)
    if len(lines) < self.__shown_lines__ or (
        document.blockCount() != self.__shown_lines__ + 1):
      self.setPlainText(screen.getText())
    else:
      cursor.movePosition(QTextCursor.MoveOperation.End)
      cursor.movePosition(QTextCursor.MoveOperation.StartOfBlock,
                          QTextCursor.MoveMode.KeepAnchor)
      added = lines[self.__shown_lines__:]
      cursor.insertText('\n'.join(added + [screen.getCurrentLine()]))
    self.__shown_lines__ = len(lines)
    place = QTextCursor(document)
    place.movePosition(QTextCursor.MoveOperation.End)
    place.movePosition(QTextCursor.MoveOperation.StartOfBlock)
    column = min(screen.getCursorColumn(), len(screen.getCurrentLine()))
    place.movePosition(QTextCursor.MoveOperation.Right,
                       QTextCursor.MoveMode.MoveAnchor, column)
    self.setTextCursor(place)
    self.ensureCursorVisible()

  def poll(self) -> bool:
    """Shows what the shell wrote; tells whether it wrote anything. A
    shell that ended is told once."""
    data = self.__terminal_session__.read()
    if data:
      self.__terminal_screen__.feed(data)
    ended = not self.isRunning() and (
        self.__terminal_session__.getExitCode() is not None) and (
        not self.__ended_told__)
    if ended:
      self.__ended_told__ = True
      self.__terminal_screen__.feed((
          '\r\n[The shell ended with code %d; Return starts a new one.]'
          '\r\n' % self.__terminal_session__.getExitCode()).encode())
    if data or ended:
      self._render()
    return bool(data)

  def _send(self, data: bytes) -> None:
    """Gives the shell the bytes of a key, or starts a new shell on
    Return after one ended."""
    if not self.isRunning():
      if data == b'\r' and self.__start_action__ is not None:
        self.__start_action__()
      return
    self.__terminal_session__.write(data)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Gives the shell the key, see the class."""
    keys = event.modifiers() & ~Qt.KeyboardModifier.KeypadModifier
    control = Qt.KeyboardModifier.ControlModifier
    shift = Qt.KeyboardModifier.ShiftModifier
    copy = event.matches(QKeySequence.StandardKey.Copy)
    if keys == control | shift and event.key() == Qt.Key.Key_C.value or (
        copy and self.textCursor().hasSelection()):
      self.copy()
      return
    if event.matches(QKeySequence.StandardKey.Paste) or (
        keys == control | shift and event.key() == Qt.Key.Key_V.value):
      self.sendText(QGuiApplication.clipboard().text())
      return
    data = self.__key_bytes__.get(event.key())
    if data is not None:
      self._send(data)
      return
    text = event.text()
    if keys == control and Qt.Key.Key_A.value <= event.key() <= (
        Qt.Key.Key_Z.value):
      self._send(bytes([event.key() - Qt.Key.Key_A.value + 1]))
      return
    if text:
      self._send(text.encode('utf-8'))

  def focusNextPrevChild(self, forward: bool) -> bool:
    """Keeps Tab for the shell, which completes with it."""
    return False

  def timerEvent(self, event: QTimerEvent) -> None:
    """Asks the shell what it wrote."""
    self.poll()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, folder: str, environment: Dict[str, str]) -> None:
    """
    Starts a shell in a folder with an environment; one running is
    stopped first.

    Raises
    ------

    OSError
      The shell did not start.
    """
    self.__terminal_session__.start(folder, environment)
    self.__ended_told__ = False
    if self.__timer_id__ is None:
      self.__timer_id__ = self.startTimer(self.TICK)

  def sendText(self, text: str) -> None:
    """Gives the shell text, as if typed, a line break as Return."""
    self._send(text.replace('\r\n', '\n').replace('\n', '\r').encode(
        'utf-8'))

  def stop(self) -> None:
    """Ends the shell."""
    self.__terminal_session__.stop()
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None

  def clearScreen(self) -> None:
    """Clears what is shown."""
    self.__terminal_screen__.clear()
    self.__shown_lines__ = 0
    self.setPlainText('')

  def applyStyle(self) -> None:
    """Takes the font of 'CodeStyle', as after a zoom."""
    self.setFont(CodeStyle.getFont())
