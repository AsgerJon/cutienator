"""
TestQStringConverterBase asks each function of QStringConverterBase what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringConverterBase

from tests.charon_test import CharonTest


class TestQStringConverterBase(CharonTest):
  """The functions of QStringConverterBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStringConverterBase()
    self.other = QStringConverterBase()

  def test_made(self) -> None:
    """What a new QStringConverterBase answers."""
    #  QStringConverterBase::QStringConverterBase()
    made = QStringConverterBase()
