"""
TestQNodeIdTypePair asks each function of QNodeIdTypePair what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNodeIdTypePair
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQNodeIdTypePair(CharonTest):
  """The functions of QNodeIdTypePair."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNodeIdTypePair()
    self.other = QNodeIdTypePair()

  def test_made(self) -> None:
    """What a new QNodeIdTypePair answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair()
    made = QNodeIdTypePair()
    #  Qt3DCore::QNodeIdTypePair::QNodeIdTypePair(const
    #      Qt3DCore::QNodeIdTypePair &other)
    made = QNodeIdTypePair(other)
    made = QNodeIdTypePair(one)
