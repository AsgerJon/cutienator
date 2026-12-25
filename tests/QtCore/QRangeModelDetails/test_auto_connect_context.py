"""
TestAutoConnectContext asks each function of AutoConnectContext what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtCore.QRangeModelDetails import AutoConnectContext

from tests.charon_test import CharonTest


class TestAutoConnectContext(CharonTest):
  """The functions of AutoConnectContext."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = AutoConnectContext(QObject())
    self.other = AutoConnectContext(QObject())

  def test_made(self) -> None:
    """What a new AutoConnectContext answers."""
    #  QRangeModelDetails::AutoConnectContext::AutoConnectContext(QObject
    #      *parent)
    parent3 = QObject()
    made = AutoConnectContext(parent3)
    parent4 = QObject()
    made = AutoConnectContext(parent4)
