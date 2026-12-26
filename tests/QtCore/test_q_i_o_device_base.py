"""
TestQIODeviceBase asks each function of QIODeviceBase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QIODeviceBase

from tests.charon_test import CharonTest


class TestQIODeviceBase(CharonTest):
  """The functions of QIODeviceBase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QIODeviceBase()
    self.other = QIODeviceBase()

  def test_made(self) -> None:
    """What a new QIODeviceBase answers."""
    one, other = self.one, self.other
    #  QIODeviceBase::QIODeviceBase()
    made = QIODeviceBase()
    #  QIODeviceBase::QIODeviceBase(const QIODeviceBase &other)
    made = QIODeviceBase(other)
    made = QIODeviceBase(one)
