"""
TestQModbusTcpClient asks each function of QModbusTcpClient what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSerialBus import QModbusTcpClient

from tests.charon_test import CharonTest


class TestQModbusTcpClient(CharonTest):
  """The functions of QModbusTcpClient."""


  def test_made(self) -> None:
    """What a new QModbusTcpClient answers."""
    #  QModbusTcpClient::QModbusTcpClient(QObject *parent)
    parent = QObject()
    QModbusTcpClient(parent)
    parent2 = QObject()
    QModbusTcpClient(parent2)
