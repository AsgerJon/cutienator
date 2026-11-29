"""EditActions are the edits of lines an editor of Cute IDE makes by its
keys: comment, duplicate, move, indent, and the smart keys."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QPlainTextEdit

from ._python_lexer import PythonLexer
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple


class EditActions:
  """
  The edits an editor makes by its keys, each one step to undo. The
  lines an edit works on are those of the selection, or the line of the
  cursor; a selection ending at the start of a line leaves that line
  out. The unit of indentation is given by the editor, as four spaces.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findLines(editor: QPlainTextEdit) -> Tuple[int, int]:
    """Gives the numbers of the first and the last line an edit works
    on."""
    cursor = editor.textCursor()
    document = editor.document()
    first = document.findBlock(cursor.selectionStart())
    last = document.findBlock(cursor.selectionEnd())
    if cursor.hasSelection() and last.blockNumber() > first.blockNumber():
      if cursor.selectionEnd() == last.position():
        last = last.previous()
    return first.blockNumber(), last.blockNumber()

  @staticmethod
  def getLines(editor: QPlainTextEdit, first: int, last: int) -> List[str]:
    """Gives the texts of the lines from one to another."""
    lines = []
    block = editor.document().findBlockByNumber(first)
    while block.isValid() and block.blockNumber() <= last:
      lines.append(block.text())
      block = block.next()
    return lines

  @staticmethod
  def replaceLines(editor: QPlainTextEdit, first: int, last: int,
                   lines: List[str]) -> None:
    """Puts lines in the place of the lines from one to another, as one
    step to undo."""
    document = editor.document()
    start = document.findBlockByNumber(first)
    end = document.findBlockByNumber(last)
    cursor = QTextCursor(document)
    cursor.beginEditBlock()
    cursor.setPosition(start.position())
    cursor.setPosition(end.position() + end.length() - 1,
                       QTextCursor.MoveMode.KeepAnchor)
    cursor.insertText('\n'.join(lines))
    cursor.endEditBlock()

  @staticmethod
  def selectLines(editor: QPlainTextEdit, first: int, last: int) -> None:
    """Selects the lines from one to another."""
    document = editor.document()
    start = document.findBlockByNumber(first)
    end = document.findBlockByNumber(last)
    cursor = editor.textCursor()
    cursor.setPosition(start.position())
    cursor.setPosition(end.position() + end.length() - 1,
                       QTextCursor.MoveMode.KeepAnchor)
    editor.setTextCursor(cursor)

  @staticmethod
  def placeCursor(editor: QPlainTextEdit, line: int, column: int) -> None:
    """Puts the cursor at a column, in characters, of a line."""
    block = editor.document().findBlockByNumber(line)
    text = block.text()
    cursor = editor.textCursor()
    cursor.setPosition(block.position() + TextUnits.toUnits(
        text, min(column, len(text))))
    editor.setTextCursor(cursor)

  @staticmethod
  def getColumn(editor: QPlainTextEdit) -> Tuple[str, int]:
    """Gives the text of the line of the cursor and its column in
    characters."""
    cursor = editor.textCursor()
    text = cursor.block().text()
    return text, TextUnits.fromUnits(text, cursor.positionInBlock())

  @classmethod
  def toggleComment(cls, editor: QPlainTextEdit) -> None:
    """Comments the lines with '# ' at the indentation of the least
    indented, or takes the comment away when all are commented."""
    first, last = cls.findLines(editor)
    lines = cls.getLines(editor, first, last)
    code = [line for line in lines if line.strip()]
    if not code:
      return
    if all(line.lstrip().startswith('#') for line in code):
      changed = [re.sub(r'^(\s*)# ?', r'\1', line) for line in lines]
    else:
      depth = min(len(line) - len(line.lstrip()) for line in code)
      changed = [line[:depth] + '# ' + line[depth:] if line.strip()
                 else line for line in lines]
    single = first == last and not editor.textCursor().hasSelection()
    _, column = cls.getColumn(editor)
    cls.replaceLines(editor, first, last, changed)
    if single:
      count = editor.document().blockCount()
      cls.placeCursor(editor, min(first + 1, count - 1), column)
    else:
      cls.selectLines(editor, first, last)

  @classmethod
  def duplicate(cls, editor: QPlainTextEdit) -> None:
    """Puts a copy of the selection after it, or of the line under it."""
    cursor = editor.textCursor()
    if cursor.hasSelection():
      text = cursor.selectedText().replace(' ', '\n')
      end = cursor.selectionEnd()
      cursor.setPosition(end)
      cursor.insertText(text)
      cursor.setPosition(end)
      cursor.setPosition(end + len(text.encode('utf-16-le')) // 2,
                         QTextCursor.MoveMode.KeepAnchor)
      editor.setTextCursor(cursor)
      return
    first, last = cls.findLines(editor)
    _, column = cls.getColumn(editor)
    lines = cls.getLines(editor, first, last)
    cls.replaceLines(editor, first, last, lines + lines)
    cls.placeCursor(editor, last + 1, column)

  @classmethod
  def deleteLines(cls, editor: QPlainTextEdit) -> None:
    """Takes the lines out, and their ends of line."""
    first, last = cls.findLines(editor)
    document = editor.document()
    start = document.findBlockByNumber(first)
    end = document.findBlockByNumber(last)
    cursor = QTextCursor(document)
    if end.next().isValid():
      cursor.setPosition(start.position())
      cursor.setPosition(end.next().position(),
                         QTextCursor.MoveMode.KeepAnchor)
    elif first > 0:
      before = start.previous()
      cursor.setPosition(before.position() + before.length() - 1)
      cursor.setPosition(end.position() + end.length() - 1,
                         QTextCursor.MoveMode.KeepAnchor)
    else:
      cursor.setPosition(0)
      cursor.setPosition(end.position() + end.length() - 1,
                         QTextCursor.MoveMode.KeepAnchor)
    cursor.removeSelectedText()
    count = document.blockCount()
    cls.placeCursor(editor, min(first, count - 1), 0)

  @classmethod
  def moveLines(cls, editor: QPlainTextEdit, up: bool) -> None:
    """Moves the lines one line up or down, past the line there."""
    first, last = cls.findLines(editor)
    count = editor.document().blockCount()
    if (up and first == 0) or (not up and last >= count - 1):
      return
    selected = editor.textCursor().hasSelection()
    _, column = cls.getColumn(editor)
    lines = cls.getLines(editor, first, last)
    if up:
      neighbour = cls.getLines(editor, first - 1, first - 1)
      cls.replaceLines(editor, first - 1, last, lines + neighbour)
      first, last = first - 1, last - 1
    else:
      neighbour = cls.getLines(editor, last + 1, last + 1)
      cls.replaceLines(editor, first, last + 1, neighbour + lines)
      first, last = first + 1, last + 1
    if selected:
      cls.selectLines(editor, first, last)
    else:
      cls.placeCursor(editor, first, column)

  @classmethod
  def indentLines(cls, editor: QPlainTextEdit, unit: str) -> None:
    """Indents the lines one unit, blank lines left as they are."""
    first, last = cls.findLines(editor)
    lines = cls.getLines(editor, first, last)
    cls.replaceLines(editor, first, last, [
        unit + line if line.strip() else line for line in lines])
    cls.selectLines(editor, first, last)

  @classmethod
  def unindentLines(cls, editor: QPlainTextEdit, unit: str) -> None:
    """Takes up to one unit of indentation off the lines."""
    first, last = cls.findLines(editor)
    lines = cls.getLines(editor, first, last)
    changed = []
    for line in lines:
      if line.startswith('\t'):
        changed.append(line[1:])
        continue
      spaces = len(line) - len(line.lstrip(' '))
      changed.append(line[min(spaces, len(unit.expandtabs(8))):])
    selected = editor.textCursor().hasSelection()
    _, column = cls.getColumn(editor)
    cls.replaceLines(editor, first, last, changed)
    if selected:
      cls.selectLines(editor, first, last)
    else:
      cls.placeCursor(editor, first, max(0, column - (
          len(lines[0]) - len(changed[0]))))

  @staticmethod
  def insertIndent(editor: QPlainTextEdit, unit: str) -> None:
    """Puts spaces up to the next stop of indentation, or a tab when the
    unit is one."""
    if unit == '\t':
      editor.textCursor().insertText('\t')
      return
    _, column = EditActions.getColumn(editor)
    width = len(unit)
    editor.textCursor().insertText(' ' * (width - column % width))

  @classmethod
  def newline(cls, editor: QPlainTextEdit, unit: str, python: bool) -> None:
    """Begins a new line indented as the line before, one unit deeper
    after a ':' or an open bracket, one less after 'return', 'pass',
    'raise', 'break' or 'continue'. Between brackets the closing one
    goes to a line of its own."""
    text, column = cls.getColumn(editor)
    before, after = text[:column], text[column:]
    indent = re.match(r'[ \t]*', before if not before.strip()
                      else text).group()
    code = cls._stripComment(before, python).rstrip()
    cursor = editor.textCursor()
    cursor.beginEditBlock()
    if cursor.hasSelection():
      cursor.removeSelectedText()
    spaces = len(after) - len(after.lstrip(' \t'))
    if spaces:
      cursor.movePosition(QTextCursor.MoveOperation.Right,
                          QTextCursor.MoveMode.KeepAnchor, spaces)
      cursor.removeSelectedText()
    opened = code[-1:] in ('(', '[', '{')
    deeper = opened or (python and code.endswith(':'))
    closing = after.lstrip()[:1]
    if opened and closing == {'(': ')', '[': ']', '{': '}'}[code[-1]]:
      cursor.insertText('\n' + indent + unit)
      held = cursor.position()
      cursor.insertText('\n' + indent)
      cursor.setPosition(held)
    elif deeper:
      cursor.insertText('\n' + indent + unit)
    elif python and re.match(r'\s*(return|pass|raise|break|continue)\b',
                             text):
      cursor.insertText('\n' + cls._dedent(indent, unit))
    else:
      cursor.insertText('\n' + indent)
    cursor.endEditBlock()
    editor.setTextCursor(cursor)

  @staticmethod
  def _dedent(indent: str, unit: str) -> str:
    """Gives an indentation one unit less."""
    if indent.endswith(unit):
      return indent[:-len(unit)]
    return indent[:-1] if indent.endswith('\t') else indent

  @staticmethod
  def _stripComment(text: str, python: bool) -> str:
    """Gives a line of Python without its comment."""
    if not python or '#' not in text:
      return text
    for start, _, kind in PythonLexer.lex(text)[0]:
      if kind == 'comment':
        return text[:start]
    return text

  @classmethod
  def backspace(cls, editor: QPlainTextEdit, unit: str) -> bool:
    """Takes back a whole unit of indentation, or both brackets of an
    empty pair, and tells whether it did; otherwise the key does what it
    does."""
    cursor = editor.textCursor()
    if cursor.hasSelection():
      return False
    text, column = cls.getColumn(editor)
    before = text[:column]
    if before and not before.strip(' ') and unit != '\t':
      count = len(before) % len(unit) or len(unit)
      cursor.movePosition(QTextCursor.MoveOperation.Left,
                          QTextCursor.MoveMode.KeepAnchor, count)
      cursor.removeSelectedText()
      return True
    pair = text[column - 1:column + 1] if column else ''
    if pair in ('()', '[]', '{}', '""', "''"):
      cursor.movePosition(QTextCursor.MoveOperation.Left)
      cursor.movePosition(QTextCursor.MoveOperation.Right,
                          QTextCursor.MoveMode.KeepAnchor, 2)
      cursor.removeSelectedText()
      return True
    return False

  @classmethod
  def smartHome(cls, editor: QPlainTextEdit, keep: bool) -> None:
    """Goes to the first character of the line that is not a space, or,
    from there, to the start of the line."""
    text, column = cls.getColumn(editor)
    first = len(text) - len(text.lstrip())
    target = 0 if column == first else first
    cursor = editor.textCursor()
    mode = QTextCursor.MoveMode.KeepAnchor if keep else (
        QTextCursor.MoveMode.MoveAnchor)
    cursor.setPosition(cursor.block().position() + TextUnits.toUnits(
        text, target), mode)
    editor.setTextCursor(cursor)

  @classmethod
  def typePair(cls, editor: QPlainTextEdit, character: str) -> bool:
    """Types a bracket or a quote with its partner, around a selection
    or before a space or a closing bracket; steps over a closing one
    already there; and tells whether it did any of it."""
    closers = {'(': ')', '[': ']', '{': '}', '"': '"', "'": "'"}
    if character not in closers and character not in ')]}':
      return False
    cursor = editor.textCursor()
    text, column = cls.getColumn(editor)
    following = text[column:column + 1]
    previous = text[column - 1:column] if column else ''
    if not cursor.hasSelection() and following == character and (
        character in ')]}"\''):
      cursor.movePosition(QTextCursor.MoveOperation.Right)
      editor.setTextCursor(cursor)
      return True
    if character in ')]}':
      return False
    if cursor.hasSelection():
      chosen = cursor.selectedText().replace(' ', '\n')
      cursor.insertText(character + chosen + closers[character])
      editor.setTextCursor(cursor)
      return True
    if following and not following.isspace() and following not in ')]}:,;':
      return False
    if character in '"\'':
      prefix = re.search(r'\w*$', text[:column]).group()
      if previous in '"\'' and previous != '':
        return False
      if prefix and prefix.lower() not in ('r', 'b', 'f', 'u', 'rb',
                                           'br', 'fr', 'rf'):
        return False
    cursor.insertText(character + closers[character])
    cursor.movePosition(QTextCursor.MoveOperation.Left)
    editor.setTextCursor(cursor)
    return True

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
