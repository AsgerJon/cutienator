"""
TestAssignmentInfo asks each function of AssignmentInfo what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml.QScxmlExecutableContent import AssignmentInfo

from tests.charon_test import CharonTest


class TestAssignmentInfo(CharonTest):
  """The functions of AssignmentInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = AssignmentInfo()
    self.other = AssignmentInfo()

  def test_made(self) -> None:
    """What a new AssignmentInfo answers."""
    one, other = self.one, self.other
    #  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo()
    made = AssignmentInfo()
    #  QScxmlExecutableContent::AssignmentInfo::AssignmentInfo(const
    #      QScxmlExecutableContent::AssignmentInfo &other)
    made = AssignmentInfo(other)
    made = AssignmentInfo(one)
