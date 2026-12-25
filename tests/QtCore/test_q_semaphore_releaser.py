"""
TestQSemaphoreReleaser asks each function of QSemaphoreReleaser what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QSemaphoreReleaser

from tests.charon_test import CharonTest


class TestQSemaphoreReleaser(CharonTest):
  """The functions of QSemaphoreReleaser."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSemaphoreReleaser()
    self.other = QSemaphoreReleaser()

  def test_made(self) -> None:
    """What a new QSemaphoreReleaser answers."""
    #  QSemaphoreReleaser::QSemaphoreReleaser()
    made = QSemaphoreReleaser()
