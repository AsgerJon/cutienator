"""
TestNoDestroyer calls 'destroy' where there is nothing to call. By hand, on
what Charon found on 2026-12-25 (the ledger's P324).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.QtCore import QObject, QtSharedPointer


class TestNoDestroyer(BaseTest):
  """C++ calls the address the object names, and 0 ended the program."""

  def test_none(self) -> None:
    """One a program makes without, and one of an object, which Qt makes."""
    held = QObject()
    for one in (QtSharedPointer.ExternalRefCountData(None),
                QtSharedPointer.ExternalRefCountData.getAndRef(held)):
      with self.assertRaises(ValueError):
        one.destroy()
