"""SelectionSteps gives the larger and larger parts of code a selection
grows to by Extend Selection."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from ._fold_ranges import FoldRanges

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  Span = Tuple[int, int]


class SelectionSteps:
  """
  Extend Selection grows the selection to the smallest part of the code
  that holds it and is larger than it: a name, a dotted name, what is
  inside quotes and then the quotes with it, what is inside brackets
  and then the brackets with it, the line without its indentation, the
  whole line, the lines of a block below its header, the block with its
  header, a 'def' or a 'class' with its decorators, each from the start
  of its first line, and so out to the whole text. Shrink Selection
  goes back the way it came; see 'CodeEditor'.

  The places are indices into the text, in characters. Strings and
  brackets are found by reading the text, comments passed over; the
  blocks by indentation, as 'FoldRanges' finds them, so a text that is
  not Python grows by brackets, lines and indentation too.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findStringsAndBrackets(text: str) -> List[Span]:
    """Gives the span of each string and each pair of brackets of a
    text, the quotes or brackets included, and of what is inside them;
    comments are passed over, and a bracket without its pair."""
    spans, opened = [], []
    pairs = {')': '(', ']': '[', '}': '{'}
    index, size = 0, len(text)
    while index < size:
      char = text[index]
      if char == '#':
        end = text.find('\n', index)
        index = size if end < 0 else end
        continue
      if char in '\'"':
        quote = text[index:index + 3]
        if quote not in ('"""', "'''"):
          quote = char
        close = index + len(quote)
        while close < size and not text.startswith(quote, close):
          if text[close] == '\\':
            close += 1
          elif text[close] == '\n' and len(quote) == 1:
            break
          close += 1
        end = close + len(quote) if text.startswith(quote, close) else (
            min(close, size))
        spans.append((index + len(quote), min(close, size)))
        spans.append((index, end))
        index = end
        continue
      if char in '([{':
        opened.append(index)
      elif char in pairs and opened and text[opened[-1]] == pairs[char]:
        first = opened.pop()
        spans.append((first + 1, index))
        spans.append((first, index + 1))
      index += 1
    return spans

  @staticmethod
  def findNames(text: str, start: int, end: int) -> List[Span]:
    """Gives the name and the dotted name, as 'self.count', that hold a
    selection within its line, if any."""
    lineStart = text.rfind('\n', 0, start) + 1
    lineEnd = text.find('\n', start)
    lineEnd = len(text) if lineEnd < 0 else lineEnd
    line = text[lineStart:lineEnd]
    spans = []
    for pattern in (r'\w+', r'\w+(?:\.\w+)+'):
      for found in re.finditer(pattern, line):
        first, last = lineStart + found.start(), lineStart + found.end()
        if first <= start and end <= last:
          spans.append((first, last))
    return spans

  @staticmethod
  def findLines(text: str, start: int, end: int, spans: List[Span]
                ) -> List[Span]:
    """Gives the lines that hold a selection, without the indentation of
    the first and with it, and every block of lines that holds them: the
    lines below a header and the header with them, a 'def' or a 'class'
    with the decorators above it; see 'FoldRanges'. The lines are whole
    statements, as Python reads them: they grow until no string or
    bracket of 'spans' is cut by them."""
    lines = text.split('\n')
    starts, place = [], 0
    for line in lines:
      starts.append(place)
      place += len(line) + 1

    def lineOf(index: int) -> int:
      low, high = 0, len(starts) - 1
      while low < high:
        middle = (low + high + 1) // 2
        if starts[middle] <= index:
          low = middle
        else:
          high = middle - 1
      return low

    def textStart(number: int) -> int:
      line = lines[number]
      return starts[number] + len(line) - len(line.lstrip())

    def lineEnd(number: int) -> int:
      return starts[number] + len(lines[number])

    def lastOf(number: int) -> int:
      own, last = FoldRanges.indentOf(lines[number]), number
      for following in range(number + 1, len(lines)):
        indent = FoldRanges.indentOf(lines[following])
        if indent is not None:
          if indent <= own:
            break
          last = following
      return last

    def withDecorators(number: int) -> int:
      if not re.match(r'\s*(async\s+def|def|class)\b', lines[number]):
        return number
      own = FoldRanges.indentOf(lines[number])
      while number > 0 and lines[number - 1].strip().startswith('@') and (
          FoldRanges.indentOf(lines[number - 1]) == own):
        number -= 1
      return number

    first, last = lineOf(start), lineOf(end)
    grown = True
    while grown:
      grown = False
      low, high = starts[first], lineEnd(last)
      for opened, closed in spans:
        if low <= opened < high < closed:
          last, grown = lineOf(closed - 1), True
        elif opened < low < closed <= high:
          first, grown = lineOf(opened), True
    found = [(textStart(first), lineEnd(last)),
             (starts[first], lineEnd(last))]
    if FoldRanges.indentOf(lines[first]) is not None and (
        lastOf(first) > first):
      top = withDecorators(first)
      found.append((starts[top], lineEnd(max(last, lastOf(first)))))
    indents = [FoldRanges.indentOf(lines[number])
               for number in range(first, last + 1)]
    known = [indent for indent in indents if indent is not None]
    want = known[0] if known else 0
    number = first - 1
    while number >= 0 and want > 0:
      indent = FoldRanges.indentOf(lines[number])
      if indent is not None and indent < want:
        bottom = max(last, lastOf(number))
        found.append((starts[number + 1], lineEnd(bottom)))
        found.append((starts[withDecorators(number)], lineEnd(bottom)))
        want = indent
      number -= 1
    return found

  @classmethod
  def findLarger(cls, text: str, start: int, end: int) -> Span:
    """Gives the smallest part of the code that holds a selection and is
    larger than it, or the selection itself when it holds the whole
    text."""
    spans = cls.findStringsAndBrackets(text)
    found = spans + cls.findNames(text, start, end)
    found += cls.findLines(text, start, end, spans)
    found.append((0, len(text)))
    size = end - start
    best = None
    for first, last in found:
      if first <= start and end <= last and last - first > size:
        if best is None or last - first < best[1] - best[0]:
          best = (first, last)
    return (start, end) if best is None else best

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
