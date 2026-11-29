"""LocalHistoryDialog shows the versions of a file kept by Cute IDE."""
from __future__ import annotations

import difflib
import os
import time
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel
from cutienator.QtWidgets import QPlainTextEdit, QSplitter, QVBoxLayout

from ..cute_kit import Button, Row, RowList
from ._code_style import CodeStyle
from ._diff_highlighter import DiffHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtWidgets import QWidget

  from ._code_editor import CodeEditor
  from ._local_history import LocalHistory


class LocalHistoryDialog(QDialog):
  """
  Shows the versions 'LocalHistory' kept of the file of an editor, the
  newest first, each by the time it was kept and why, and beside them
  what differs between the chosen version and the text of the editor
  now, as a unified diff: what the version has and the editor not is
  red, what the editor has and the version not is green.

  'Put Back' closes the dialog accepted, with the version chosen; see
  'getChosenStamp'. Putting it back is the window's business.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def showStamp(stamp: int) -> str:
    """Gives a time kept, in nanoseconds since 1970, as the local date
    and time, as '2026-11-29 19:40:12'."""
    return time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(stamp / 1e9))

  @staticmethod
  def writeDiff(version: str, now: str, stamp: int) -> str:
    """Gives what differs between a version and the text now, as a
    unified diff with three lines around each change; '' where they are
    the same."""
    lines = difflib.unified_diff(
        version.splitlines(True), now.splitlines(True),
        'kept %s' % LocalHistoryDialog.showStamp(stamp), 'in the editor')
    out = []
    for line in lines:
      out.append(line if line.endswith('\n') else line + '\n')
    return ''.join(out)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __dialog_history__ = None
  __dialog_editor__ = None
  __dialog_title__ = None
  __version_list__ = None
  __diff_view__ = None
  __diff_highlighter__ = None
  __chosen_stamp__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __put_back__ = None
  __close_button__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHistory(self) -> LocalHistory:
    """
    Gives the history the versions are read from.

    Raises
    ------

    MissingVariable
      'setHistory' has not been called.
    """
    if self.__dialog_history__ is None:
      raise MissingVariable(self, '__dialog_history__', object)
    return self.__dialog_history__

  def getEditor(self) -> CodeEditor:
    """
    Gives the editor whose file the versions are of.

    Raises
    ------

    MissingVariable
      'setEditor' has not been called.
    """
    if self.__dialog_editor__ is None:
      raise MissingVariable(self, '__dialog_editor__', object)
    return self.__dialog_editor__

  def getVersionList(self) -> RowList:
    """Gives the list of the versions, a row for each."""
    return self.__version_list__

  def getDiffView(self) -> QPlainTextEdit:
    """Gives the view of what differs."""
    return self.__diff_view__

  def getChosenStamp(self) -> Optional[int]:
    """Gives the time of the version 'Put Back' chose, or None while
    none is chosen."""
    return self.__chosen_stamp__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setHistory(self, history: LocalHistory) -> None:
    """Sets the history the versions are read from."""
    self.__dialog_history__ = history

  def setEditor(self, editor: CodeEditor) -> None:
    """Sets the editor whose file the versions are of, and lists them."""
    self.__dialog_editor__ = editor
    self.refresh()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showVersion(self, row: Row) -> None:
    """The list made a version current: what differs is shown."""
    editor = self.getEditor()
    stamp = row.getPayload()
    version = self.getHistory().readVersion(editor.getPath(), stamp)
    diff = self.writeDiff(version, editor.toPlainText(), stamp)
    if not diff:
      diff = 'The version is the text in the editor now.\n'
    self.__diff_view__.setPlainText(diff)

  def _putBack(self) -> None:
    """'Put Back' was clicked: the version current is chosen."""
    row = self.__version_list__.getCurrent()
    if row is None:
      return
    self.__chosen_stamp__ = row.getPayload()
    self.accept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, with no versions until an editor is set."""
    super().__init__(parent)
    self.setWindowTitle('Local History')
    title = QLabel('No file.')
    versions = RowList()
    versions.setEmptyText('No version of this file is kept yet.')
    versions.setCurrentAction(self._showVersion)
    versions.setChooseAction(lambda row: self._putBack())
    view = QPlainTextEdit()
    view.setReadOnly(True)
    view.setFont(CodeStyle.getFont())
    view.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    highlighter = DiffHighlighter(view.document())
    splitter = QSplitter(Qt.Orientation.Horizontal)
    splitter.addWidget(versions)
    splitter.addWidget(view)
    splitter.setSizes([300, 700])
    putBack, close = Button('Put Back'), Button('Close')
    putBack.setAction(self._putBack)
    close.setAction(self.reject)
    buttons = QHBoxLayout()
    buttons.addStretch(1)
    buttons.addWidget(putBack)
    buttons.addWidget(close)
    rows = QVBoxLayout(self)
    rows.addWidget(title)
    rows.addWidget(splitter, 1)
    rows.addLayout(buttons)
    self.__dialog_title__ = title
    self.__version_list__ = versions
    self.__diff_view__ = view
    self.__diff_highlighter__ = highlighter
    self.__put_back__, self.__close_button__ = putBack, close
    self.resize(1000, 600)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def refresh(self) -> None:
    """Lists the versions of the file of the editor again, the newest
    current."""
    editor = self.getEditor()
    path = editor.getPath()
    versions = []
    if path is not None:
      versions = self.getHistory().getVersions(path)
    self.__dialog_title__.setText('Versions of %s: %d kept' % (
        os.path.basename(path) if path else editor.getTitle(),
        len(versions)))
    rows = [
        Row(self.showStamp(stamp), self.getHistory().describe(why),
            payload=stamp)
        for stamp, why in versions]
    self.__version_list__.setRows(rows)
    if rows:
      self.__version_list__.setCurrentIndex(0)
    else:
      self.__diff_view__.setPlainText('')
