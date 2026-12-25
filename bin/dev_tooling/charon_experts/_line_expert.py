"""LineExpert breaks a line of Python into lines of at most 77 letters."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple


class LineExpert:
  """
  Breaks one line of Python, a call or 'name = call', into lines of at most
  77 letters: what stands in the largest brackets goes below, four spaces
  further in, on one line where it fits, else each part on its own, broken in
  the same way.

    LineExpert.breakLine('self.assertAnswer(one.f(...), QDate(...))', 4)

  A text too long for a line becomes several, which Python joins.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findGroups(text: str) -> List[Tuple[int, int]]:
    """Gives where each outermost pair of brackets opens and closes; those
    inside of texts are none."""
    out, depth, start, at = [], 0, 0, 0
    while at < len(text):
      letter = text[at]
      if letter in '\'"':
        at += 1
        while text[at] != letter:
          at += 2 if text[at] == '\\' else 1
      elif letter in '([{':
        if not depth:
          start = at
        depth += 1
      elif letter in ')]}':
        depth -= 1
        if not depth:
          out.append((start, at))
      at += 1
    return out

  @staticmethod
  def splitParts(text: str, mark: str = ',') -> List[str]:
    """Splits a text at each comma, or another mark, that stands in no
    brackets and in no text."""
    groups, out, begin, at = LineExpert._findGroups(text), [], 0, 0
    inside = {place: end for place, end in groups}
    while at < len(text):
      letter = text[at]
      if at in inside:
        at = inside[at]
      elif letter in '\'"':
        at += 1
        while text[at] != letter:
          at += 2 if text[at] == '\\' else 1
      elif text.startswith(mark, at):
        out.append(text[begin:at].strip())
        at += len(mark) - 1
        begin = at + 1
      at += 1
    last = text[begin:].strip()
    return [*out, last] if last else out

  @staticmethod
  def _breakText(text: str, room: int) -> List[str]:
    """Gives one text or row of bytes as several of at most 'room' letters
    each, quotes and all."""
    value, out = ast.literal_eval(text), []
    while value:
      size = min(len(value), room)
      while len('%r' % (value[:size],)) > room:
        size -= 1
      out.append('%r' % (value[:size],))
      value = value[size:]
    return out

  @staticmethod
  def _isText(text: str) -> bool:
    """Says whether something is one text or row of bytes, and no more."""
    try:
      return isinstance(ast.literal_eval(text), (str, bytes))
    except (SyntaxError, ValueError):
      return False

  @staticmethod
  def breakLine(text: str, indent: int, tail: str = '') -> List[str]:
    """
    Gives the lines of a line.

    Parameters
    ----------

    text : str
      The line, without what it is indented by.

    indent : int
      How many spaces stand before it.

    tail : str
      What follows it on its last line, as ',' or '))'.
    """
    room, space = 77 - indent, ' ' * indent
    if len(text) + len(tail) <= room:
      return ['%s%s%s' % (space, text, tail)]
    if LineExpert._isText(text):
      parts = LineExpert._breakText(text, room - len(tail))
      return [*('%s%s' % (space, part) for part in parts[:-1]),
              '%s%s%s' % (space, parts[-1], tail)]
    joined = LineExpert.splitParts(text, ' | ')
    if len(joined) > 1:
      return [*('%s%s |' % (space, part) for part in joined[:-1]),
              '%s%s%s' % (space, joined[-1], tail)]
    groups = LineExpert._findGroups(text)
    if not groups:
      head, dot, last = text.rpartition('.')
      if not dot or indent < 5:
        return ['%s%s%s' % (space, text, tail)]
      #  A long name of a member: brackets are open around it.
      return ['%s%s' % (space, head), '%s.%s%s' % (space, last, tail)]
    start, end = max(groups, key=lambda pair: pair[1] - pair[0])
    parts = LineExpert.splitParts(text[start + 1:end])
    if len(parts) == 1 and text[start + 1:end].rstrip().endswith(','):
      #  A tuple of one.
      parts[0] += ','
    if not parts:
      return ['%s%s%s' % (space, text, tail)]
    lines, close = ['%s%s' % (space, text[:start + 1])], text[end:] + tail
    below = ', '.join(parts)
    if indent + 4 + len(below) + len(close) <= 77:
      return [*lines, '%s    %s%s' % (space, below, close)]
    for part in parts[:-1]:
      lines.extend(LineExpert.breakLine(part, indent + 4, ','))
    lines.extend(LineExpert.breakLine(parts[-1], indent + 4, close))
    return lines
