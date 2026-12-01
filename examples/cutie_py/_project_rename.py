"""ProjectRename finds the places of a name in the files of Python of a
project, and which of them a rename should change."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import bisect
from typing import TYPE_CHECKING

from ._name_search import NameSearch

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List

  Place = Dict[str, Any]


class ProjectRename:
  """
  A rename of a name across the files of Python of a project, as plain
  functions of their texts: 'findPlaces' gives each place the name is a
  name at, never in a string or a comment, as 'tokenize' tells, with
  whether the rename should change it; 'applyPlaces' gives a text with
  the places chosen changed.

  Which places start checked follows what the name is in the file it is
  renamed from, see 'findKind': every place in that file; in another
  file, every place where that file imports the name, as 'from .point
  import Point' brings a class; and for a method or an attribute, every
  place after a dot, 'shape.area()', and every definition of it in a
  class, an override. The others, a local name that only shares the
  spelling, start unchecked, for the user to choose.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findKind(text: str, name: str) -> str:
    """Gives what a name is in a text: 'import', where an import binds
    it; 'class' or 'function', defined at the top; 'method', defined in
    a class; 'attribute', bound in a class or on 'self'; 'local', bound
    anywhere else; '' where the text binds it nowhere, or cannot be
    read."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return ''
    for node in tree.body:
      if isinstance(node, ast.ClassDef) and node.name == name:
        return 'class'
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
          node.name == name):
        return 'function'
    for node in ast.walk(tree):
      if isinstance(node, (ast.Import, ast.ImportFrom)) and any(
          (alias.asname or alias.name.split('.')[0]) == name
          for alias in node.names):
        return 'import'
    for node in ast.walk(tree):
      if isinstance(node, ast.ClassDef):
        for item in node.body:
          if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
              item.name == name):
            return 'method'
          targets = getattr(item, 'targets', None) or [
              getattr(item, 'target', None)]
          if any(isinstance(t, ast.Name) and t.id == name
                 for t in targets):
            return 'attribute'
      if isinstance(node, ast.Attribute) and node.attr == name and (
          isinstance(node.ctx, ast.Store)) and isinstance(
          node.value, ast.Name) and node.value.id == 'self':
        return 'attribute'
    for node in ast.walk(tree):
      if isinstance(node, ast.Name) and node.id == name and isinstance(
          node.ctx, ast.Store):
        return 'local'
      if isinstance(node, ast.arg) and node.arg == name:
        return 'local'
    return ''

  @staticmethod
  def _findClassDefinitions(text: str, name: str) -> List[int]:
    """Gives the lines a class of a text defines a method or binds an
    attribute of a name on, an override of it."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return []
    lines = []
    for node in ast.walk(tree):
      if not isinstance(node, ast.ClassDef):
        continue
      for item in node.body:
        if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
            item.name == name):
          lines.append(item.lineno)
    return lines

  @classmethod
  def findPlaces(cls, texts: Dict[str, str], name: str, here: str
                 ) -> List[Place]:
    """
    Gives each place of a name in texts by their paths, the file it is
    renamed from first, then the others by path: 'path'; 'line', from
    1; 'column', from 0, in characters; 'text', the line; 'dotted',
    whether a dot is before it; and 'checked', whether the rename should
    change it, see the class. A text Python cannot read gives none, and
    its path is in 'findUnread'.
    """
    kind = cls.findKind(texts.get(here, ''), name)
    member = kind in ('method', 'attribute')
    places = []
    order = [here] + sorted(path for path in texts if path != here)
    for path in order:
      if path not in texts:
        continue
      text = texts[path]
      spans = NameSearch.findNames(text, name)
      if not spans:
        continue
      imports = path != here and cls.findKind(text, name) == 'import'
      overrides = set(cls._findClassDefinitions(text, name)) if (
          member and path != here) else set()
      lines = text.split('\n')
      starts, total = [], 0
      for line in lines:
        starts.append(total)
        total += len(line) + 1
      for start, _ in spans:
        row = bisect.bisect_right(starts, start) - 1
        column = start - starts[row]
        before = lines[row][:column].rstrip()
        dotted = before.endswith('.')
        checked = path == here or imports or (member and dotted) or (
            row + 1 in overrides)
        places.append({'path': path, 'line': row + 1, 'column': column,
                       'text': lines[row], 'dotted': dotted,
                       'checked': bool(checked)})
    return places

  @staticmethod
  def findUnread(texts: Dict[str, str], name: str) -> List[str]:
    """Gives the paths of the texts holding a name that Python cannot
    read to their end, so no place of them is offered."""
    return sorted(path for path, text in texts.items()
                  if name in text and NameSearch.findNames(text, name)
                  is None)

  @staticmethod
  def applyPlaces(text: str, places: List[Place], old: str, new: str
                  ) -> str:
    """Gives a text with the name at each place given changed, the
    places checked or not alike; a place where the name is not raises
    'ValueError', as a text changed since the places were found."""
    lines = text.split('\n')
    for place in sorted(places, key=lambda p: (p['line'], p['column']),
                        reverse=True):
      row, column = place['line'] - 1, place['column']
      if not 0 <= row < len(lines) or lines[row][
          column:column + len(old)] != old:
        raise ValueError("The text changed: '%s' is no longer at line %d, "
                         'column %d.' % (old, row + 1, column + 1))
      lines[row] = lines[row][:column] + new + lines[row][
          column + len(old):]
    return '\n'.join(lines)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
