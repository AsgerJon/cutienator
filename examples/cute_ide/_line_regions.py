"""LineRegions tells the kind of each line of a file of Python, for the
background the color scheme gives the kind."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import io
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List


class LineRegions:
  """
  The kind of each line of a file of Python, read off Python's own
  tokens: 'class', the lines of a class statement from 'class' to its
  colon; 'def', those of a function's, 'async def' too; 'decorator';
  'docstring', the lines of a string standing alone as the first
  statement of the module, a class or a function; 'comment', a line
  that is a comment and nothing else; 'import'; and 'code' for every
  other line, a blank one too. The color scheme gives each kind a
  background, as 'class background'; see 'ColorScheme.REGIONS'.

  'findKinds' raises what 'tokenize' raises for a text Python cannot
  read, as one with a bracket not yet closed; the editor then keeps the
  kinds it had.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findKinds(text: str) -> List[str]:
    """
    Gives the kind of each line of a text, the first line first.

    Raises
    ------

    tokenize.TokenError
      The text ends inside a bracket or a string.
    SyntaxError
      The indentation of the text does not fit, as IndentationError.
    """
    count = text.count('\n') + 1
    kinds = ['code'] * count
    ignored = (tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING,
               tokenize.ENDMARKER, tokenize.NL)
    statement, previous = [], None
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
      if token.type == tokenize.COMMENT:
        if not token.line[:token.start[1]].strip():
          kinds[token.start[0] - 1] = 'comment'
        continue
      if token.type in ignored:
        continue
      if token.type != tokenize.NEWLINE:
        statement.append(token)
        continue
      if not statement:
        continue
      first, last = statement[0], statement[-1]
      lines = range(first.start[0] - 1, last.end[0])
      words = [token.string for token in statement[:2]]
      kind = None
      if words[0] == 'class':
        kind = 'class'
      elif words[0] == 'def' or words == ['async', 'def']:
        kind = 'def'
      elif words[0] == '@':
        kind = 'decorator'
      elif words[0] in ('import', 'from'):
        kind = 'import'
      elif all(token.type == tokenize.STRING for token in statement) and (
          previous is None or (previous['kind'] in ('class', 'def')
                               and previous['indent'] < first.start[1])):
        kind = 'docstring'
      if kind is not None:
        for line in lines:
          if kinds[line] != 'comment':
            kinds[line] = kind
      previous = {'kind': kind or 'code', 'indent': first.start[1]}
      statement = []
    return kinds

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
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
