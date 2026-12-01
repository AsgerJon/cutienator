"""CodeSurrounder puts code inside a statement or a call, Surround With as
PyCharm names it: lines inside an 'if', a 'try' or a 'with', an
expression inside parentheses or 'not'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import textwrap
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Tuple

  Shape = Tuple[str, List[str], List[str], str]
  Wrapping = Tuple[str, str, str, str]


class CodeSurrounder:
  """
  Surround With, as plain functions of a text that give the new text and
  what to select in it, or raise 'ValueError' saying why they cannot:

  'surroundLines' puts whole lines inside a statement of 'LINES': the
  head at the indentation of the least indented line, the lines one step
  in, the tail, as the 'else' or 'except' of a 'try', after them; the
  word of the head the user is to write over, as 'condition', is
  selected. The lines must be whole statements; a part of a statement,
  or an 'else' without its 'if', is refused.

  'surroundExpression' puts an expression selected inside one of
  'EXPRESSIONS', as 'not (...)', and selects the word to write over
  where there is one, else puts the cursor after it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findLabels(cls, lines: bool) -> List[Tuple[str, str]]:
    """Gives the keys and the labels of the shapes for lines, or for an
    expression, in order."""
    shapes = cls.LINES if lines else cls.EXPRESSIONS
    return [(key, shape[0]) for key, shape in shapes.items()]

  @staticmethod
  def _findIndent(lines: List[str]) -> str:
    """Gives the indentation of the least indented line that is not
    blank."""
    indents = [line[:len(line) - len(line.lstrip())] for line in lines
               if line.strip()]
    return min(indents, key=len) if indents else ''

  @classmethod
  def surroundLines(cls, text: str, first: int, last: int, key: str,
                    unit: str) -> Tuple[str, Tuple[int, int, int]]:
    """
    Gives the text with the lines from 'first' to 'last', from 1, inside
    the statement of the key, a step of indentation being 'unit', and
    what to select: its line, from 1, its first column and its last.

    Raises
    ------

    ValueError
      The key is no shape of 'LINES', the lines are not in the text, all
      blank, or not whole statements.
    """
    if key not in cls.LINES:
      raise ValueError("'%s' is no shape for lines." % key)
    lines = text.split('\n')
    if not 1 <= first <= last <= len(lines):
      raise ValueError('Lines %d to %d are not in the text.' % (
          first, last))
    chosen = lines[first - 1:last]
    if not any(line.strip() for line in chosen):
      raise ValueError('The lines are blank.')
    try:
      ast.parse(textwrap.dedent('\n'.join(chosen)))
    except SyntaxError:
      raise ValueError('The lines are not whole statements: a part of '
                       'one, or a block without the line that begins '
                       'it.') from None
    indent = cls._findIndent(chosen)
    _, head, tail, word = cls.LINES[key]

    def place(lines: List[str]) -> List[str]:
      return [indent + unit + line[1:] if line.startswith('>') else
              indent + line for line in lines]

    body = [line[:len(indent)] + unit + line[len(indent):]
            if line.strip() else line for line in chosen]
    made = place(head) + body + place(tail)
    lines[first - 1:last] = made
    for number, line in enumerate(made):
      column = line.find(word)
      if column >= 0:
        return '\n'.join(lines), (first + number, column,
                                  column + len(word))
    raise ValueError("The shape '%s' has no '%s'." % (key, word))

  @classmethod
  def surroundExpression(cls, text: str, start: int, end: int,
                         key: str) -> Tuple[str, Tuple[int, int]]:
    """
    Gives the text with the expression from 'start' to 'end', places in
    the text, inside the shape of the key, and the places to select.

    Raises
    ------

    ValueError
      The key is no shape of 'EXPRESSIONS', or the text selected is no
      expression.
    """
    if key not in cls.EXPRESSIONS:
      raise ValueError("'%s' is no shape for an expression." % key)
    chosen = text[start:end]
    try:
      ast.parse(chosen.strip(), mode='eval')
    except SyntaxError:
      raise ValueError('The text selected is no expression.') from None
    _, before, after, word = cls.EXPRESSIONS[key]
    made = before + chosen + after
    changed = text[:start] + made + text[end:]
    if word:
      column = after.find(word)
      at = start + len(before) + len(chosen) + column
      return changed, (at, at + len(word))
    return changed, (start + len(made), start + len(made))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The shapes for lines, by key: the label, the lines of the head and
  #  of the tail, '>' at the start of a line indenting it one step, and
  #  the word selected after.
  LINES: Dict[str, Shape] = {
      'if': ('if', ['if condition:'], [], 'condition'),
      'ifelse': ('if / else', ['if condition:'], ['else:', '>pass'],
                 'condition'),
      'while': ('while', ['while condition:'], [], 'condition'),
      'for': ('for', ['for item in items:'], [], 'item'),
      'tryexcept': ('try / except', ['try:'],
                    ['except Exception as exception:', '>raise'],
                    'Exception'),
      'tryfinally': ('try / finally', ['try:'], ['finally:', '>pass'],
                     'pass'),
      'tryall': ('try / except / finally', ['try:'],
                 ['except Exception as exception:', '>raise', 'finally:',
                  '>pass'], 'Exception'),
      'with': ('with', ['with context:'], [], 'context'),
      'def': ('def', ['def function() -> None:'], [], 'function'),
  }
  #  The shapes for an expression: the label, the text before and after
  #  it, and the word after it selected, '' for none.
  EXPRESSIONS: Dict[str, Wrapping] = {
      'parens': ('(expr)', '(', ')', ''),
      'not': ('not (expr)', 'not (', ')', ''),
      'str': ('str(expr)', 'str(', ')', ''),
      'len': ('len(expr)', 'len(', ')', ''),
      'isinstance': ('isinstance(expr, type)', 'isinstance(', ', type)',
                     'type'),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
