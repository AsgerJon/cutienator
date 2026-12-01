"""SignatureChanger changes the parameters of a function, and every call
of it in the files of a project to match."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import io
import re
import tokenize
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Parameter = Dict[str, Any]


class SignatureChanger:
  """
  Change Signature, as PyCharm names it, as plain functions of texts.

  'readFunction' gives the function a line of a text lies in: its name,
  whether it is a method, its parameters, each 'name', 'annotation' and
  'default' as written, '' where none, and 'keyword' for one after '*'.
  A function with '*args', '**kwargs' or parameters before '/' is
  refused.

  'readSpec' reads the new parameters, written as in a 'def', without
  'self' or 'cls': a name alone keeps the hint and the default it had;
  'width as size' renames 'width'; a hint or a default written replaces
  the old; a parameter of a new name needs a default, which the calls
  then leave to it; an old one left out is taken away.

  'change' gives the texts changed: the definition, and each call of
  the function, by a name in the files that define it or import it, or
  of the method, after a dot anywhere: each argument goes to its
  parameter, by place while the call gave it by place, else by name;
  one taken away goes. A call with '*' or '**', one passing what no
  parameter takes, one leaving out a parameter that has no default now,
  or one inside the arguments of another call of it, is left as it is,
  and said.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getEnd(node: ast.AST) -> int:
    """Gives the last line of a node."""
    return getattr(node, 'end_lineno', None) or max(
        getattr(child, 'lineno', 0) for child in ast.walk(node))

  @staticmethod
  def _findOffsets(text: str) -> List[int]:
    """Gives where each line of a text begins, in characters."""
    offsets, total = [], 0
    for line in text.split('\n'):
      offsets.append(total)
      total += len(line) + 1
    return offsets

  @staticmethod
  def _place(text: str, offsets: List[int], line: int, column: int) -> int:
    """Gives the place in characters of a line, from 1, and a column in
    the bytes of UTF-8, as 'ast' tells them."""
    start = offsets[line - 1]
    end = text.find('\n', start)
    written = text[start:] if end < 0 else text[start:end]
    return start + len(written.encode('utf-8')[:column].decode(
        'utf-8', 'replace'))

  @classmethod
  def _segment(cls, text: str, offsets: List[int], node: ast.AST) -> str:
    """Gives the text of a node."""
    return text[cls._place(text, offsets, node.lineno, node.col_offset):
                cls._place(text, offsets, node.end_lineno,
                           node.end_col_offset)]

  @classmethod
  def readFunction(cls, text: str, line: int) -> Dict[str, Any]:
    """
    Gives the function a line lies in, see the class.

    Raises
    ------

    ValueError
      The text is not Python, no function is there, or it takes '*args',
      '**kwargs' or parameters before '/'.
    """
    try:
      tree = ast.parse(text)
    except SyntaxError as refusal:
      raise ValueError('The file is not whole Python: %s' % refusal)
    found, method = None, False
    for node in ast.walk(tree):
      bodies = node.body if isinstance(node, ast.ClassDef) else None
      for item in ast.iter_child_nodes(node):
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
            item.lineno <= line <= cls._getEnd(item)) and (
            found is None or item.lineno > found.lineno):
          found, method = item, bodies is not None and item in bodies
    if found is None:
      raise ValueError('The cursor is in no function.')
    arguments = found.args
    if arguments.vararg or arguments.kwarg or getattr(
        arguments, 'posonlyargs', []):
      raise ValueError("Change Signature takes no '*args', '**kwargs' or "
                       "'/'.")
    offsets = cls._findOffsets(text)
    plain = list(arguments.args)
    first = None
    if method and plain and plain[0].arg in ('self', 'cls'):
      first = plain.pop(0).arg
    defaults = [None] * (len(arguments.args) - len(arguments.defaults)) + (
        list(arguments.defaults))
    defaults = defaults[len(defaults) - len(plain):] if plain else []
    parameters = []
    for argument, default in zip(plain, defaults):
      parameters.append(cls._describe(text, offsets, argument, default,
                                      False))
    for argument, default in zip(arguments.kwonlyargs,
                                 arguments.kw_defaults):
      parameters.append(cls._describe(text, offsets, argument, default,
                                      True))
    return {'name': found.name, 'method': first is not None,
            'first': first, 'parameters': parameters, 'node': found}

  @classmethod
  def _describe(cls, text: str, offsets: List[int], argument: ast.arg,
                default: Optional[ast.AST], keyword: bool) -> Parameter:
    """Gives one parameter as written."""
    return {'name': argument.arg, 'annotation': '' if (
        argument.annotation is None) else cls._segment(
        text, offsets, argument.annotation), 'default': '' if (
        default is None) else cls._segment(text, offsets, default),
            'keyword': keyword}

  @classmethod
  def readSpec(cls, spec: str, old: List[Parameter]) -> List[Parameter]:
    """
    Gives the new parameters written, each with 'old', the name it had,
    or None for a new one; see the class.

    Raises
    ------

    ValueError
      The text is no list of parameters, takes '*args' or '**kwargs',
      renames what is not a parameter, a new parameter has no default,
      or one without a default comes after one with a default.
    """
    renames = {}

    def rename(match: re.Match) -> str:
      """Notes 'old as new', and gives 'new'."""
      renames[match.group(2)] = match.group(1)
      return match.group(2)

    written = re.sub(r'\b([^\W\d]\w*)\s+as\s+([^\W\d]\w*)', rename, spec)
    text = 'def _(%s): pass' % written.strip().strip('()')
    try:
      node = ast.parse(text).body[0]
    except SyntaxError as refusal:
      raise ValueError('The parameters are not as a def writes them: %s'
                       % refusal.msg)
    arguments = node.args
    if arguments.vararg or arguments.kwarg or getattr(
        arguments, 'posonlyargs', []):
      raise ValueError("Change Signature takes no '*args', '**kwargs' or "
                       "'/'.")
    known = {one['name']: one for one in old}
    offsets = cls._findOffsets(text)
    defaults = [None] * (len(arguments.args) - len(arguments.defaults)) + (
        list(arguments.defaults))
    found = []
    pairs = [(a, d, False) for a, d in zip(arguments.args, defaults)] + [
        (a, d, True) for a, d in zip(arguments.kwonlyargs,
                                     arguments.kw_defaults)]
    for argument, default, keyword in pairs:
      name = argument.arg
      before = renames.get(name, name if name in known else None)
      if before is not None and before not in known:
        raise ValueError("'%s' is no parameter to rename." % before)
      entry = cls._describe(text, offsets, argument, default, keyword)
      if before is not None:
        if argument.annotation is None:
          entry['annotation'] = known[before]['annotation']
        if default is None:
          entry['default'] = known[before]['default']
      elif not entry['default']:
        raise ValueError("The new parameter '%s' needs a default, for the "
                         'calls to leave to it.' % name)
      entry['old'] = before
      found.append(entry)
    seen = [one['old'] for one in found if one['old'] is not None]
    if len(seen) != len(set(seen)):
      raise ValueError('A parameter is taken twice.')
    defaulted = None
    for one in found:
      if one['keyword']:
        break
      if one['default']:
        defaulted = one['name']
      elif defaulted is not None:
        raise ValueError("'%s' has no default and comes after '%s', which "
                         'has one; Python refuses that.' % (
                             one['name'], defaulted))
    return found

  @staticmethod
  def writeParameters(first: Optional[str], parameters: List[Parameter]
                      ) -> str:
    """Gives the parameters as a 'def' writes them."""
    words = [first] if first else []
    starred = False
    for one in parameters:
      if one['keyword'] and not starred:
        words.append('*')
        starred = True
      word = one['name']
      if one['annotation']:
        word += ': %s' % one['annotation']
      if one['default']:
        word += ' = ' if one['annotation'] else '='
        word += one['default']
      words.append(word)
    return ', '.join(words)

  @classmethod
  def _findParens(cls, text: str, start: int) -> Tuple[int, int]:
    """Gives where the parentheses after a place open and close, the
    strings in between counting for nothing."""
    depth, opened = 0, None
    reader = io.StringIO(text[start:]).readline
    offsets = cls._findOffsets(text[start:])
    for token in tokenize.generate_tokens(reader):
      if token.type != tokenize.OP:
        continue
      place = start + offsets[token.start[0] - 1] + token.start[1]
      if token.string == '(':
        depth += 1
        if opened is None:
          opened = place
      elif token.string == ')':
        depth -= 1
        if depth == 0:
          return opened, place
    raise ValueError('The parentheses of the definition do not close.')

  @classmethod
  def _rewriteCall(cls, text: str, offsets: List[int], call: ast.Call,
                   old: List[Parameter], new: List[Parameter]
                   ) -> Optional[Tuple[int, int, str]]:
    """Gives the place of the arguments of a call and what they become,
    or None where it is left as it is."""
    if any(isinstance(a, ast.Starred) for a in call.args) or any(
        k.arg is None for k in call.keywords):
      return None
    given = {}
    for index, argument in enumerate(call.args):
      if index >= len(old) or old[index]['keyword']:
        return None
      given[old[index]['name']] = ('place', cls._segment(text, offsets,
                                                         argument))
    names = {one['name'] for one in old}
    for keyword in call.keywords:
      if keyword.arg not in names:
        return None
      given[keyword.arg] = ('name', cls._segment(text, offsets,
                                                  keyword.value))
    words, byName = [], False
    for one in new:
      found = given.get(one['old']) if one['old'] else None
      if found is None:
        if not one['default']:
          return None
        byName = True
        continue
      style, value = found
      if style == 'name' or byName or one['keyword']:
        byName = True
        words.append('%s=%s' % (one['name'], value))
      else:
        words.append(value)
    start = cls._place(text, offsets, call.func.end_lineno,
                       call.func.end_col_offset)
    opened, closed = cls._findParens(text, start)
    return opened + 1, closed, ', '.join(words)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def change(cls, texts: Dict[str, str], here: str, line: int, spec: str
             ) -> Tuple[Dict[str, str], int, List[str]]:
    """
    Gives the texts that change, by path, how many calls were changed,
    and each call left as it is, as 'path:line'; see the class.

    Raises
    ------

    ValueError
      The function or the new parameters are refused, see
      'readFunction' and 'readSpec'.
    """
    function = cls.readFunction(texts[here], line)
    old = function['parameters']
    new = cls.readSpec(spec, old)
    name, method = function['name'], function['method']
    changed, count, left = {}, 0, []
    for path, text in texts.items():
      try:
        tree = ast.parse(text)
      except SyntaxError:
        continue
      imports = any(isinstance(node, ast.ImportFrom) and any(
          (a.asname or a.name) == name for a in node.names)
          for node in ast.walk(tree))
      offsets = cls._findOffsets(text)
      edits = []
      for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
          continue
        func = node.func
        if method:
          hit = isinstance(func, ast.Attribute) and func.attr == name
        else:
          hit = isinstance(func, ast.Name) and func.id == name and (
              path == here or imports)
        if not hit:
          continue
        edit = cls._rewriteCall(text, offsets, node, old, new)
        if edit is None:
          left.append('%s:%d' % (path, node.lineno))
        else:
          edits.append(edit + (node.lineno,))
      inner = [one for one in edits if any(
          other is not one and other[0] <= one[0] and one[1] <= other[1]
          for other in edits)]
      for one in inner:
        left.append('%s:%d' % (path, one[3]))
      edits = [one[:3] for one in edits if one not in inner]
      if path == here:
        node = function['node']
        start = cls._place(text, offsets, node.lineno, node.col_offset)
        start = text.index(name, text.index('def', start)) + len(name)
        opened, closed = cls._findParens(text, start)
        edits.append((opened + 1, closed, cls.writeParameters(
            function['first'], new)))
      if not edits:
        continue
      for start, end, words in sorted(edits, reverse=True):
        text = text[:start] + words + text[end:]
      changed[path] = text
      count += len(edits) - (1 if path == here else 0)
    return changed, count, left
