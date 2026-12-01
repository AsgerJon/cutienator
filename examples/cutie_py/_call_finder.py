"""CallFinder finds the call the cursor is inside and the argument it is
at, for Parameter Info, Ctrl+P, as PyCharm has it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import html
import io
import keyword
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence, Tuple

  Call = Tuple[str, int, Optional[str], int]


class CallFinder:
  """
  Parameter Info as plain functions of text:

  'findCall' gives the innermost call whose parentheses are open at a
  place of a text: the name called, its last part for 'a.b.name', the
  number of the argument at the place, from 0, the keyword written
  there where it is 'name=...', and where the parenthesis that opens the
  call is. Text after the place is not read, so a call not closed yet
  is found too; strings and comments are skipped as Python's tokenizer
  reads them. A parenthesis after a keyword, as 'if (', opens no call;
  inside a list, a dict or parentheses that group, the call around them
  is the one found.

  'splitParameters' cuts a signature as 'SignatureFinder' writes it,
  'name(a, b: int = 1, *rest) -> str', into its parameters; 'findCurrent'
  gives the parameter an argument goes to, by its keyword, else by its
  place, a '*' parameter taking the rest; 'writeHtml' gives the rich text
  of the tip, each signature on its line, the parameter current bold.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _readTokens(text: str) -> List[tokenize.TokenInfo]:
    """Gives the tokens of a text, as many as the tokenizer reads before
    an end it does not take, as a string not closed."""
    tokens = []
    try:
      for token in tokenize.generate_tokens(io.StringIO(text).readline):
        tokens.append(token)
    except (tokenize.TokenError, IndentationError, SyntaxError):
      pass
    return tokens

  @classmethod
  def findCall(cls, text: str, place: int) -> Optional[Call]:
    """Gives the call open at a place of a text, see the class, or None
    where the place is in none."""
    before = text[:place]
    lines = before.split('\n')
    starts, offset = [], 0
    for line in lines:
      starts.append(offset)
      offset += len(line) + 1
    opened: List[Tuple[str, Optional[str], int, int, Optional[str]]] = []
    tokens = cls._readTokens(before)
    previous: Optional[tokenize.TokenInfo] = None
    for token in tokens:
      if token.type == tokenize.OP and token.string in '([{':
        name = None
        if token.string == '(' and previous is not None and (
            previous.type == tokenize.NAME) and (
            not keyword.iskeyword(previous.string)):
          name = previous.string
        at = starts[token.start[0] - 1] + token.start[1]
        opened.append((token.string, name, at, 0, None))
      elif token.type == tokenize.OP and token.string in ')]}':
        if opened:
          opened.pop()
      elif token.type == tokenize.OP and token.string == ',' and opened:
        kind, name, at, index, _ = opened[-1]
        opened[-1] = (kind, name, at, index + 1, None)
      elif token.type == tokenize.OP and token.string == '=' and opened:
        kind, name, at, index, _ = opened[-1]
        if previous is not None and previous.type == tokenize.NAME:
          opened[-1] = (kind, name, at, index, previous.string)
      if token.type not in (tokenize.NL, tokenize.COMMENT,
                            tokenize.ENDMARKER, tokenize.NEWLINE,
                            tokenize.INDENT, tokenize.DEDENT):
        previous = token
    for kind, name, at, index, word in reversed(opened):
      if kind == '(' and name is not None:
        return name, index, word, at
    return None

  @staticmethod
  def splitParameters(signature: str) -> List[str]:
    """Gives the parameters of a signature, as written in it."""
    start = signature.find('(')
    if start < 0:
      return []
    depth, part, parts = 0, [], []
    for letter in signature[start + 1:]:
      if letter in '([{':
        depth += 1
      elif letter in ')]}':
        if depth == 0:
          break
        depth -= 1
      if letter == ',' and depth == 0:
        parts.append(''.join(part).strip())
        part = []
        continue
      part.append(letter)
    if ''.join(part).strip():
      parts.append(''.join(part).strip())
    return parts

  @staticmethod
  def findCurrent(parameters: Sequence[str], index: int,
                  word: Optional[str]) -> Optional[int]:
    """Gives the number of the parameter an argument goes to: the one of
    its keyword, else the one at its place before a '*', the '*' one
    after; None where none takes it."""
    names = [part.split(':')[0].split('=')[0].strip()
             for part in parameters]
    if word is not None:
      for number, name in enumerate(names):
        if name == word:
          return number
      for number, name in enumerate(names):
        if name.startswith('**'):
          return number
      return None
    places = []
    for number, name in enumerate(names):
      if name == '/':
        continue
      if name.startswith('*'):
        if name != '*' and not name.startswith('**') and (
            index >= len(places)):
          return number
        break
      places.append(number)
    return places[index] if index < len(places) else None

  @classmethod
  def writeHtml(cls, signatures: Sequence[str], index: int,
                word: Optional[str]) -> str:
    """Gives the rich text of the tip of the signatures of a call, the
    parameter of the argument at the cursor bold in each."""
    rows = []
    for signature in signatures:
      parameters = cls.splitParameters(signature)
      current = cls.findCurrent(parameters, index, word)
      shown = []
      for number, part in enumerate(parameters):
        piece = html.escape(part)
        shown.append('<b>%s</b>' % piece if number == current else piece)
      rows.append('<tt>%s</tt>' % (', '.join(shown) or (
          '<i>no parameters</i>')))
    return '<br>'.join(rows)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
