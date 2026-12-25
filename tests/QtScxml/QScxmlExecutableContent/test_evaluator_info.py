"""
TestEvaluatorInfo asks each function of EvaluatorInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml.QScxmlExecutableContent import EvaluatorInfo

from tests.charon_test import CharonTest


class TestEvaluatorInfo(CharonTest):
  """The functions of EvaluatorInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = EvaluatorInfo()
    self.other = EvaluatorInfo()

  def test_made(self) -> None:
    """What a new EvaluatorInfo answers."""
    one, other = self.one, self.other
    #  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo()
    made = EvaluatorInfo()
    #  QScxmlExecutableContent::EvaluatorInfo::EvaluatorInfo(const
    #      QScxmlExecutableContent::EvaluatorInfo &other)
    made = EvaluatorInfo(other)
    made = EvaluatorInfo(one)
