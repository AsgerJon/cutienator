"""
Testqoutputrange asks each function of qoutputrange what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSensors import qoutputrange

from tests.charon_test import CharonTest


class Testqoutputrange(CharonTest):
  """The functions of qoutputrange."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = qoutputrange()
    self.other = qoutputrange()

  def test_made(self) -> None:
    """What a new qoutputrange answers."""
    one, other = self.one, self.other
    #  qoutputrange::qoutputrange()
    made = qoutputrange()
    #  qoutputrange::qoutputrange(const qoutputrange &other)
    made = qoutputrange(other)
    made = qoutputrange(one)
