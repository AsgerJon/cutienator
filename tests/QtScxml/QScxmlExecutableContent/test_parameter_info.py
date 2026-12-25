"""
TestParameterInfo asks each function of ParameterInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml.QScxmlExecutableContent import ParameterInfo

from tests.charon_test import CharonTest


class TestParameterInfo(CharonTest):
  """The functions of ParameterInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ParameterInfo()
    self.other = ParameterInfo()

  def test_made(self) -> None:
    """What a new ParameterInfo answers."""
    one, other = self.one, self.other
    #  QScxmlExecutableContent::ParameterInfo::ParameterInfo()
    made = ParameterInfo()
    #  QScxmlExecutableContent::ParameterInfo::ParameterInfo(const
    #      QScxmlExecutableContent::ParameterInfo &other)
    made = ParameterInfo(other)
    made = ParameterInfo(one)
