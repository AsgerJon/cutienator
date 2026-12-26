"""
TestConnectionStorage asks each function of ConnectionStorage what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore.QRangeModelDetails import ConnectionStorage

from tests.charon_test import CharonTest


class TestConnectionStorage(CharonTest):
  """The functions of ConnectionStorage."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = ConnectionStorage()
    self.other = ConnectionStorage()

  def test_made(self) -> None:
    """What a new ConnectionStorage answers."""
    one, other = self.one, self.other
    #  QRangeModelDetails::ConnectionStorage::ConnectionStorage()
    made = ConnectionStorage()
    #  QRangeModelDetails::ConnectionStorage::ConnectionStorage(const
    #      QRangeModelDetails::ConnectionStorage &other)
    made = ConnectionStorage(other)
    made = ConnectionStorage(one)
