"""
TestTwoListsOfIndexes tests that a model of a program that moves its indexes
says for each where it goes.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.QtCore import QAbstractListModel, QModelIndex  # NOQA
from cutienator.QtCore import QPersistentModelIndex, Qt  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class Letters(QAbstractListModel):
  """Letters, which it turns round."""

  def __init__(self) -> None:
    """Five of them."""
    super().__init__()
    self.letters = [*'abcde']

  def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
    """How many there are."""
    return 0 if parent.isValid() else len(self.letters)

  def data(self, index: QModelIndex, role: int = 0) -> Any:
    """The letter of a row."""
    if role == Qt.ItemDataRole.DisplayRole:
      return self.letters[index.row()]
    return None

  def turnRound(self, left: int = 0) -> None:
    """Turns them round, and says so for all indexes but the last ones."""
    self.layoutAboutToBeChanged.emit()
    try:
      had = self.persistentIndexList()
      new = [self.index(4 - each.row(), 0) for each in had]
      self.changePersistentIndexList(had, new[:len(new) - left])
      self.letters.reverse()
    finally:
      self.layoutChanged.emit()


class TestTwoListsOfIndexes(BaseTest):
  """The ledger's P295."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  def test_each_has_a_place(self) -> None:
    """The kept indexes go with their letters."""
    model = Letters()
    kept = [QPersistentModelIndex(model.index(row, 0)) for row in (0, 3)]
    model.turnRound()
    self.assertEqual([each.row() for each in kept], [4, 1])
    self.assertEqual([each.data() for each in kept], ['a', 'd'])

  def test_one_has_none(self) -> None:
    """The program ended there: Qt read past the end of the second list."""
    model = Letters()
    kept = [QPersistentModelIndex(model.index(row, 0)) for row in (0, 3)]
    for left in (1, 2):
      with self.assertRaises(ValueError):
        model.turnRound(left)
    self.assertEqual([each.row() for each in kept], [0, 3])
    with self.assertRaises(ValueError):
      model.changePersistentIndexList([], [model.index(0, 0)])
    model.changePersistentIndexList([], [])


if __name__ == '__main__':
  unittest.main()
