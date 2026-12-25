"""
TestInvokeInfo asks each function of InvokeInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml.QScxmlExecutableContent import InvokeInfo

from tests.charon_test import CharonTest


class TestInvokeInfo(CharonTest):
  """The functions of InvokeInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = InvokeInfo()
    self.other = InvokeInfo()

  def test_made(self) -> None:
    """What a new InvokeInfo answers."""
    one, other = self.one, self.other
    #  QScxmlExecutableContent::InvokeInfo::InvokeInfo()
    made = InvokeInfo()
    #  QScxmlExecutableContent::InvokeInfo::InvokeInfo(const
    #      QScxmlExecutableContent::InvokeInfo &other)
    made = InvokeInfo(other)
    made = InvokeInfo(one)
