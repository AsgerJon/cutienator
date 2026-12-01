"""ClassMover moves a class of a file of Python to a file of its own, as
the house keeps one class to a file."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import re
import textwrap
from typing import TYPE_CHECKING

from ._code_analysis import CodeAnalysis
from ._house_style import HouseStyle
from ._import_cleaner import ImportCleaner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Set, Tuple

  Moved = Tuple[str, str, str]


class ClassMover:
  """
  Moves a class of the top of a file to a file of its own beside it,
  named as the house names files, '_quick_fixes.py' for 'QuickFixes'
  in a file whose name begins with '_', else 'quick_fixes.py'.

  The new file begins as the house begins one: a docstring from the
  first sentence of the class's own, the comments under the docstring
  of the file it leaves (its license), the future import where that
  file has it, and the imports of that file, its block under
  'TYPE_CHECKING' too, without those the class does not use. The file
  it leaves imports it back where it still uses it, relatively where
  the folder is a package.

  'move' refuses a class that reads a name the file it leaves gives
  other than by an import, as a constant or another class of it: the
  two files would import each other.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findFileName(className: str, private: bool) -> str:
    """Gives the name of the file of a class: its words in lower case
    joined by '_', with '_' before them for a private file."""
    words = re.sub(r'(?<!^)(?=[A-Z])', '_', className.lstrip('_')).lower()
    return '%s%s.py' % ('_' if private else '', words)

  @staticmethod
  def _findBound(tree: ast.Module) -> Set[str]:
    """Gives the names the top of a module binds other than by an
    import."""
    found = set()
    for node in tree.body:
      if isinstance(node, (ast.Import, ast.ImportFrom, ast.If)):
        continue
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.ClassDef)):
        found.add(node.name)
        continue
      for inner in ast.walk(node):
        if isinstance(inner, ast.Name) and isinstance(inner.ctx, ast.Store):
          found.add(inner.id)
    return found

  @staticmethod
  def _findLoads(node: ast.AST) -> Set[str]:
    """Gives every name a node reads."""
    return {inner.id for inner in ast.walk(node)
            if isinstance(inner, ast.Name) and isinstance(
                inner.ctx, ast.Load)}

  @staticmethod
  def _dropEmptyBlocks(text: str) -> str:
    """Gives a text without the 'if' blocks the cleaning left empty."""
    lines = text.split('\n')
    made = []
    for index, line in enumerate(lines):
      if re.match(r'^if .*:\s*(#.*)?$', line):
        rest = [row for row in lines[index + 1:] if row.strip()]
        if not rest or not rest[0].startswith((' ', '\t')):
          continue
      made.append(line)
    return re.sub(r'\n{4,}', '\n\n\n', '\n'.join(made))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _writeDocstring(cls, node: ast.ClassDef, width: int) -> List[str]:
    """Gives the docstring of the new file: the class's name and the
    first sentence of its docstring, wrapped to the width."""
    docstring = HouseStyle.getDocstring(node)
    words = node.name
    if docstring is not None:
      held = ' '.join(docstring.value.value.split())
      sentence = re.split(r'(?<=[.:;])\s', held, maxsplit=1)[0].rstrip(
          '.:;')
      if sentence.split()[0] == node.name:
        words = sentence
      elif sentence:
        words = '%s %s%s' % (node.name, sentence[0].lower(), sentence[1:])
    one = '"""%s."""' % words
    if len(one) <= width:
      return [one]
    made = textwrap.wrap('"""%s."""' % words, width=width,
                         break_long_words=False, break_on_hyphens=False)
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def move(cls, text: str, path: str, className: str,
           width: int = 79) -> Moved:
    """
    Gives what moving a class of a file to a file of its own makes: the
    text of the file it leaves, the path of the new file, and its text.
    Nothing is written.

    Raises
    ------

    ValueError
      The file has no class of the name at its top, Python cannot read
      it, the new file is there already, or the class reads a name the
      file gives other than by an import.
    """
    try:
      tree = ast.parse(text)
    except SyntaxError as error:
      raise ValueError('Python cannot read the file: %s' % error) from error
    found = [node for node in tree.body
             if isinstance(node, ast.ClassDef) and node.name == className]
    if not found:
      raise ValueError("The file has no class '%s' at its top." % className)
    node = found[0]
    folder, own = os.path.split(path)
    newPath = os.path.join(folder, cls.findFileName(
        className, own.startswith('_')))
    if os.path.exists(newPath):
      raise ValueError("'%s' is there already." % os.path.basename(newPath))
    needed = cls._findLoads(node) & (cls._findBound(tree) - {className})
    if needed:
      raise ValueError("'%s' reads %s of the file, which stays there: the "
                       'two files would import each other.' % (
                           className, ', '.join(
                               "'%s'" % name for name in sorted(needed))))
    lines = text.split('\n')
    start = min([node.lineno] + [item.lineno for item in
                                 node.decorator_list])
    while start > 1 and lines[start - 2].startswith('#'):
      start -= 1
    block = lines[start - 1:node.end_lineno]
    docstring = HouseStyle.getDocstring(tree)
    comments, at = [], docstring.end_lineno if docstring else 0
    while at < len(lines) and lines[at].startswith('#'):
      comments.append(lines[at])
      at += 1
    head = cls._writeDocstring(node, width) + comments
    future = [item for item in tree.body if isinstance(
        item, ast.ImportFrom) and item.module == '__future__']
    head += [lines[item.lineno - 1] for item in future]
    imports = []
    for item in tree.body:
      if item in future or item is node:
        continue
      if isinstance(item, (ast.Import, ast.ImportFrom)) or (
          isinstance(item, ast.If) and all(isinstance(inner, (
              ast.Import, ast.ImportFrom, ast.Assign, ast.AnnAssign,
              ast.Expr)) for inner in item.body)):
        imports += lines[item.lineno - 1:item.end_lineno]
        if isinstance(item, ast.If):
          imports.append('')
    while imports and not imports[-1].strip():
      imports.pop()
    written = '\n'.join(head + [''] + imports + ['', ''] + block) + '\n'
    if not imports:
      written = '\n'.join(head + ['', ''] + block) + '\n'
    while True:
      #  Taking out an import may empty its block, and the block gone
      #  leaves the import of TYPE_CHECKING unused: again till none.
      analysis = CodeAnalysis.analyze(written, os.path.basename(newPath))
      edits = ImportCleaner.createEdits(written, analysis)
      if not edits:
        break
      held = written.split('\n')
      for first, last, kept in edits:
        held[first - 1:last] = kept or []
      written = cls._dropEmptyBlocks('\n'.join(held))
    left = lines[:start - 1] + lines[node.end_lineno:]
    leftText = re.sub(r'\n{4,}', '\n\n\n', '\n'.join(left)).rstrip(
        '\n') + '\n'
    leftTree = ast.parse(leftText)
    if className in cls._findLoads(leftTree):
      package = os.path.isfile(os.path.join(folder, '__init__.py'))
      module = os.path.splitext(os.path.basename(newPath))[0]
      line = 'from %s%s import %s' % ('.' if package else '', module,
                                      className)
      last = 0
      for item in leftTree.body:
        if isinstance(item, (ast.Import, ast.ImportFrom)):
          last = item.end_lineno
      leftLines = leftText.split('\n')
      leftLines.insert(last, line)
      leftText = '\n'.join(leftLines)
    return leftText, newPath, written
