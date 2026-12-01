"""Pep8Checker finds where a file of Python goes against PEP 8, the
style guide of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import keyword
import re
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Finding = Tuple[int, int, int, str, str]
  Token = tokenize.TokenInfo


class Pep8Checker:
  """
  Finds where a file of Python goes against the rules of PEP 8 that
  'Inspections' lists, as pycodestyle numbers them: each finding is
  (line from 1, column, length, code, message), the column and length
  in characters. 'check' is given a text Python takes, and its 'ast'.

  The spaces around brackets, operators, commas and comments are read
  off Python's own tokens, an f-string taken as one; the indentation
  and the blank lines off the logical lines the tokens make; the
  comparisons, the imports, the lambdas and the names off the 'ast'.
  The indentation is held to the indent size of Code Style and the
  lines to its line length, not to PEP 8's 4 and 79.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readTokens(text: str) -> List[Token]:
    """Gives the tokens of a text, an f-string or t-string as one
    'STRING' token from its start to its end."""
    starts = {getattr(tokenize, name) for name in (
        'FSTRING_START', 'TSTRING_START') if hasattr(tokenize, name)}
    ends = {getattr(tokenize, name) for name in (
        'FSTRING_END', 'TSTRING_END') if hasattr(tokenize, name)}
    tokens, depth, first = [], 0, None
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
      if token.type in starts:
        if depth == 0:
          first = token
        depth += 1
        continue
      if depth:
        if token.type in ends:
          depth -= 1
          if depth == 0:
            tokens.append(tokenize.TokenInfo(
                tokenize.STRING, '', first.start, token.end, first.line))
        continue
      tokens.append(token)
    return tokens

  @staticmethod
  def _isKeyword(token: Token) -> bool:
    """Tells whether a token is a keyword other than True, False and
    None."""
    return token.type == tokenize.NAME and keyword.iskeyword(
        token.string) and token.string not in ('True', 'False', 'None')

  @staticmethod
  def _gap(before: Optional[Token], after: Optional[Token]) -> int:
    """Gives the spaces between two tokens on one line, or -1 when they
    are not on one line."""
    if before is None or after is None or before.end[0] != after.start[0]:
      return -1
    return after.start[1] - before.end[1]

  @staticmethod
  def _toColumn(lines: List[str], line: int, offset: int) -> int:
    """Gives the column in characters of a column in bytes, as 'ast'
    gives it."""
    text = lines[line - 1] if 0 < line <= len(lines) else ''
    return len(text.encode('utf-8')[:offset].decode('utf-8', 'ignore'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  ASSIGNS = frozenset(('=', '+=', '-=', '*=', '/=', '//=', '%=', '**=',
                       '>>=', '<<=', '&=', '|=', '^=', '@=', ':='))
  COMPARES = frozenset(('==', '!=', '<', '>', '<=', '>=', '->'))
  ARITHMETIC = frozenset(('+', '-', '*', '/', '//', '%', '**', '@', '<<',
                          '>>', '&', '|', '^'))
  AMBIGUOUS = frozenset(('l', 'O', 'I'))
  SKIPPED = frozenset((tokenize.INDENT, tokenize.DEDENT, tokenize.ENCODING,
                       tokenize.ENDMARKER))
  ENDS = frozenset((tokenize.NEWLINE, tokenize.NL, tokenize.COMMENT))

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
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def check(cls, text: str, tree: ast.Module, indentSize: int,
            maxLength: int) -> List[Finding]:
    """Gives where a text Python takes goes against PEP 8, by line and
    column; 'tree' is its 'ast'."""
    lines = text.split('\n')
    tokens = cls.readTokens(text)
    found = cls._checkLines(text, lines, maxLength)
    found += cls._checkTokens(tokens)
    found += cls._checkIndentation(tokens, lines, indentSize)
    found += cls._checkBlankLines(tokens, lines)
    found += cls._checkTree(tree, lines)
    return sorted(found)

  @classmethod
  def _checkLines(cls, text: str, lines: List[str], maxLength: int
                  ) -> List[Finding]:
    """The rules of the lines one by one: W291, W293, E501, W292 and
    W391."""
    found = []
    for number, line in enumerate(lines, 1):
      kept = line.rstrip(' \t\f')
      if kept != line:
        if kept:
          found.append((number, len(kept), len(line) - len(kept), 'W291',
                        'Trailing whitespace'))
        else:
          found.append((number, 0, len(line), 'W293',
                        'Whitespace on a blank line'))
      if len(line) > maxLength:
        found.append((number, maxLength, len(line) - maxLength, 'E501',
                      'Line too long (%d > %d characters)' % (
                          len(line), maxLength)))
    if text and not text.endswith('\n'):
      found.append((len(lines), len(lines[-1]), 1, 'W292',
                    'No newline at end of file'))
    elif len(lines) > 2 and not lines[-2].strip():
      first = len(lines) - 2
      while first > 0 and not lines[first - 1].strip():
        first -= 1
      if first > 0:
        found.append((first + 1, 0, 1, 'W391',
                      'Blank line at end of file'))
    return found

  @classmethod
  def _checkTokens(cls, tokens: List[Token]) -> List[Finding]:
    """The rules of spaces, comments and semicolons, read off the
    tokens: E201 to E275, E702 and E703."""
    found = []
    seen = [token for token in tokens if token.type not in cls.SKIPPED]
    brackets = []
    lambdas = []
    annotated = {}
    for index, token in enumerate(seen):
      before = seen[index - 1] if index else None
      after = seen[index + 1] if index + 1 < len(seen) else None
      gapBefore, gapAfter = cls._gap(before, token), cls._gap(token, after)
      text, depth = token.string, len(brackets)
      ending = after is None or after.type in cls.ENDS
      if token.type == tokenize.COMMENT:
        found += cls._checkComment(token, before, gapBefore)
        continue
      if cls._isKeyword(token):
        found += cls._checkKeyword(token, before, after, gapBefore,
                                   gapAfter)
        if text == 'lambda':
          lambdas.append(depth)
        continue
      if token.type != tokenize.OP:
        continue
      if text in '([{':
        if gapAfter > 0 and not ending:
          found.append((token.end[0], token.end[1], gapAfter, 'E201',
                        "Whitespace after '%s'" % text))
        if text in '([' and gapBefore > 0 and before is not None and (
            (before.type == tokenize.NAME and not keyword.iskeyword(
                before.string)) or before.string in (')', ']')):
          found.append((before.end[0], before.end[1], gapBefore, 'E211',
                        "Whitespace before '%s'" % text))
        isDef = text == '(' and index >= 2 and seen[index - 2].string == (
            'def') and before.type == tokenize.NAME
        brackets.append('def' if isDef else text)
        annotated[len(brackets)] = False
      elif text in ')]}':
        if gapBefore > 0 and before is not None and before.string not in (
            '(', '[', '{', ','):
          found.append((before.end[0], before.end[1], gapBefore, 'E202',
                        "Whitespace before '%s'" % text))
        if brackets:
          annotated.pop(len(brackets), None)
          brackets.pop()
      elif text in (',', ';', ':'):
        found += cls._checkPunctuation(token, before, after, gapBefore,
                                       gapAfter, brackets, lambdas,
                                       annotated, ending)
      elif text == '=' and (brackets or (lambdas and lambdas[-1] == depth)):
        if brackets and brackets[-1] == 'def' and annotated.get(depth):
          if gapBefore == 0 or gapAfter == 0:
            found.append((token.start[0], token.start[1], 1, 'E252',
                          'Missing whitespace around parameter equals'))
        elif gapBefore > 0 or gapAfter > 0:
          found.append((token.start[0], token.start[1], 1, 'E251',
                        'Unexpected spaces around keyword / parameter '
                        'equals'))
      elif text in cls.ASSIGNS or text in cls.COMPARES or (
          text in cls.ARITHMETIC):
        #  An operator that ends its line, inside brackets, as 'a %' before
        #  the line goes on, has no space after it to measure.
        found += cls._checkOperator(token, before, gapBefore,
                                    -1 if ending else gapAfter)
    return found

  @classmethod
  def _checkComment(cls, token: Token, before: Optional[Token],
                    gapBefore: int) -> List[Finding]:
    """The rules of comments: E261, E262, E265 and E266."""
    found, text = [], token.string
    line, column = token.start
    if gapBefore >= 0 and before.type not in (tokenize.NEWLINE,
                                              tokenize.NL):
      if gapBefore < 2:
        found.append((line, before.end[1], max(1, gapBefore), 'E261',
                      'At least two spaces before inline comment'))
      if not re.match(r'#( |$)', text):
        found.append((line, column, len(text), 'E262',
                      "Inline comment should start with '# '"))
      return found
    if line == 1 and text.startswith('#!'):
      return found
    rest = text.lstrip('#')
    if text.startswith('##') and rest.strip():
      found.append((line, column, len(text), 'E266',
                    "Too many leading '#' for block comment"))
    elif rest and not text.startswith('# ') and not text.startswith('#:'):
      found.append((line, column, len(text), 'E265',
                    "Block comment should start with '# '"))
    return found

  @classmethod
  def _checkKeyword(cls, token: Token, before: Optional[Token],
                    after: Optional[Token], gapBefore: int,
                    gapAfter: int) -> List[Finding]:
    """The rules of keywords: E271, E272 and E275."""
    found = []
    if gapAfter > 1 and after.type not in cls.ENDS:
      found.append((token.end[0], token.end[1], gapAfter, 'E271',
                    'Multiple spaces after keyword'))
    if gapBefore > 1 and before.type != tokenize.OP:
      found.append((before.end[0], before.end[1], gapBefore, 'E272',
                    'Multiple spaces before keyword'))
    if gapAfter == 0 and token.string != 'lambda' and (
        after.type == tokenize.STRING or (
            after.type == tokenize.OP and after.string in '([{')):
      found.append((token.end[0], token.end[1], 1, 'E275',
                    'Missing whitespace after keyword'))
    return found

  @classmethod
  def _checkPunctuation(cls, token: Token, before: Optional[Token],
                        after: Optional[Token], gapBefore: int,
                        gapAfter: int, brackets: List[str],
                        lambdas: List[int], annotated: Dict[int, bool],
                        ending: bool) -> List[Finding]:
    """The rules of a comma, a semicolon and a colon: E203, E231, E702
    and E703; notes a parameter annotated, and the colon of a
    lambda."""
    found, text, depth = [], token.string, len(brackets)
    line, column = token.start
    if text == ':':
      if lambdas and lambdas[-1] == depth:
        lambdas.pop()
        return found
      if brackets and brackets[-1] == '[':
        return found
      if brackets and brackets[-1] == 'def':
        annotated[depth] = True
    elif text == ',':
      annotated[depth] = False
    if gapBefore > 0 and before.string not in ('(', '[', '{', ','):
      found.append((before.end[0], before.end[1], gapBefore, 'E203',
                    "Whitespace before '%s'" % text))
    if text == ';':
      if ending:
        found.append((line, column, 1, 'E703',
                      'Statement ends with a semicolon'))
      else:
        found.append((line, column, 1, 'E702',
                      'Multiple statements on one line (semicolon)'))
    elif gapAfter == 0 and not ending and after.string not in (
        ')', ']', '}'):
      found.append((line, column, 1, 'E231',
                    "Missing whitespace after '%s'" % text))
    return found

  @classmethod
  def _checkOperator(cls, token: Token, before: Optional[Token],
                     gapBefore: int, gapAfter: int) -> List[Finding]:
    """The rules of an operator: E221, E222, E225 and E226; an operator
    used on one side, as '-1' or '*args', is left alone."""
    found, text = [], token.string
    line, column = token.start
    if text in cls.ARITHMETIC and text not in cls.COMPARES:
      unary = before is None or before.type in (
          tokenize.NEWLINE, tokenize.NL) or (
          before.type == tokenize.OP and before.string not in (
              ')', ']', '}')) or cls._isKeyword(before)
      if unary:
        return found
    if gapBefore > 1:
      found.append((before.end[0], before.end[1], gapBefore, 'E221',
                    'Multiple spaces before operator'))
    if gapAfter > 1:
      found.append((token.end[0], token.end[1], gapAfter, 'E222',
                    'Multiple spaces after operator'))
    if gapBefore < 0 or gapAfter < 0:
      return found
    if text in cls.ARITHMETIC:
      if (gapBefore > 0) != (gapAfter > 0):
        found.append((line, column, len(text), 'E225',
                      'Missing whitespace around operator'))
      elif gapBefore == 0:
        found.append((line, column, len(text), 'E226',
                      'Missing whitespace around arithmetic operator'))
    elif gapBefore == 0 or gapAfter == 0:
      found.append((line, column, len(text), 'E225',
                    'Missing whitespace around operator'))
    return found

  @classmethod
  def _checkIndentation(cls, tokens: List[Token], lines: List[str],
                        indentSize: int) -> List[Finding]:
    """The rules of indentation: W191 and E101 on every line outside a
    string, E111 on the first line of each statement, E117 at each
    block."""
    found = []
    inString = set()
    for token in tokens:
      if token.type == tokenize.STRING and token.end[0] > token.start[0]:
        inString.update(range(token.start[0] + 1, token.end[0] + 1))
    for number, line in enumerate(lines, 1):
      indent = line[:len(line) - len(line.lstrip())]
      if number in inString or not line.strip() or '\t' not in indent:
        continue
      found.append((number, 0, len(indent), 'W191',
                    'Indentation contains tabs'))
      if ' ' in indent:
        found.append((number, 0, len(indent), 'E101',
                      'Indentation contains mixed spaces and tabs'))
    starting, widths = True, [0]
    for token in tokens:
      if token.type == tokenize.INDENT:
        width = len(token.string.expandtabs(8))
        if '\t' not in token.string and width - widths[-1] > indentSize:
          found.append((token.start[0], 0, width, 'E117',
                        'Over-indented'))
        widths.append(width)
      elif token.type == tokenize.DEDENT:
        if len(widths) > 1:
          widths.pop()
      elif token.type == tokenize.NEWLINE:
        starting = True
      elif starting and token.type not in (
          tokenize.NL, tokenize.COMMENT, tokenize.ENCODING,
          tokenize.ENDMARKER):
        starting = False
        line = token.line.split('\n')[0]
        indent = line[:len(line) - len(line.lstrip())]
        if '\t' not in indent and len(indent) % indentSize:
          found.append((token.start[0], 0, len(indent), 'E111',
                        'Indentation is not a multiple of %d' % (
                            indentSize)))
    return found

  @classmethod
  def _readStatements(cls, tokens: List[Token], lines: List[str]
                      ) -> List[Dict[str, Any]]:
    """Gives the logical lines: where each begins and ends, its
    indentation, its first two words and whether it ends in a colon."""
    statements, current, last = [], None, None
    for token in tokens:
      if token.type in cls.SKIPPED or token.type in (tokenize.NL,
                                                     tokenize.COMMENT):
        continue
      if token.type == tokenize.NEWLINE:
        if current is not None:
          current['end'] = token.start[0]
          current['colon'] = last is not None and last.string == ':'
          statements.append(current)
        current, last = None, None
        continue
      if current is None:
        line = lines[token.start[0] - 1]
        current = {'start': token.start[0], 'words': [],
                   'indent': len(line) - len(line.lstrip())}
      if len(current['words']) < 2:
        current['words'].append(token.string)
      last = token
    return statements

  @classmethod
  def _checkBlankLines(cls, tokens: List[Token], lines: List[str]
                       ) -> List[Finding]:
    """The rules of blank lines: E301 to E306. The blank lines before a
    statement are counted across the comments above it."""
    found = []
    statements = cls._readStatements(tokens, lines)
    headers = []
    previous, topDefinition = None, False
    for statement in statements:
      start, indent = statement['start'], statement['indent']
      words = statement['words']
      decorator = words[0] == '@'
      definition = words[0] in ('def', 'class') or words[:2] == [
          'async', 'def']
      blanks, run, longest = 0, 0, 0
      above = previous['end'] if previous is not None else 0
      for number in range(above + 1, start):
        if not lines[number - 1].strip():
          blanks, run = blanks + 1, run + 1
          longest = max(longest, run)
        else:
          run = 0
      while headers and headers[-1][0] >= indent:
        headers.pop()
      length = max(1, len(lines[start - 1].strip()))
      if longest > (2 if indent == 0 else 1):
        found.append((start, indent, length, 'E303',
                      'Too many blank lines (%d)' % longest))
      afterDecorator = previous is not None and previous['words'][0] == '@'
      if (definition or decorator) and afterDecorator and blanks:
        found.append((start, indent, length, 'E304',
                      'Blank lines found after function decorator'))
      elif (definition or decorator) and previous is not None and (
          not afterDecorator):
        opening = previous['colon'] and previous['indent'] < indent
        #  A def right after a docstring needs no blank line before it.
        opening = opening or re.match(r'[rRbBuUfF]{0,2}["\']',
                                      previous['words'][0]) is not None
        if indent == 0 and blanks < 2:
          found.append((start, indent, length, 'E302',
                        'Expected 2 blank lines, found %d' % blanks))
        elif indent > 0 and not opening and blanks == 0:
          inClass = headers and headers[-1][1] == 'class'
          code = 'E301' if inClass else 'E306'
          found.append((start, indent, length, code,
                        'Expected 1 blank line, found 0'))
      if indent == 0:
        if topDefinition and not definition and not decorator and (
            blanks < 2):
          found.append((start, indent, length, 'E305',
                        'Expected 2 blank lines after class or function '
                        'definition, found %d' % blanks))
        topDefinition = definition or decorator
      if statement['colon']:
        headers.append((indent, 'class' if words[0] == 'class' else ''))
      previous = statement
    return found

  @classmethod
  def _checkTree(cls, tree: ast.Module, lines: List[str]
                 ) -> List[Finding]:
    """The rules read off the 'ast': E401, E402, E701, E704, E711 to
    E714, E721, E722, E731 and E741."""
    found = []

    def place(node: ast.AST, code: str, message: str) -> None:
      line = node.lineno
      column = cls._toColumn(lines, line, node.col_offset)
      end = getattr(node, 'end_col_offset', None)
      if getattr(node, 'end_lineno', line) == line and end is not None:
        length = cls._toColumn(lines, line, end) - column
      else:
        length = len(lines[line - 1].rstrip()) - column
      found.append((line, column, max(1, length), code, message))

    found += cls._checkImports(tree, lines)
    compound = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.With,
                ast.AsyncWith, ast.Try, ast.ClassDef, ast.FunctionDef,
                ast.AsyncFunctionDef)
    for node in ast.walk(tree):
      if isinstance(node, compound) and node.body and (
          node.body[0].lineno == node.lineno):
        functional = isinstance(node, (ast.FunctionDef,
                                       ast.AsyncFunctionDef))
        place(node.body[0], 'E704' if functional else 'E701',
              'Statement on same line as def' if functional else
              'Multiple statements on one line (colon)')
      if isinstance(node, ast.Compare):
        sides = [node.left] + list(node.comparators)
        for left, operator, right in zip(sides, node.ops, sides[1:]):
          if not isinstance(operator, (ast.Eq, ast.NotEq)):
            continue
          equal = isinstance(operator, ast.Eq)
          constants = [side.value for side in (left, right)
                       if isinstance(side, ast.Constant)]
          if any(value is None for value in constants):
            place(node, 'E711', "Comparison to None should be '%s'" % (
                'is None' if equal else 'is not None'))
          elif any(isinstance(value, bool) for value in constants):
            place(node, 'E712', "Comparison to True or False should be "
                                "'if cond:', 'if not cond:' or 'is'")
          elif any(isinstance(side, ast.Call) and isinstance(
              side.func, ast.Name) and side.func.id == 'type'
                   for side in (left, right)):
            place(node, 'E721', "Do not compare types; use "
                                "'isinstance()' or 'is'")
      elif isinstance(node, ast.UnaryOp) and isinstance(
          node.op, ast.Not) and isinstance(node.operand, ast.Compare) and (
          len(node.operand.ops) == 1):
        operator = node.operand.ops[0]
        if isinstance(operator, ast.In):
          place(node, 'E713', "Test for membership should be 'not in'")
        elif isinstance(operator, ast.Is):
          place(node, 'E714', "Test for object identity should be "
                              "'is not'")
      elif isinstance(node, ast.ExceptHandler):
        if node.type is None:
          line = node.lineno
          found.append((line, cls._toColumn(lines, line, node.col_offset),
                        6, 'E722', "Do not use bare 'except'"))
        if node.name in cls.AMBIGUOUS:
          place(node, 'E741', "Ambiguous variable name '%s'" % node.name)
      elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [
            node.target]
        if len(targets) == 1 and isinstance(targets[0], ast.Name) and (
            isinstance(node.value, ast.Lambda)):
          place(node, 'E731', 'Do not assign a lambda expression, use a '
                              'def')
      elif isinstance(node, ast.Name) and isinstance(
          node.ctx, ast.Store) and node.id in cls.AMBIGUOUS:
        place(node, 'E741', "Ambiguous variable name '%s'" % node.id)
      elif isinstance(node, ast.arg) and node.arg in cls.AMBIGUOUS:
        place(node, 'E741', "Ambiguous variable name '%s'" % node.arg)
    return found

  @classmethod
  def _checkImports(cls, tree: ast.Module, lines: List[str]
                    ) -> List[Finding]:
    """The rules of imports: E401 and E402. Before the imports may come
    a docstring, names as '__all__', and an 'if' or a 'try'."""
    found = []
    for node in ast.walk(tree):
      if isinstance(node, ast.Import) and len(node.names) > 1:
        line = node.lineno
        found.append((line, cls._toColumn(lines, line, node.col_offset),
                      6, 'E401', 'Multiple imports on one line'))
    code = False
    for index, node in enumerate(tree.body):
      if isinstance(node, (ast.Import, ast.ImportFrom)):
        if code:
          line = node.lineno
          length = len(lines[line - 1].strip()) or 1
          found.append((line, 0, length, 'E402',
                        'Module level import not at top of file'))
        continue
      docstring = index == 0 and isinstance(node, ast.Expr) and (
          isinstance(node.value, ast.Constant)) and isinstance(
          node.value.value, str)
      dunder = isinstance(node, ast.Assign) and all(
          isinstance(target, ast.Name) and target.id.startswith('__')
          and target.id.endswith('__') for target in node.targets)
      if not (docstring or dunder or isinstance(node, (ast.If, ast.Try))):
        code = True
    return found
