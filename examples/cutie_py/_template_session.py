"""TemplateSession keeps the fields of a live template while the user
fills them in, Tab going from one to the next."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QTextCursor

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  from cutienator.QtGui import QTextDocument
  from cutienator.QtWidgets import QPlainTextEdit

  Span = Tuple[QTextCursor, QTextCursor]


class TemplateSession:
  """
  The fields of a template written into a document, see
  'LiveTemplates': each a name and the places it stands, and where the
  template ends. Each place is held by two cursors of the document, its
  start and its end, so it follows what is typed before it and in it:
  the start stays where it is when text is put at it, the end moves on.

  'leave' ends the session where the cursor is, the field current
  written into its other places. 'select' selects the first place of
  the field current in an editor; 'step' writes what that place holds
  into the other places of its field, then makes the next field, or the
  one before, current, or, past the last, puts the cursor at the end of
  the template and tells that the session is over.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __session_fields__ = None
  __session_end__ = None
  __current_field__ = 0

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getNames(self) -> List[str]:
    """Gives the names of the fields, in order."""
    return [name for name, _ in self.__session_fields__]

  def getCurrent(self) -> int:
    """Gives the number of the field current, from 0."""
    return self.__current_field__

  def readField(self, number: int) -> List[str]:
    """Gives what each place of a field holds."""
    document = self.__session_end__.document()
    texts = []
    for start, end in self.__session_fields__[number][1]:
      cursor = QTextCursor(document)
      cursor.setPosition(start.position())
      cursor.setPosition(end.position(), QTextCursor.MoveMode.KeepAnchor)
      texts.append(cursor.selectedText())
    return texts

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, document: QTextDocument,
               stops: List[Tuple[str, int, int]], end: int) -> None:
    """The session of the fields at places of a document, (name, start,
    end) each, in the order of the fields, and the end of the
    template."""
    fields: List[Tuple[str, List[Span]]] = []
    for name, first, last in stops:
      start = QTextCursor(document)
      start.setPosition(first)
      start.setKeepPositionOnInsert(True)
      stop = QTextCursor(document)
      stop.setPosition(last)
      if not fields or fields[-1][0] != name:
        fields.append((name, []))
      fields[-1][1].append((start, stop))
    finish = QTextCursor(document)
    finish.setPosition(end)
    self.__session_fields__ = fields
    self.__session_end__ = finish
    self.__current_field__ = 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isEmpty(self) -> bool:
    """Tells whether the template has no fields."""
    return not self.__session_fields__

  def select(self, editor: QPlainTextEdit) -> None:
    """Selects the first place of the field current in the editor."""
    start, end = self.__session_fields__[self.__current_field__][1][0]
    cursor = editor.textCursor()
    cursor.setPosition(start.position())
    cursor.setPosition(end.position(), QTextCursor.MoveMode.KeepAnchor)
    editor.setTextCursor(cursor)

  def _mirror(self) -> None:
    """Writes what the first place of the field current holds into its
    other places."""
    spans = self.__session_fields__[self.__current_field__][1]
    if len(spans) < 2:
      return
    text = self.readField(self.__current_field__)[0]
    document = self.__session_end__.document()
    for start, end in spans[1:]:
      cursor = QTextCursor(document)
      cursor.setPosition(start.position())
      cursor.setPosition(end.position(), QTextCursor.MoveMode.KeepAnchor)
      if cursor.selectedText() != text:
        cursor.insertText(text)

  def leave(self) -> None:
    """Writes the field current into its other places, the cursor
    left where it is, as Esc ends the session."""
    if self.__session_fields__:
      self._mirror()

  def finish(self, editor: QPlainTextEdit) -> None:
    """Writes the field current into its other places, and puts the
    cursor at the end of the template."""
    if self.__session_fields__:
      self._mirror()
    cursor = editor.textCursor()
    cursor.setPosition(self.__session_end__.position())
    editor.setTextCursor(cursor)

  def step(self, editor: QPlainTextEdit, steps: int) -> bool:
    """Goes on to the field so many steps on, or back, selecting it, and
    tells whether the session goes on: past the last field, the cursor
    is put at the end of the template, and it does not."""
    self._mirror()
    number = max(0, self.__current_field__ + steps)
    if number >= len(self.__session_fields__):
      self.finish(editor)
      return False
    self.__current_field__ = number
    self.select(editor)
    return True
