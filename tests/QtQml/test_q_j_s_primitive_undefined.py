"""
TestQJSPrimitiveUndefined asks each function of QJSPrimitiveUndefined what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QJSPrimitiveUndefined

from tests.charon_test import CharonTest


class TestQJSPrimitiveUndefined(CharonTest):
  """The functions of QJSPrimitiveUndefined."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QJSPrimitiveUndefined()
    self.other = QJSPrimitiveUndefined()

  def test_made(self) -> None:
    """What a new QJSPrimitiveUndefined answers."""
    one, other = self.one, self.other
    #  QJSPrimitiveUndefined::QJSPrimitiveUndefined()
    made = QJSPrimitiveUndefined()
    #  QJSPrimitiveUndefined::QJSPrimitiveUndefined(const
    #      QJSPrimitiveUndefined &other)
    made = QJSPrimitiveUndefined(other)
    made = QJSPrimitiveUndefined(one)
