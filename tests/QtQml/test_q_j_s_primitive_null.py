"""
TestQJSPrimitiveNull asks each function of QJSPrimitiveNull what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSPrimitiveNull

from tests.charon_test import CharonTest


class TestQJSPrimitiveNull(CharonTest):
  """The functions of QJSPrimitiveNull."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSPrimitiveNull()
    self.other = QJSPrimitiveNull()

  def test_made(self) -> None:
    """What a new QJSPrimitiveNull answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveNull::QJSPrimitiveNull()
    made = QJSPrimitiveNull()
    #  QJSPrimitiveNull::QJSPrimitiveNull(const QJSPrimitiveNull &other)
    made = QJSPrimitiveNull(other)
    made = QJSPrimitiveNull(one)
