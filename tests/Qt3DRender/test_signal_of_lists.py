"""
TestSignalOfLists connects both forms of a signal that carries a list. By
hand, on what Charon found on 2026-12-25 (the ledger's P320).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.work_test import BaseTest

from cutienator.Qt3DRender import QSortPolicy
from cutienator.QtCore import QList


class TestSignalOfLists(BaseTest):
  """'QSortPolicy.sortTypesChanged' has a form for a list of members and one
  for a list of numbers."""

  def test_each_form(self) -> None:
    """The form in brackets is the one connected and emitted."""
    kind = QSortPolicy.SortType
    members = [kind.BackToFront, kind.Material]
    for form, items in ((QList[int], [1, 5]), (QList[kind], members)):
      with self.subTest(form=form.__name__):
        policy, got = QSortPolicy(), []
        signal = policy.sortTypesChanged[form]
        signal.connect(got.append)
        signal.emit(form(items))
        signal.disconnect(got.append)
        self.assertEqual([type(each) for each in got], [form])
        self.assertEqual([*got[0]], items)

  def test_set_and_heard(self) -> None:
    """Qt emits both as the types are set."""
    kind = QSortPolicy.SortType
    policy, numbers, members = QSortPolicy(), [], []
    policy.sortTypesChanged[QList[int]].connect(numbers.append)
    policy.sortTypesChanged[QList[kind]].connect(members.append)
    policy.setSortTypes(QList[kind]([kind.BackToFront]))
    self.assertEqual([[*each] for each in members], [[kind.BackToFront]])
    self.assertEqual([[*each] for each in numbers],
                     [[kind.BackToFront.value]])
