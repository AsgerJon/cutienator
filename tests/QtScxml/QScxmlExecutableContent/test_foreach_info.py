"""
TestForeachInfo asks each function of ForeachInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml.QScxmlExecutableContent import ForeachInfo

from tests.charon_test import CharonTest


class TestForeachInfo(CharonTest):
  """The functions of ForeachInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ForeachInfo()
    self.other = ForeachInfo()

  def test_made(self) -> None:
    """What a new ForeachInfo answers."""
    one, other = self.one, self.other
    #  QScxmlExecutableContent::ForeachInfo::ForeachInfo()
    made = ForeachInfo()
    #  QScxmlExecutableContent::ForeachInfo::ForeachInfo(const
    #      QScxmlExecutableContent::ForeachInfo &other)
    made = ForeachInfo(other)
    made = ForeachInfo(one)
