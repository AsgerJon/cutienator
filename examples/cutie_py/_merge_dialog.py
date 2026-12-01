"""MergeDialog resolves the conflicts of a file a merge of git left: ours,
the result and theirs side by side."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel
from cutienator.QtWidgets import QPlainTextEdit, QSplitter, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Button
from ._code_style import CodeStyle
from ._three_way_merge import ThreeWayMerge

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple


class MergeDialog(QDialog):
  """
  The conflicts of one file: at the left the file as our branch has it,
  at the right as theirs has it, between them the result, see
  'ThreeWayMerge': every change one side alone made is in it already,
  and each conflict stands between git's markers until it is chosen.

  'Ours', 'Theirs' and 'Both' choose for the conflict current, and the
  next one becomes current; 'Previous' and 'Next' walk them. The result
  may be edited by hand too, but a choice writes the result again from
  the choices, so edits by hand come last. 'Apply' accepts, with
  'getResult' the text; the window writes it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __merge_chunks__ = None
  __merge_choices__ = None
  __conflict_places__ = None
  __current_conflict__ = 0
  __ours_view__ = None
  __result_view__ = None
  __theirs_view__ = None
  __merge_note__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getResult(self) -> str:
    """Gives the text of the result, as it is now."""
    return self.__result_view__.toPlainText()

  def getChoices(self) -> Dict[int, str]:
    """Gives what is chosen for each conflict, by its number."""
    return dict(self.__merge_choices__)

  def getConflictCount(self) -> int:
    """Gives how many conflicts there are."""
    return ThreeWayMerge.countConflicts(self.__merge_chunks__)

  def getOpenCount(self) -> int:
    """Gives how many conflicts are not chosen yet."""
    return self.getConflictCount() - len(self.__merge_choices__)

  def getCurrent(self) -> int:
    """Gives the number of the conflict current."""
    return self.__current_conflict__

  def getNote(self) -> str:
    """Gives what the dialog says of the conflicts."""
    return self.__merge_note__.text()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, title: str, base: str, ours: str, theirs: str,
               parent: Optional[QWidget] = None) -> None:
    """The dialog of a file, under a title, from its three versions."""
    super().__init__(parent)
    self.setWindowTitle('Resolve Conflicts')
    self.resize(1200, 700)
    self.__merge_chunks__ = ThreeWayMerge.merge(base, ours, theirs)
    self.__merge_choices__ = {}
    views = []
    for text, editable in ((ours, False), ('', True), (theirs, False)):
      view = QPlainTextEdit()
      view.setFont(CodeStyle.getFont())
      view.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
      view.setPlainText(text)
      view.setReadOnly(not editable)
      views.append(view)
    splitter = QSplitter(Qt.Orientation.Horizontal)
    for label, view in zip(('Ours', 'Result', 'Theirs'), views):
      holder = QWidget()
      column = QVBoxLayout(holder)
      column.setContentsMargins(0, 0, 0, 0)
      column.addWidget(QLabel(label))
      column.addWidget(view, 1)
      splitter.addWidget(holder)
    note = QLabel('')
    buttons = []
    row = QHBoxLayout()
    for text, action in (('« Ours', lambda: self.choose('ours')),
                         ('Both', lambda: self.choose('both')),
                         ('Theirs »', lambda: self.choose('theirs')),
                         ('Previous', lambda: self.step(-1)),
                         ('Next', lambda: self.step(1)),
                         ('Apply', self.accept), ('Cancel', self.reject)):
      button = Button(text)
      button.setAction(action)
      buttons.append(button)
      row.addWidget(button)
      if text == 'Next':
        row.addStretch(1)
    rows = QVBoxLayout(self)
    rows.addWidget(QLabel(title))
    rows.addWidget(splitter, 1)
    rows.addWidget(note)
    rows.addLayout(row)
    self.__ours_view__, self.__result_view__, self.__theirs_view__ = views
    self.__merge_note__ = note
    self.__dialog_buttons__ = buttons
    self._showResult()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showResult(self) -> None:
    """Writes the result from the choices, the conflict current
    selected, and says how many are left."""
    text, places = ThreeWayMerge.render(self.__merge_chunks__,
                                        self.__merge_choices__)
    self.__conflict_places__ = places
    self.__result_view__.setPlainText(text)
    count, left = self.getConflictCount(), self.getOpenCount()
    if not count:
      self.__merge_note__.setText('No conflicts: the changes of both '
                                  'sides are merged.')
    else:
      self.__merge_note__.setText(
          'Conflict %d of %d; %d not chosen yet.' % (
              self.__current_conflict__ + 1, count, left))
      self._select(self.__current_conflict__)

  def _select(self, number: int) -> None:
    """Selects the lines of a conflict in the result, and shows them."""
    places: List[Tuple[int, int]] = self.__conflict_places__
    if not 0 <= number < len(places):
      return
    start, end = places[number]
    document = self.__result_view__.document()
    cursor = QTextCursor(document)
    cursor.setPosition(document.findBlockByNumber(start).position())
    last = document.findBlockByNumber(max(start, end - 1))
    cursor.setPosition(last.position() + last.length() - 1,
                       QTextCursor.MoveMode.KeepAnchor)
    self.__result_view__.setTextCursor(cursor)
    self.__result_view__.ensureCursorVisible()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def choose(self, choice: str) -> None:
    """Chooses for the conflict current, 'ours', 'theirs' or 'both', and
    goes on to the next not chosen."""
    count = self.getConflictCount()
    if not count:
      return
    self.__merge_choices__[self.__current_conflict__] = choice
    for step in range(1, count + 1):
      number = (self.__current_conflict__ + step) % count
      if number not in self.__merge_choices__:
        self.__current_conflict__ = number
        break
    self._showResult()

  def step(self, steps: int) -> None:
    """Makes the conflict so many steps on, or back, current."""
    count = self.getConflictCount()
    if count:
      self.__current_conflict__ = (self.__current_conflict__ + steps) % (
          count)
      self._showResult()
