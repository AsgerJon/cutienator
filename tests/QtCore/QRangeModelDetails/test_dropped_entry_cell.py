"""
TestDroppedEntryCell asks each function of DroppedEntryCell what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.QRangeModelDetails import DroppedEntryCell

from tests.charon_test import CharonTest


class TestDroppedEntryCell(CharonTest):
  """The functions of DroppedEntryCell."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = DroppedEntryCell(2, 3)
    self.other = DroppedEntryCell()

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const DroppedEntryCell &lhs, const DroppedEntryCell
    #      &rhs)
    self.assertAnswer(one == DroppedEntryCell(2, 3), True)
    self.assertAnswer(other == DroppedEntryCell(), True)
    self.assertAnswer(one == DroppedEntryCell(2, 3), True)
    self.assertAnswer(other == DroppedEntryCell(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const DroppedEntryCell &lhs, const DroppedEntryCell
    #      &rhs)
    self.assertAnswer(one != DroppedEntryCell(2, 3), False)
    self.assertAnswer(other != DroppedEntryCell(), False)
    self.assertAnswer(one != DroppedEntryCell(2, 3), False)
    self.assertAnswer(other != DroppedEntryCell(), False)

  def test_made(self) -> None:
    """What a new DroppedEntryCell answers."""
    one, other = self.one, self.other
    #  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell()
    made = DroppedEntryCell()
    #  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell(int row, int
    #      column)
    made = DroppedEntryCell(2, 3)
    made = DroppedEntryCell(3, 5)
    made = DroppedEntryCell(2)
    #  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell(const
    #      QRangeModelDetails::DroppedEntryCell &other)
    made = DroppedEntryCell(other)
    made = DroppedEntryCell(one)
