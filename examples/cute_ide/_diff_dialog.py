"""DiffDialog shows a unified diff in Cute IDE."""
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel
from cutienator.QtWidgets import QPlainTextEdit, QVBoxLayout

from ..cute_kit import Button
from ._code_style import CodeStyle
from ._diff_highlighter import DiffHighlighter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtWidgets import QWidget


class DiffDialog(QDialog):
  """
  Shows a unified diff, as 'difflib.unified_diff' writes it, colored by
  'DiffHighlighter', under a line saying what is compared, as the file
  shown against git's last commit.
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
  __diff_title__ = None
  __diff_view__ = None
  __diff_highlighter__ = None
  #  Python holds the button, whose override dies with the cute object.
  __close_button__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDiffView(self) -> QPlainTextEdit:
    """Gives the view of the diff."""
    return self.__diff_view__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setTitle(self, text: str) -> None:
    """Sets the line saying what is compared."""
    self.__diff_title__.setText(text)

  def setDiff(self, text: str) -> None:
    """Sets the diff shown."""
    self.__diff_view__.setPlainText(text)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, empty until a diff is set."""
    super().__init__(parent)
    self.setWindowTitle('Diff')
    title = QLabel('')
    view = QPlainTextEdit()
    view.setReadOnly(True)
    view.setFont(CodeStyle.getFont())
    view.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    highlighter = DiffHighlighter(view.document())
    close = Button('Close')
    close.setAction(self.accept)
    close.setDefault(True)
    buttons = QHBoxLayout()
    buttons.addStretch(1)
    buttons.addWidget(close)
    rows = QVBoxLayout(self)
    rows.addWidget(title)
    rows.addWidget(view, 1)
    rows.addLayout(buttons)
    self.__diff_title__ = title
    self.__diff_view__ = view
    self.__diff_highlighter__ = highlighter
    self.__close_button__ = close
    self.resize(900, 600)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
