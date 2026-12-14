"""
TestLedgerP92PrivateTemplates tests the outcome of the ledger's P92,
mended on 2026-12-14: no class file holds a bare stub of a function
template any more, one whose docstring says no more than "a template: a
pattern and no single function". The 52 there were stood for function
templates Qt declares private, its own inner steps, as
'QJsonObject::atImpl', which RitualGenerator now names no gap, as it
names a plain function Qt declares private (the branch
'FunctionTemplateDecl' of 'RitualGenerator._createPlan'), so that
ClassGenerator writes no stub for them. A stub of a function template
that stays says why and what would cover it. The test reads the class
files and needs no target file.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List

#  A docstring that is the bare sentence and nothing after it.
_BARE = re.compile(
    r"Qt's '([^']+)': a template: a pattern and no single function\.\s*"
    r'"""')


class TestLedgerP92PrivateTemplates(BaseTest):
  """No bare stub of a function template in the class files."""

  @staticmethod
  def _findBare() -> List[str]:
    """Gives each bare stub of a function template of the class files,
    as 'QtCore/_q_json_object.py: QJsonObject::atImpl'."""
    import cutienator
    package = os.path.dirname(cutienator.__file__)
    found = []
    for folder, _, names in sorted(os.walk(package)):
      for name in sorted(names):
        if not name.startswith('_') or not name.endswith('.py'):
          continue
        path = os.path.join(folder, name)
        with open(path) as file:
          text = file.read()
        if 'a template: a pattern' not in text:
          continue
        flat = ' '.join(text.split())
        for stub in _BARE.findall(flat):
          found.append('%s: %s' % (os.path.relpath(path, package), stub))
    return found

  def test_no_bare_stub_of_a_function_template(self) -> None:
    """A function template Qt declares private has no stub, and one
    that is public and stays a stub says why and its road: so no stub
    says the bare sentence alone. A class run that brings one back has
    met a new function template: private, and RitualGenerator's branch
    is to be looked at; public, and its stub is to be given its
    words."""
    self.assertEqual(self._findBare(), [])

  def test_a_template_that_stays_says_more(self) -> None:
    """The stub of 'QVariant.Private.hasAlwaysBeenAbleToUseInternalSpace'
    stays, a public function template, and says what would cover it."""
    from cutienator.QtCore import QVariant
    function = QVariant.Private.hasAlwaysBeenAbleToUseInternalSpace
    self.assertIn('What would cover it', function.__doc__)
    with self.assertRaises(NotImplementedError):
      function(int)

  def test_the_private_inner_steps_have_no_name(self) -> None:
    """Names Qt declares private, which had stubs, are no names of the
    cute classes."""
    from cutienator.QtCore import QBitArray, QJsonObject, QString
    for owner, name in ((QJsonObject, 'atImpl'), (QJsonObject, 'insertAt'),
                        (QBitArray, 'bitLocation'),
                        (QString, 'removeIf_helper')):
      self.assertFalse(hasattr(owner, name), '%s.%s' % (
        owner.__name__, name))
