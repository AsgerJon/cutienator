"""
TestStringRefCompared compares a QStringRef with another one. By hand, on
what Charon found on 2026-12-25 (the ledger's P322).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import operator

from worktoy.work_test import BaseTest

from cutienator.QtCore import QChar, QString
from cutienator.QtCore5Compat import QStringRef


class TestStringRefCompared(BaseTest):
  """Two of the same text were not equal, and 'one < other' was refused."""

  def test_two(self) -> None:
    """Each comparison is that of the texts."""
    texts = ('', 'a', 'ab', 'abc', 'b', 'B')
    for one in texts:
      for other in texts:
        for compare in (operator.eq, operator.ne, operator.lt, operator.le,
                        operator.gt, operator.ge):
          with self.subTest(one=one, other=other, compare=compare.__name__):
            held = QString(one), QString(other)
            self.assertIs(
                compare(QStringRef(held[0]), QStringRef(held[1])),
                compare(one, other))

  def test_others(self) -> None:
    """Text and a letter as before; anything else is another thing."""
    held = QString('a')
    one = QStringRef(held)
    self.assertTrue(one == 'a')
    self.assertTrue(one == QChar('a'))
    self.assertTrue(one < 'b')
    self.assertFalse(one == 5)
    with self.assertRaises(TypeError):
      _ = one < 5
