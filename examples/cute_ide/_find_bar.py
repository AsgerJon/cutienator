"""FindBar finds in the file shown in Cute IDE, and replaces."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ..cute_kit import Button, CheckBox, SearchField
from ._text_search import TextSearch
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from ._code_editor import CodeEditor


class FindBar(QWidget):
  """
  The bar over the editor that finds in the file shown, Ctrl+F, and
  replaces, Ctrl+R: a field of what to find, the boxes Match Case,
  Words and Regex, how many places are found and which is chosen, and
  in the second row the field of the replacement. The editor draws the
  places found; Return and F3 go to the next, Shift with them to the
  one before, Escape closes the bar.

  The places are found again when what is looked for changes, and when
  the text of the editor changes: the window calls 'refresh' on its
  timer, and the bar compares the revision of the document with the one
  it searched.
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
  __bar_source__ = None
  __find_field__ = None
  __replace_field__ = None
  __replace_row__ = None
  __case_box__ = None
  __words_box__ = None
  __regex_box__ = None
  __count_label__ = None
  __bar_spans__ = None
  __bar_chars__ = None
  __bar_current__ = -1
  __searched_key__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEditor(self) -> Optional[CodeEditor]:
    """Gives the editor shown, or None."""
    return None if self.__bar_source__ is None else self.__bar_source__()

  def getSearch(self) -> TextSearch:
    """Gives what is looked for."""
    return TextSearch(self.__find_field__.text(),
                      self.__case_box__.isChecked(),
                      self.__words_box__.isChecked(),
                      self.__regex_box__.isChecked())

  def getFindField(self) -> SearchField:
    """Gives the field of what to find."""
    return self.__find_field__

  def getReplaceField(self) -> SearchField:
    """Gives the field of the replacement."""
    return self.__replace_field__

  def getCount(self) -> Tuple[int, int]:
    """Gives the index of the place chosen, from 1, and how many."""
    return self.__bar_current__ + 1, len(self.__bar_spans__ or ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setEditorSource(self, source: Callable[[], Optional[CodeEditor]]
                      ) -> None:
    """Sets the function that gives the editor shown."""
    self.__bar_source__ = source

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The bar, hidden until opened."""
    super().__init__(parent)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(8, 4, 8, 4)
    rows.setSpacing(4)
    top, bottom = QHBoxLayout(), QHBoxLayout()
    find, replace = SearchField(), SearchField()
    find.setPlaceholderText('Find')
    replace.setPlaceholderText('Replace with')
    find.setChangeAction(lambda text: self._findTyped())
    Key = Qt.Key
    for key in (Key.Key_Return, Key.Key_Enter, Key.Key_Down):
      find.setKeyAction(key, self.findNext)
    for key in (Key.Key_Return, Key.Key_Enter):
      find.setKeyAction(key, self.findPrevious, shift=True)
      replace.setKeyAction(key, self.replaceOne)
    find.setKeyAction(Key.Key_Up, self.findPrevious)
    find.setKeyAction(Key.Key_Escape, self.closeBar)
    replace.setKeyAction(Key.Key_Escape, self.closeBar)
    boxes = []
    for text in ('Match Case', 'Words', 'Regex'):
      box = CheckBox(text)
      box.setFocusPolicy(Qt.FocusPolicy.NoFocus)
      box.setAction(lambda checked: self.refresh(True))
      boxes.append(box)
    label = QLabel()
    label.setMinimumWidth(110)
    top.addWidget(find, 1)
    for box in boxes:
      top.addWidget(box)
    top.addWidget(label)
    for text, tip, action in (('↑', 'Previous  (Shift+F3)',
                               self.findPrevious),
                              ('↓', 'Next  (F3)', self.findNext),
                              ('×', 'Close  (Escape)', self.closeBar)):
      top.addWidget(self._makeButton(text, tip, action))
    bottom.addWidget(replace, 1)
    bottom.addWidget(self._makeButton('Replace', 'Replace this one',
                                      self.replaceOne))
    bottom.addWidget(self._makeButton('Replace All', 'Replace every one',
                                      self.replaceAll))
    holder = QWidget()
    holder.setLayout(bottom)
    bottom.setContentsMargins(0, 0, 0, 0)
    rows.addLayout(top)
    rows.addWidget(holder)
    self.__find_field__, self.__replace_field__ = find, replace
    self.__case_box__, self.__words_box__, self.__regex_box__ = boxes
    self.__count_label__, self.__replace_row__ = label, holder
    self.hide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _makeButton(self, text: str, tip: str,
                  action: Callable[[], None]) -> Button:
    """Gives a small button of a text, a tip and an action."""
    button = Button(text)
    button.setToolTip(tip)
    button.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    button.setAction(action)
    if len(text) == 1:
      button.setFixedWidth(28)
    return button

  def _say(self, text: str, bad: bool = False) -> None:
    """Shows a text where the count is, red when something is wrong."""
    label = self.__count_label__
    label.setText(text)
    label.setStyleSheet('color: #ee6262;' if bad else '')

  @staticmethod
  def _toUnits(text: str, spans: List[Tuple[int, int]]
               ) -> List[Tuple[int, int]]:
    """Gives places in a text, in characters, in Qt's units."""
    if not TextUnits.isWide(text):
      return list(spans)
    found = []
    for start, end in spans:
      found.append((TextUnits.toUnits(text, start),
                    TextUnits.toUnits(text, end)))
    return found

  def _findTyped(self) -> None:
    """Finds what is typed, and selects the first place found from the
    cursor, as the search goes on with each letter."""
    editor = self.getEditor()
    if editor is not None:
      cursor = editor.textCursor()
      cursor.setPosition(cursor.selectionStart())
      editor.setTextCursor(cursor)
    self.refresh(True)
    if self.__bar_spans__:
      self._choose(self.__bar_current__)

  def _choose(self, index: int) -> None:
    """Chooses a place found and selects it in the editor."""
    editor, spans = self.getEditor(), self.__bar_spans__
    if editor is None or not spans:
      return
    index %= len(spans)
    self.__bar_current__ = index
    start, end = spans[index]
    cursor = editor.textCursor()
    cursor.setPosition(start)
    cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
    block = cursor.block()
    editor.ensureShown(block)
    editor.setTextCursor(cursor)
    editor.centerCursor()
    editor.setMatches(spans, index)
    self._say('%d of %d' % (index + 1, len(spans)))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def openBar(self, replace: bool) -> None:
    """Shows the bar, with the replacement or without, what is selected
    in the editor taken to find."""
    self.show()
    self.__replace_row__.setVisible(replace)
    editor = self.getEditor()
    if editor is not None:
      chosen = editor.getSelectedText()
      if chosen and '\n' not in chosen:
        self.__find_field__.changeText(chosen)
    self.__find_field__.setFocus()
    self.__find_field__.selectAll()
    self.refresh(True)
    if self.__bar_spans__:
      self._choose(self.__bar_current__)

  def closeBar(self) -> None:
    """Hides the bar and the places found, and gives the editor the
    keys."""
    self.hide()
    editor = self.getEditor()
    if editor is not None:
      editor.setMatches([], -1)
      editor.setFocus()
    self.__searched_key__ = None

  def refresh(self, force: bool = False) -> None:
    """Finds the places again when what is looked for or the text
    changed."""
    if not self.isVisible():
      return
    editor = self.getEditor()
    if editor is None:
      self._say('')
      return
    search = self.getSearch()
    key = (id(editor), editor.document().revision(), search)
    if key == self.__searched_key__ and not force:
      return
    self.__searched_key__ = key
    text = editor.toPlainText()
    try:
      chars = search.findAll(text)
    except re.error as refusal:
      self.__bar_spans__, self.__bar_current__ = [], -1
      editor.setMatches([], -1)
      self._say('Bad regex: %s' % refusal, True)
      return
    spans = self._toUnits(text, chars)
    self.__bar_spans__, self.__bar_chars__ = spans, chars
    if not spans:
      self.__bar_current__ = -1
      editor.setMatches([], -1)
      self._say('No matches' if not search.isEmpty() else '',
                not search.isEmpty())
      return
    position = editor.textCursor().selectionStart()
    current = next((i for i, (start, _) in enumerate(spans)
                    if start >= position), 0)
    self.__bar_current__ = current
    editor.setMatches(spans, current)
    self._say('%d of %d' % (current + 1, len(spans)))

  def findNext(self) -> None:
    """Goes to the next place found."""
    self.refresh()
    if self.__bar_spans__:
      cursor = self.getEditor().textCursor()
      current = self.__bar_current__
      start, end = self.__bar_spans__[current]
      if cursor.selectionStart() == start and cursor.selectionEnd() == end:
        current += 1
      self._choose(current)

  def findPrevious(self) -> None:
    """Goes to the place found before."""
    self.refresh()
    if self.__bar_spans__:
      self._choose(self.__bar_current__ - 1)

  def replaceOne(self) -> None:
    """Replaces the place chosen, when it is selected, and goes to the
    next."""
    self.refresh()
    editor, spans = self.getEditor(), self.__bar_spans__
    if editor is None or not spans:
      return
    current = self.__bar_current__
    start, end = spans[current]
    cursor = editor.textCursor()
    if (cursor.selectionStart(), cursor.selectionEnd()) != (start, end):
      self._choose(current)
      return
    search = self.getSearch()
    text = editor.toPlainText()
    match = search.getPattern().match(text, self.__bar_chars__[current][0])
    cursor.insertText(search.expand(match, self.__replace_field__.text()))
    editor.setTextCursor(cursor)
    self.refresh(True)
    if self.__bar_spans__:
      self._choose(self.__bar_current__)

  def replaceAll(self) -> None:
    """Replaces every place found, as one step to undo."""
    self.refresh()
    editor, spans = self.getEditor(), self.__bar_spans__
    if editor is None or not spans:
      return
    search = self.getSearch()
    text = editor.toPlainText()
    replacement = self.__replace_field__.text()
    cursor = QTextCursor(editor.document())
    cursor.beginEditBlock()
    pattern = search.getPattern()
    for (start, end), (first, _) in reversed(list(zip(
        spans, self.__bar_chars__))):
      match = pattern.match(text, first)
      cursor.setPosition(start)
      cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
      cursor.insertText(search.expand(match, replacement))
    cursor.endEditBlock()
    count = len(spans)
    self.refresh(True)
    self._say('Replaced %d' % count)
