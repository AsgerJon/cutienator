"""TerminalScreen keeps what a shell wrote to the terminal of CutiePy, as
lines of text, from the bytes and the codes it sends."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import codecs
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List


class TerminalScreen:
  """
  The text a shell wrote, as a terminal of one line shows it: the lines
  done, and the line being written with the place of the cursor in it.

  It takes what a shell's editing of the line sends: a carriage return
  takes the cursor to the start of the line, a backspace one to the
  left, 'ESC [ n D' and 'ESC [ n C' n to the left and the right,
  'ESC [ K' erases to the end of the line, 'ESC [ 2 J' and form feed
  clear the screen, and a character written where the cursor is takes
  the place of the one there. Colors and the other codes, as those of
  a title, are dropped, and so is the bell. Programs that draw on the
  whole screen, as 'vim' and 'top', are beyond it.

  At most 'LIMIT' lines are kept, the oldest dropped first.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  LIMIT = 5000
  #  A code of the terminal: a CSI with its numbers and its letter, an
  #  OSC up to its end, or another escape of one letter.
  CODE = re.compile(r'\x1b\[([0-9;?]*)([@-~])|\x1b\][^\x07\x1b]*'
                    r'(?:\x07|\x1b\\)|\x1b[@-Z\\-_]')

  #  Fallback Variables

  #  Private Variables
  __screen_lines__ = None
  __current_line__ = None
  __cursor_column__ = 0
  __screen_rest__ = ''
  __screen_decoder__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getLines(self) -> List[str]:
    """Gives the lines done, the oldest first."""
    return list(self.__screen_lines__)

  def getCurrentLine(self) -> str:
    """Gives the line being written."""
    return ''.join(self.__current_line__)

  def getCursorColumn(self) -> int:
    """Gives the place of the cursor in the line being written."""
    return self.__cursor_column__

  def getText(self) -> str:
    """Gives every line, the one being written last."""
    return '\n'.join(self.__screen_lines__ + [self.getCurrentLine()])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """An empty screen."""
    self.__screen_lines__ = []
    self.__current_line__ = []
    self.__screen_decoder__ = codecs.getincrementaldecoder('utf-8')(
        'replace')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _put(self, character: str) -> None:
    """Writes a character where the cursor is, and moves it on."""
    line, column = self.__current_line__, self.__cursor_column__
    if column < len(line):
      line[column] = character
    else:
      line.extend(' ' * (column - len(line)))
      line.append(character)
    self.__cursor_column__ = column + 1

  def _newLine(self) -> None:
    """Ends the line being written."""
    self.__screen_lines__.append(self.getCurrentLine())
    if len(self.__screen_lines__) > self.LIMIT:
      del self.__screen_lines__[:len(self.__screen_lines__) - self.LIMIT]
    self.__current_line__ = []
    self.__cursor_column__ = 0

  def _doCode(self, numbers: str, letter: str) -> None:
    """Does what a code of the terminal says, where it is one this
    takes."""
    count = int(numbers) if numbers.isdigit() else 1
    if letter == 'D':
      self.__cursor_column__ = max(0, self.__cursor_column__ - count)
    elif letter == 'C':
      self.__cursor_column__ += count
    elif letter == 'G':
      self.__cursor_column__ = max(0, count - 1)
    elif letter == 'K' and numbers in ('', '0'):
      del self.__current_line__[self.__cursor_column__:]
    elif letter == 'K' and numbers == '2':
      self.__current_line__ = []
    elif letter == 'J' and numbers in ('2', '3'):
      self.clear()
    elif letter == 'P':
      del self.__current_line__[
          self.__cursor_column__:self.__cursor_column__ + count]
    elif letter == '@':
      for _ in range(count):
        self.__current_line__.insert(self.__cursor_column__, ' ')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def feed(self, data: bytes) -> None:
    """Takes what the shell wrote, a code cut at the end kept for the
    next."""
    text = self.__screen_rest__ + self.__screen_decoder__.decode(data)
    self.__screen_rest__ = ''
    last = text.rfind('\x1b')
    if last >= 0 and self.CODE.match(text, last) is None and (
        len(text) - last < 64):
      text, self.__screen_rest__ = text[:last], text[last:]
    place = 0
    for match in self.CODE.finditer(text):
      self._feedPlain(text[place:match.start()])
      if match.group(2) is not None:
        self._doCode(match.group(1), match.group(2))
      place = match.end()
    self._feedPlain(text[place:])

  def _feedPlain(self, text: str) -> None:
    """Takes text with no codes of the terminal in it."""
    for character in text:
      if character == '\n':
        self._newLine()
      elif character == '\r':
        self.__cursor_column__ = 0
      elif character == '\b':
        self.__cursor_column__ = max(0, self.__cursor_column__ - 1)
      elif character == '\t':
        for _ in range(8 - self.__cursor_column__ % 8):
          self._put(' ')
      elif character == '\x0c':
        self.clear()
      elif character >= ' ' and character != '\x7f':
        self._put(character)

  def clear(self) -> None:
    """Clears the screen: no lines, the cursor at the start."""
    self.__screen_lines__ = []
    self.__current_line__ = []
    self.__cursor_column__ = 0
