"""
TestQScopedPointerPodDeleter asks each function of QScopedPointerPodDeleter
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QScopedPointerPodDeleter

from tests.charon_test import CharonTest


class TestQScopedPointerPodDeleter(CharonTest):
  """The functions of QScopedPointerPodDeleter."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScopedPointerPodDeleter()
    self.other = QScopedPointerPodDeleter()

  def test_made(self) -> None:
    """What a new QScopedPointerPodDeleter answers."""
    one, other = self.one, self.other
    #  QScopedPointerPodDeleter::QScopedPointerPodDeleter()
    made = QScopedPointerPodDeleter()
    #  QScopedPointerPodDeleter::QScopedPointerPodDeleter(const
    #      QScopedPointerPodDeleter &other)
    made = QScopedPointerPodDeleter(other)
    made = QScopedPointerPodDeleter(one)
