"""
TestElementOfNothing asks an element of QQmlSA that stands for nothing. By
hand, on what Charon found on 2026-12-25 (the ledger's P323).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.QtQmlCompiler import QQmlSA


class TestElementOfNothing(BaseTest):
  """Qt follows the address of an element without a look: each of these
  ended the program."""

  def test_questions(self) -> None:
    """One a program makes, and a copy of it."""
    made = QQmlSA.Element()
    for one in (made, QQmlSA.Element(made)):
      self.assertTrue(one.isNull())
      self.assertFalse(one)
      for name in (
          'scopeType', 'baseType', 'baseTypeName', 'parentScope',
          'isFileRootComponent', 'internalId', 'accessSemantics',
          'isComposite', 'ownMethods', 'sourceLocation', 'idSourceLocation',
          'filePath', 'ownPropertyBindings'):
        with self.subTest(name=name):
          with self.assertRaises(ValueError):
            getattr(one, name)()
      for name in ('hasOwnProperty', 'hasOwnPropertyBindings',
                   'ownPropertyBindings'):
        with self.subTest(name=name):
          with self.assertRaises(ValueError):
            getattr(one, name)('width')
