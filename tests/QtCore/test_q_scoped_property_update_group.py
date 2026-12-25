"""
TestQScopedPropertyUpdateGroup asks each function of
QScopedPropertyUpdateGroup what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QScopedPropertyUpdateGroup

from tests.charon_test import CharonTest


class TestQScopedPropertyUpdateGroup(CharonTest):
  """The functions of QScopedPropertyUpdateGroup."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScopedPropertyUpdateGroup()
    self.other = QScopedPropertyUpdateGroup()

  def test_made(self) -> None:
    """What a new QScopedPropertyUpdateGroup answers."""
    #  QScopedPropertyUpdateGroup::QScopedPropertyUpdateGroup()
    made = QScopedPropertyUpdateGroup()
