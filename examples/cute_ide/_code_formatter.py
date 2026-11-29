"""CodeFormatter reformats Python to the style of Cute IDE."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import keyword
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  from ._ide_settings import IdeSettings

  Row = List  # [text, kind, depth, opener, ends in a string]
  Frame = List  # [bracket, lambdas waiting, annotated, old and new column]


class CodeFormatter:
  """
  Reformats a text of Python to the style of an 'IdeSettings', from
  Python's own tokens, so what Python reads is never changed:

  - Each step of indentation becomes the style's; a line inside
    brackets keeps where it was against its statement, or against the
    bracket it lines up with, and a comment on a line of its own takes
    the indentation of the code it stands among.
  - Between tokens one space, or none: none inside brackets, before a
    comma, colon or closing bracket, around a dot, after a unary
    operator, around the '=' of a keyword argument and of a default
    without an annotation, around the colon of a slice, before the
    brackets of a call or a subscript; one around the other operators,
    and after a comma, as the style says; 'spacesBeforeComment' before
    a comment after code. Strings, f-strings included, and the text of
    comments are kept as written.
  - Blank lines: at least 'blankLinesTopLevel' around a class or
    function at the top of the file and 'blankLinesNested' around one
    inside, put before the comments right above it; no more than
    'keepBlankLines' in a row; none at the start or the end, which is
    one line break.
  - The spaces at the ends of lines are taken away, except inside a
    string.

  It does not wrap long lines. A text Python does not take is refused,
  and so is a result that Python would read differently, which would be
  a mistake of the formatter: 'reformat' compares the trees 'ast' makes
  of both.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _widthAt(lines: List[str], place: Tuple[int, int]) -> int:
    """Gives how wide the text before a place of the original text is,
    tabs at every eighth column, as Python reads them."""
    row, column = place
    return len(lines[row - 1][:column].expandtabs(8))

  @staticmethod
  def _isSoftStatement(tokens: List[tokenize.TokenInfo], index: int) -> bool:
    """Tells whether a soft keyword starting a line, 'match', 'case' or
    'type', begins a statement of its own, not a name."""
    if tokens[index].string == 'type':
      return tokens[index + 1].type == tokenize.NAME
    depth, last = 0, None
    for token in tokens[index + 1:]:
      if token.type == tokenize.NEWLINE:
        break
      if token.type in (tokenize.COMMENT, tokenize.NL):
        continue
      if token.string in CodeFormatter.OPENS:
        depth += 1
      elif token.string in CodeFormatter.CLOSES:
        depth -= 1
      last = (token.string, depth)
    return last == (':', 0)

  @staticmethod
  def stripTrailingSpaces(text: str) -> str:
    """Gives a text of Python without the spaces at the ends of its
    lines, except where a line ends inside a string; a text Python
    cannot read to its end loses them everywhere."""
    lines = text.split('\n')
    kept = set()
    try:
      for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type in CodeFormatter._getStringKinds() or (
            token.type == tokenize.STRING):
          kept.update(range(token.start[0], token.end[0]))
    except (tokenize.TokenError, IndentationError, SyntaxError):
      kept = set()
    return '\n'.join(line if number in kept else line.rstrip()
                     for number, line in enumerate(lines, 1))

  @staticmethod
  def _getStringKinds() -> Tuple[int, ...]:
    """Gives the kinds of the tokens inside an f-string or a t-string,
    on the versions of Python that have them."""
    names = ('FSTRING_START', 'FSTRING_MIDDLE', 'FSTRING_END',
             'TSTRING_START', 'TSTRING_MIDDLE', 'TSTRING_END')
    return tuple(getattr(tokenize, name) for name in names
                 if hasattr(tokenize, name))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  OPENS = ('(', '[', '{')
  CLOSES = (')', ']', '}')
  UNARY = ('-', '+', '~', '*', '**')
  SOFT_KEYWORDS = ('match', 'case', 'type')
  NAMES = ('True', 'False', 'None')
  #  The roles after which an operator that may be unary is unary.
  LEADING = (None, 'open', 'open-tight', 'comma', 'semicolon', 'slice',
             'colon', 'unary', 'binary', 'kwarg', 'keyword', 'decorator')

  #  Fallback Variables

  #  Private Variables
  __formatter_settings__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getSpaces(self) -> Tuple[Dict[str, Optional[str]], ...]:
    """Gives the space each role of a token wants before it, and after
    it: one, none, or None to keep what was written."""
    settings = self.__formatter_settings__
    operator = ' ' if settings.get('spacesAroundOperators') else None
    comma = ' ' if settings.get('spaceAfterComma') else None
    before = {
        'operand': ' ', 'keyword': ' ', 'open': ' ', 'open-tight': '',
        'close': '', 'comma': '', 'semicolon': '', 'slice': '', 'colon': '',
        'dot': '', 'unary': ' ', 'binary': operator, 'kwarg': '',
        'decorator': ''}
    after = {
        'operand': ' ', 'keyword': ' ', 'open': '', 'open-tight': '',
        'close': ' ', 'comma': comma, 'semicolon': ' ', 'slice': '',
        'colon': ' ', 'dot': '', 'unary': '', 'binary': operator,
        'kwarg': '', 'decorator': ''}
    return before, after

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

  def __init__(self, settings: IdeSettings) -> None:
    """A formatter to the style of settings."""
    self.__formatter_settings__ = settings

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findRole(self, token: tokenize.TokenInfo,
                previous: Optional[Tuple[str, tokenize.TokenInfo]],
                frame: Frame, soft: bool) -> str:
    """Gives the role of a token in its line, which decides the spaces
    around it."""
    kind, text = token.type, token.string
    role = None if previous is None else previous[0]
    if kind == tokenize.NAME:
      if soft or (keyword.iskeyword(text) and text not in self.NAMES):
        return 'keyword'
      return 'operand'
    if kind != tokenize.OP:
      return 'operand'
    if text in ('(', '['):
      return 'open-tight' if role in ('operand', 'close') else 'open'
    if text == '{':
      return 'open'
    if text in self.CLOSES:
      return 'close'
    if text == ',':
      return 'comma'
    if text == ';':
      return 'semicolon'
    if text == '.':
      return 'dot'
    if text == '...':
      return 'operand'
    if text == ':':
      if frame[1] > 0:
        return 'colon'
      return 'slice' if frame[0] == '[' else 'colon'
    if text == '@' and previous is None:
      return 'decorator'
    if text == '=':
      if frame[1] > 0 or (frame[0] == '(' and not frame[2]):
        return 'kwarg'
      return 'binary'
    if text in self.UNARY and role in self.LEADING:
      return 'unary'
    return 'binary'

  def _findGap(self, previous: Tuple[str, tokenize.TokenInfo], role: str,
               token: tokenize.TokenInfo, fromImport: bool) -> str:
    """Gives the space between the token before and a token on one
    line."""
    before, after = self._getSpaces()
    last = previous[1]
    written = '' if last.end == token.start else ' '
    if last.type == tokenize.NUMBER and token.string == '.':
      return written
    if fromImport:
      if token.string == 'import':
        return ' '
      dots = ('.', '...')
      if last.string == 'from' and token.string in dots:
        return ' '
      if last.string in dots:
        return ''
    first, second = after[previous[0]], before[role]
    if first == '' or second == '':
      return ''
    if first is None or second is None:
      return written
    return ' '

  def _findLead(self, lines: List[str], token: tokenize.TokenInfo,
                start: Tuple[int, str], frames: List[Frame]) -> str:
    """Gives the indentation of a line inside a statement: under the
    first thing after the bracket it lined up with, or as far from the
    statement as it was."""
    width = self._widthAt(lines, token.start)
    frame = frames[-1]
    if frame[0] and width == frame[3] + 1:
      return ' ' * (frame[4] + 1)
    oldWidth, indent = start
    return indent + ' ' * max(0, width - oldWidth)

  @staticmethod
  def _mergeString(tokens: List[tokenize.TokenInfo], index: int,
                   offsets: List[int], text: str
                   ) -> Tuple[tokenize.TokenInfo, int]:
    """Gives an f-string or a t-string as one token of its text as
    written, and the index of its last token."""
    kinds = CodeFormatter._getStringKinds()
    starts = {kinds[i] for i in range(0, len(kinds), 3)}
    ends = {kinds[i] for i in range(2, len(kinds), 3)}
    depth, last = 0, index
    for last in range(index, len(tokens)):
      if tokens[last].type in starts:
        depth += 1
      elif tokens[last].type in ends:
        depth -= 1
        if not depth:
          break
    first, end = tokens[index].start, tokens[last].end
    begin = offsets[first[0] - 1] + first[1]
    stop = offsets[end[0] - 1] + end[1]
    merged = tokenize.TokenInfo(tokenize.STRING, text[begin:stop], first,
                                end, tokens[index].line)
    return merged, last

  def _respace(self, text: str) -> List[Row]:
    """Gives the rows of a text with the indentation and the spaces of
    the style; see the class. Each row is its text, its kind, 'code' for
    the first row of a statement, 'cont' for any other row of one,
    'comment' or 'blank' for a row between statements, the depth and the
    opener of a statement, 'def' or 'decorator', and whether it ends in
    a string."""
    lines = text.split('\n')
    offsets = [0]
    for line in lines:
      offsets.append(offsets[-1] + len(line) + 1)
    tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    settings = self.__formatter_settings__
    unit = settings.getIndentUnit()
    comment = ' ' * settings.get('spacesBeforeComment')
    starts = set(self._getStringKinds()[0::3])
    rows, widths, stack, waiting = [], {0: ''}, [(0, '')], []
    current = previous = start = None
    frames = [['', 0, False, 0, 0]]
    fromImport = newRow = False
    index = 0
    while index < len(tokens):
      token = tokens[index]
      kind = token.type
      if kind == tokenize.ENCODING:
        index += 1
        continue
      if kind == tokenize.INDENT:
        indent = stack[-1][1] + unit
        width = len(token.string.expandtabs(8))
        stack.append((width, indent))
        widths[width] = indent
        index += 1
        continue
      if kind == tokenize.DEDENT:
        stack.pop()
        index += 1
        continue
      if kind == tokenize.ENDMARKER:
        break
      if kind == tokenize.NEWLINE:
        if current is not None:
          rows.append(current)
        current = previous = None
        newRow = False
        index += 1
        continue
      if kind == tokenize.NL:
        if previous is not None:
          rows.append(current or ['', 'cont', 0, '', False])
          newRow = True
        elif current is not None:
          rows.append(current)
        else:
          rows.append(['', 'blank', 0, '', False])
        current = None
        index += 1
        continue
      if kind == tokenize.COMMENT:
        said = token.string.rstrip()
        if previous is None and current is None:
          waiting.append((len(rows), self._widthAt(lines, token.start)))
          current = [said, 'comment', 0, '', False]
        elif newRow or current is None:
          current = [self._findLead(lines, token, start, frames) + said,
                     'cont', 0, '', False]
          newRow = False
        else:
          current[0] += comment + said
        index += 1
        continue
      if kind in starts:
        token, index = self._mergeString(tokens, index, offsets, text)
      if previous is None:
        for place, width in waiting:
          known = max(k for k in widths if k <= width)
          rows[place][0] = widths[known] + ' ' * (width - known) + (
              rows[place][0])
        waiting = []
        start = (self._widthAt(lines, token.start), stack[-1][1])
        frames = [['', 0, False, 0, 0]]
        fromImport = token.string == 'from'
        soft = token.string in self.SOFT_KEYWORDS and (
            self._isSoftStatement(tokens, index))
        opener = ''
        if token.string in ('def', 'class') or (
            token.string == 'async' and tokens[index + 1].string == 'def'):
          opener = 'def'
        elif token.string == '@':
          opener = 'decorator'
        role = self._findRole(token, None, frames[-1], soft)
        current = [stack[-1][1], 'code', len(stack) - 1, opener, False]
      else:
        role = self._findRole(token, previous, frames[-1], False)
        if newRow or token.start[0] > previous[1].end[0]:
          if not newRow:
            current[0] += ' \\'
            rows.append(current)
          current = [self._findLead(lines, token, start, frames), 'cont',
                     0, '', False]
          newRow = False
        else:
          current[0] += self._findGap(previous, role, token, fromImport)
      pieces = token.string.split('\n')
      current[0] += pieces[0]
      for piece in pieces[1:]:
        current[4] = True
        rows.append(current)
        current = [piece, 'cont', 0, '', False]
      self._follow(token, role, frames, lines, current)
      previous = (role, token)
      index += 1
    if current is not None:
      rows.append(current)
    for place, width in waiting:
      known = max(k for k in widths if k <= width)
      rows[place][0] = widths[known] + ' ' * (width - known) + rows[place][0]
    for row in rows:
      if not row[4]:
        row[0] = row[0].rstrip()
    return rows

  def _follow(self, token: tokenize.TokenInfo, role: str,
              frames: List[Frame], lines: List[str], current: Row) -> None:
    """Notes what a token opens or closes: brackets, the parameters of a
    lambda, an annotation."""
    text = token.string
    frame = frames[-1]
    if role in ('open', 'open-tight'):
      frames.append([text, 0, False, self._widthAt(lines, token.start),
                     len(current[0].expandtabs(8)) - 1])
    elif role == 'close':
      if len(frames) > 1:
        frames.pop()
    elif text == 'lambda':
      frame[1] += 1
    elif role == 'colon' and token.type == tokenize.OP:
      if frame[1] > 0:
        frame[1] -= 1
      else:
        frame[2] = True
    elif role == 'comma':
      frame[2] = False

  def _arrange(self, rows: List[Row]) -> List[str]:
    """Gives the lines of the rows with the blank lines of the style;
    see the class."""
    settings = self.__formatter_settings__
    top, nested = (settings.get('blankLinesTopLevel'),
                   settings.get('blankLinesNested'))
    keep = settings.get('keepBlankLines')
    lines, between, blocks = [], [], []
    depthBefore = openerBefore = None
    for row in rows:
      text, kind, depth, opener, _ = row
      if kind in ('blank', 'comment'):
        between.append(row)
        continue
      if kind == 'cont':
        lines.append(text)
        continue
      closed = False
      while blocks and blocks[-1] >= depth:
        blocks.pop()
        closed = True
      wanted = None
      if depthBefore is not None and depthBefore >= depth:
        if closed or (opener in ('def', 'decorator')
                      and openerBefore != 'decorator'):
          wanted = top if depth == 0 else nested
      self._putBetween(lines, between, wanted, keep, False)
      between = []
      lines.append(text)
      if opener == 'def':
        blocks.append(depth)
      depthBefore, openerBefore = depth, opener
    self._putBetween(lines, between, None, keep, True)
    return lines

  @staticmethod
  def _putBetween(lines: List[str], between: List[Row],
                  wanted: Optional[int], keep: int, last: bool) -> None:
    """Puts the rows between two statements: blank lines no more than
    'keep' in a row, and before the comments right above the statement
    after, at least as many as wanted; none at the start, nor at the
    end."""
    count = len(between)
    if not last:
      while count and between[count - 1][1] == 'comment':
        count -= 1
    above = between[count:]
    head = between[:count]
    run = 0
    while run < len(head) and head[len(head) - 1 - run][1] == 'blank':
      run += 1
    blanks = 0
    for row in head[:len(head) - run]:
      if row[1] == 'blank':
        blanks += 1
        continue
      if lines:
        lines.extend([''] * min(blanks, keep))
      blanks = 0
      lines.append(row[0])
    if last:
      return
    count = min(run, keep)
    if wanted is not None:
      count = max(count, wanted)
    if lines:
      lines.extend([''] * count)
    lines.extend(row[0] for row in above)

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

  def reformat(self, text: str) -> str:
    """
    Gives a text of Python reformatted to the style; see the class.

    Raises
    ------

    ValueError
      Python does not take the text as it is.
    RuntimeError
      The result would be read differently by Python, and is refused.
    """
    try:
      before = ast.dump(ast.parse(text))
    except (SyntaxError, ValueError) as refusal:
      raise ValueError('Python does not take the file as it is: %s' % (
          refusal,))
    lines = self._arrange(self._respace(text))
    result = '\n'.join(lines).rstrip('\n')
    result = result + '\n' if result else ''
    try:
      after = ast.dump(ast.parse(result))
    except (SyntaxError, ValueError) as refusal:
      raise RuntimeError('The reformat would break the file (%s); nothing '
                         'was changed.' % (refusal,))
    if after != before:
      raise RuntimeError('The reformat would change what the code does; '
                         'nothing was changed.')
    return result
