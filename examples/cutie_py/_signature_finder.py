"""SignatureFinder finds where a name of Python is defined, through the
imports that bring it, and the signatures it takes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import html
import importlib.util
import os
from typing import TYPE_CHECKING

from ._doc_finder import DocFinder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Sequence, Tuple

  Place = Tuple[str, int]
  Described = Dict[str, object]


class SignatureFinder:
  """
  Where a name is defined and what it takes, read from the text of the
  files with 'ast', nothing run:

  - 'findModule' gives the file of a module: of the folders a run of
    the file edited puts on the path, or of a relative import, else one
    Python finds installed, as cutienator's;
  - 'findPlace' gives the file and line where a module defines a name,
    following the imports that bring it from another module, as a
    package's '__init__.py' brings its classes;
  - 'describe' gives what the hover shows of a definition: its line, as
    'class QLabel(QFrame)', each signature it accepts, and the first
    paragraph of its docstring. A function's signatures are those of
    each of its definitions in its class or module: one per '@overload'
    of worktoy written over it, the types matched to the names of its
    parameters, else its own parameters with their hints. A class's are
    those of its '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _parse(path: str) -> Optional[ast.Module]:
    """Gives the tree of a file of Python, or None when it cannot be
    read."""
    try:
      with open(path, 'rb') as file:
        return ast.parse(file.read().decode('utf-8', 'replace'))
    except (OSError, SyntaxError, ValueError):
      return None

  @staticmethod
  def findModule(module: str, level: int, here: Optional[str],
                 roots: Sequence[str]) -> Optional[str]:
    """Gives the file of a module imported by a file at a path, with the
    dots of a relative import, and the folders a run puts on the path;
    one Python finds installed for an absolute import; or None."""
    parts = module.split('.') if module else []
    bases = []
    if level:
      if here is None:
        return None
      base = os.path.dirname(os.path.abspath(here))
      for _ in range(level - 1):
        base = os.path.dirname(base)
      bases.append(base)
    else:
      bases.extend(roots)
    for base in bases:
      stem = os.path.join(base, *parts) if parts else base
      for candidate in (stem + '.py', os.path.join(stem, '__init__.py')):
        if os.path.isfile(candidate):
          return candidate
    if level or not module:
      return None
    try:
      spec = importlib.util.find_spec(module)
    except (ImportError, ValueError, AttributeError):
      return None
    origin = None if spec is None else spec.origin
    if origin and origin.endswith('.py') and os.path.isfile(origin):
      return origin
    return None

  @classmethod
  def findPlace(cls, path: str, name: str, roots: Sequence[str] = (),
                depth: int = 6) -> Optional[Place]:
    """Gives the file and line where the module of a file defines a name
    as a class or function, or assigns it, following the imports that
    bring it from another module; or None."""
    tree = cls._parse(path)
    if tree is None:
      return None
    assigned = None
    for node in tree.body:
      if isinstance(node, (ast.ClassDef, ast.FunctionDef,
                           ast.AsyncFunctionDef)) and node.name == name:
        return path, node.lineno
      if isinstance(node, (ast.Assign, ast.AnnAssign)) and assigned is None:
        targets = node.targets if isinstance(node, ast.Assign) else [
            node.target]
        if any(isinstance(t, ast.Name) and t.id == name for t in targets):
          assigned = node.lineno
    if depth:
      for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom):
          continue
        for alias in node.names:
          if (alias.asname or alias.name) != name:
            continue
          target = cls.findModule(node.module or '', node.level, path,
                                  roots)
          if target is None and node.module is not None:
            target = cls.findModule('%s.%s' % (node.module, alias.name),
                                    node.level, path, roots)
            if target is not None:
              return target, 1
          if target is not None and os.path.abspath(target) != (
              os.path.abspath(path)):
            found = cls.findPlace(target, alias.name, roots, depth - 1)
            if found is not None:
              return found
    if assigned is not None:
      return path, assigned
    return None

  @staticmethod
  def _findNode(tree: ast.Module, name: str, line: Optional[int]
                ) -> Optional[ast.AST]:
    """Gives the class or function of a name, at a line when given."""
    for node in ast.walk(tree):
      if isinstance(node, (ast.ClassDef, ast.FunctionDef,
                           ast.AsyncFunctionDef)) and node.name == name and (
          line is None or node.lineno == line or (
              any(d.lineno == line for d in node.decorator_list))):
        return node
    return None

  @staticmethod
  def _findSiblings(tree: ast.Module, node: ast.AST) -> List[ast.AST]:
    """Gives the definitions of a function's name in the body it is in,
    itself among them, in order: the overloads of a cute class."""
    for holder in ast.walk(tree):
      body = getattr(holder, 'body', None)
      if isinstance(body, list) and node in body:
        return [one for one in body if isinstance(one, (
            ast.FunctionDef, ast.AsyncFunctionDef)) and one.name == (
            node.name)]
    return [node]

  @staticmethod
  def _readOverloads(node: ast.AST) -> List[List[str]]:
    """Gives the types of each '@overload(...)' over a function, in the
    order written."""
    found = []
    for decorator in node.decorator_list:
      if isinstance(decorator, ast.Call) and getattr(
          decorator.func, 'id', getattr(decorator.func, 'attr', None)) == (
          'overload'):
        found.append([DocFinder.formatNode(arg) for arg in decorator.args])
    return found

  @classmethod
  def _writeSignatures(cls, node: ast.AST, shown: str) -> List[str]:
    """Gives the signatures one definition of a function accepts, under
    a name shown: one per overload, else its own."""
    arguments = node.args
    names = [a for a in arguments.posonlyargs + arguments.args]
    if names and names[0].arg in ('self', 'cls'):
      names = names[1:]
    returns = '' if node.returns is None else ' -> %s' % (
        DocFinder.formatNode(node.returns))
    overloads = cls._readOverloads(node)
    if overloads:
      written = []
      for types in overloads:
        parts = []
        for index, kind in enumerate(types):
          if index < len(names):
            parts.append('%s: %s' % (names[index].arg, kind))
          else:
            parts.append(kind)
        written.append('%s(%s)%s' % (shown, ', '.join(parts), returns))
      return written
    count = len(arguments.posonlyargs + arguments.args)
    defaults = [None] * (count - len(arguments.defaults)) + list(
        arguments.defaults)
    if len(defaults) > len(names):
      defaults = defaults[len(defaults) - len(names):]
    parts = []
    for argument, default in zip(names, defaults):
      piece = argument.arg
      if argument.annotation is not None:
        piece += ': %s' % DocFinder.formatNode(argument.annotation)
      if default is not None:
        piece += ' = %s' % DocFinder.formatNode(default)
      parts.append(piece)
    if arguments.vararg is not None:
      parts.append('*%s' % arguments.vararg.arg)
    elif arguments.kwonlyargs:
      parts.append('*')
    for argument, default in zip(arguments.kwonlyargs,
                                 arguments.kw_defaults):
      parts.append(argument.arg + ('' if argument.annotation is None else (
          ': %s' % DocFinder.formatNode(argument.annotation))) + (
          '' if default is None else ' = %s' % DocFinder.formatNode(
              default)))
    if arguments.kwarg is not None:
      parts.append('**%s' % arguments.kwarg.arg)
    return ['%s(%s)%s' % (shown, ', '.join(parts), returns)]

  @staticmethod
  def _firstParagraph(doc: str) -> str:
    """Gives the first paragraph of a docstring."""
    return doc.strip().split('\n\n')[0].strip()

  @classmethod
  def describe(cls, path: str, name: str, line: Optional[int] = None,
               text: Optional[str] = None) -> Optional[Described]:
    """Gives what the hover shows of the class or function of a name in
    a file, or in a text given for it, at a line when given; or None.
    Its keys: 'head', 'signatures', 'doc', 'line'."""
    try:
      tree = ast.parse(text) if text is not None else cls._parse(path)
    except (SyntaxError, ValueError):
      return None
    if tree is None:
      return None
    node = cls._findNode(tree, name, line)
    if node is None:
      return None
    head = DocFinder.describeNode(node)[0]
    signatures = []
    if isinstance(node, ast.ClassDef):
      inits = [one for one in node.body if isinstance(one, (
          ast.FunctionDef, ast.AsyncFunctionDef)) and one.name == '__init__']
      for init in inits:
        signatures.extend(cls._writeSignatures(init, node.name))
      for one in signatures:
        if one.endswith(' -> None'):
          signatures[signatures.index(one)] = one[:-len(' -> None')]
    else:
      for one in cls._findSiblings(tree, node):
        signatures.extend(cls._writeSignatures(one, node.name))
    unique = []
    for one in signatures:
      if one not in unique:
        unique.append(one)
    return {'head': head, 'signatures': unique, 'line': node.lineno,
            'doc': cls._firstParagraph(ast.get_docstring(node) or '')}

  @classmethod
  def describeHtml(cls, described: Described, place: str = '',
                   problems: Sequence[str] = ()) -> str:
    """Gives the rich text of the hover: the problems at the place
    first, the line of the definition, where it is, each signature it
    accepts, at most 'SHOWN', and the first paragraph of its doc."""
    parts = ['<span style="color:#ff6b6b">%s</span>' % html.escape(p)
             for p in problems]
    parts.append('<b><tt>%s</tt></b>' % html.escape(described['head']))
    if place:
      parts.append('<span style="color:#8a8a92">%s</span>' % html.escape(
          place))
    signatures = described['signatures']
    if signatures:
      shown = signatures[:cls.SHOWN]
      rows = ''.join('<tt>%s</tt><br>' % html.escape(s.replace(
          'NoneType', 'None')) for s in shown)
      if len(signatures) > len(shown):
        rows += '<i>and %d more</i><br>' % (len(signatures) - len(shown))
      parts.append('<span style="color:#8a8a92">Accepts:</span><br>' + rows)
    doc = described['doc']
    if doc:
      kept = doc if len(doc) <= 600 else doc[:600] + '...'
      parts.append(html.escape(kept).replace('\n', ' '))
    return '<br>'.join(parts)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most signatures the hover shows.
  SHOWN = 16

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
