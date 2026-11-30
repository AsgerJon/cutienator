"""LineRegions tells the kind of each line of a file of Python and the
blocks it stands in, for the background the color scheme gives
them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple

  Span = Tuple[str, int, int, str]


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

  The blocks each line stands in, read off Python's own tree by
  'findBlocks': 'defBody', the body of a function, below its header;
  'classBody', that of a class; and 'module', every line. A scheme in a
  folder gives a line the first background along its kind and then its
  blocks,
  the innermost first; see 'SchemePack.findFill'. 'findBlocks' also
  gives the spans of the docstrings and the bodies, each with the
  name of what it belongs to, as 'module.Class.method', for a window
  into a picture of its own; see 'ArtDistributor'.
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

  @staticmethod
  def findBlocks(text: str, module: str
                 ) -> Tuple[List[Tuple[str, ...]], List[Span]]:
    """
    Gives the blocks each line stands in, the innermost first and
    'module' last, and the spans of the docstrings and of the bodies of
    classes and functions: their kind, as 'docstring' or 'defBody', the
    numbers of their first and last lines, from 0, and the dotted name
    of what they belong to, the module's own name first.

    Raises
    ------

    SyntaxError
      Python cannot read the text.
    """
    tree = ast.parse(text)
    count = text.count('\n') + 1
    blocks = [['module'] for _ in range(count)]
    spans = []

    def docstring(node: ast.AST, owner: str) -> None:
      """Notes the docstring of a node, where it has one."""
      body = getattr(node, 'body', None)
      if not body or not isinstance(body[0], ast.Expr):
        return
      value = body[0].value
      if isinstance(value, ast.Constant) and isinstance(value.value, str):
        spans.append(('docstring', body[0].lineno - 1,
                      body[0].end_lineno - 1, owner))

    def visit(node: ast.AST, owner: str) -> None:
      """Notes the bodies of the classes and functions in a node."""
      for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef,
                              ast.ClassDef)):
          name = '%s.%s' % (owner, child.name)
          kind = ('classBody' if isinstance(child, ast.ClassDef)
                  else 'defBody')
          first, last = child.body[0].lineno - 1, child.end_lineno - 1
          if first > child.lineno - 1:
            #  A body on the line of its header is no block of lines.
            for line in range(first, last + 1):
              blocks[line].insert(0, kind)
            spans.append((kind, first, last, name))
          docstring(child, name)
          visit(child, name)
        else:
          visit(child, owner)

    docstring(tree, module)
    visit(tree, module)
    return [tuple(chain) for chain in blocks], spans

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
