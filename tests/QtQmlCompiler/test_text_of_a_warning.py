"""
TestTextOfAWarning reads the name of a LoggerWarningId once the text it was
made of is gone. By hand, on what Charon found on 2026-12-25 (the ledger's
P326).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import gc

from worktoy.work_test import BaseTest

from cutienator.QtQmlCompiler import QQmlSA


class TestTextOfAWarning(BaseTest):
  """It is a view of a text: Python keeps what it reads."""

  def test_kept(self) -> None:
    """Many of them, and copies of some whose first one is gone."""
    names = ['warning-%d-\u00e4' % at for at in range(200)]
    made = [QQmlSA.LoggerWarningId(name) for name in names]
    copies = [copy.copy(each) for each in made[:100]]
    del made[:100]
    gc.collect()
    others = [QQmlSA.LoggerWarningId('x' * 40) for _ in range(200)]
    self.assertEqual([each.name() for each in (*copies, *made)], names)
    self.assertEqual(copies[5], QQmlSA.LoggerWarningId(names[5]))
    self.assertNotEqual(copies[5], copies[6])
    self.assertEqual(others[0].name(), 'x' * 40)
