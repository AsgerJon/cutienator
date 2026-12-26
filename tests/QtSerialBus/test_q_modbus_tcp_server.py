"""
TestQModbusTcpServer asks each function of QModbusTcpServer what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSerialBus import QModbusTcpServer

from tests.charon_test import CharonTest


class TestQModbusTcpServer(CharonTest):
  """The functions of QModbusTcpServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusTcpServer()
    self.other = QModbusTcpServer()

  def test_made(self) -> None:
    """What a new QModbusTcpServer answers."""
    #  QModbusTcpServer::QModbusTcpServer(QObject *parent)
    parent = QObject()
    made = QModbusTcpServer(parent)
    parent2 = QObject()
    made = QModbusTcpServer(parent2)
    made = QModbusTcpServer()

class TestQModbusTcpServerOfQt(TestQModbusTcpServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
