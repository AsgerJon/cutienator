"""
TestQBrushDataPointerDeleter asks each function of QBrushDataPointerDeleter
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QBrushDataPointerDeleter, QGuiApplication

from tests.charon_test import CharonTest


class TestQBrushDataPointerDeleter(CharonTest):
  """The functions of QBrushDataPointerDeleter."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBrushDataPointerDeleter()
    self.other = QBrushDataPointerDeleter()

  def test_made(self) -> None:
    """What a new QBrushDataPointerDeleter answers."""
    one, other = self.one, self.other
    #  QBrushDataPointerDeleter::QBrushDataPointerDeleter()
    made = QBrushDataPointerDeleter()
    #  QBrushDataPointerDeleter::QBrushDataPointerDeleter(const
    #      QBrushDataPointerDeleter &other)
    made = QBrushDataPointerDeleter(other)
    made = QBrushDataPointerDeleter(one)
