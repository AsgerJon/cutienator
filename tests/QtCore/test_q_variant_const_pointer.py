"""
TestQVariantConstPointer asks each function of QVariantConstPointer what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant, QVariantConstPointer

from tests.charon_test import CharonTest


class TestQVariantConstPointer(CharonTest):
  """The functions of QVariantConstPointer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVariantConstPointer(QVariant(5))
    self.other = QVariantConstPointer(QVariant('12'))

  def test_made(self) -> None:
    """What a new QVariantConstPointer answers."""
    #  QVariantConstPointer::QVariantConstPointer(QVariant variant)
    made = QVariantConstPointer(QVariant(5))
    made = QVariantConstPointer(QVariant('12'))
