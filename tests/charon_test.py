"""
CharonTest is what the test files written by dev_tooling.Charon are built on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class CharonTest(BaseTest):
  """A test whose right answers are those Qt gave in C++."""

  @staticmethod
  def sign(number: int) -> int:
    """Gives -1, 0 or 1: all that the answer of a comparison means, whose
    size is another on each machine."""
    return (number > 0) - (number < 0)

  def assertAnswer(self, given: Any, wanted: Any) -> None:
    """
    Fails unless the answer is the wanted one, and of its type: 3 is not 3.0,
    and 1 is not True. The last digits of a number with a fraction are left
    to the machine.

    Parameters
    ----------

    given : Any
      What cutienator gave.

    wanted : Any
      What Qt gave in C++.
    """
    self.assertIs(type(given), type(wanted), '%r and %r' % (given, wanted))
    if isinstance(wanted, float) and not math.isnan(wanted):
      if math.isclose(given, wanted, rel_tol=1e-12, abs_tol=1e-12):
        return
    if wanted == wanted or given == given:
      self.assertEqual(given, wanted)
