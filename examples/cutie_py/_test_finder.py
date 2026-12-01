"""TestFinder finds the tests of a file of Python as pytest and unittest
find them, for the marks in the gutter that run them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  Found = Tuple[int, str, str]


class TestFinder:
  """
  The tests of a file of Python, read without running it, each (line,
  id, title): the line of its 'def' or 'class', from 1; the id pytest
  gives it, the path from the root of the project, then the class and
  the function, as 'tests/test_x.py::TestX::test_y', which 'TestAgent'
  runs by; and a title, as 'test_y'.

  A file of tests is named 'test_*.py' or '*_test.py', as pytest finds
  them. Its tests are its functions named 'test...' at the top, and its
  classes named 'Test...' or with a base whose name ends in 'TestCase'
  or 'Test', as unittest's and worktoy's 'BaseTest', with their methods
  named 'test...'; a class is a test itself, running all of its.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isTestFile(path: str) -> bool:
    """Tells whether a file is one pytest finds tests in."""
    name = os.path.basename(path)
    return name.endswith('.py') and (name.startswith('test_') or (
        name.endswith('_test.py')))

  @staticmethod
  def _getBaseName(node: ast.expr) -> str:
    """Gives the last name of a base of a class."""
    if isinstance(node, ast.Attribute):
      return node.attr
    if isinstance(node, ast.Name):
      return node.id
    return ''

  @classmethod
  def isTestClass(cls, node: ast.ClassDef) -> bool:
    """Tells whether a class holds tests: named 'Test...', or with a base
    named '...TestCase' or '...Test'."""
    if node.name.startswith('Test'):
      return True
    return any(cls._getBaseName(base).endswith(('TestCase', 'Test'))
               for base in node.bases)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findTests(cls, text: str, path: str,
                root: Optional[str]) -> List[Found]:
    """Gives the tests of a file under a root, see the class; none where
    the file is no file of tests, lies outside the root, or Python
    cannot read it."""
    if not root or not cls.isTestFile(path):
      return []
    relative = os.path.relpath(os.path.abspath(path), os.path.abspath(
        root)).replace(os.sep, '/')
    if relative.startswith('..'):
      return []
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return []
    found = []
    for node in tree.body:
      if isinstance(node, cls.FUNCTIONS) and node.name.startswith('test'):
        found.append((node.lineno, '%s::%s' % (relative, node.name),
                      node.name))
      elif isinstance(node, ast.ClassDef) and cls.isTestClass(node):
        found.append((node.lineno, '%s::%s' % (relative, node.name),
                      node.name))
        for item in node.body:
          if isinstance(item, cls.FUNCTIONS) and item.name.startswith(
              'test'):
            found.append((item.lineno, '%s::%s::%s' % (
                relative, node.name, item.name), item.name))
    return found
