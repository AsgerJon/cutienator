"""
TestQModbusRtuSerialServer asks each function of QModbusRtuSerialServer what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSerialBus import QModbusRtuSerialServer

from tests.charon_test import CharonTest


class TestQModbusRtuSerialServer(CharonTest):
  """The functions of QModbusRtuSerialServer."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusRtuSerialServer()
    self.other = QModbusRtuSerialServer()

  def test_inter_frame_delay(self) -> None:
    """What 'interFrameDelay' answers."""
    one, other = self.one, self.other
    #  int QModbusRtuSerialServer::interFrameDelay() const
    self.assertAnswer(one.interFrameDelay(), 2000)
    self.assertAnswer(other.interFrameDelay(), 2000)

  def test_set_inter_frame_delay(self) -> None:
    """What 'setInterFrameDelay' answers."""
    one, other = self.one, self.other
    #  void QModbusRtuSerialServer::setInterFrameDelay(int microseconds)
    one.setInterFrameDelay(2)
    other.setInterFrameDelay(3)

  def test_made(self) -> None:
    """What a new QModbusRtuSerialServer answers."""
    #  QModbusRtuSerialServer::QModbusRtuSerialServer(QObject *parent)
    parent = QObject()
    made = QModbusRtuSerialServer(parent)
    parent2 = QObject()
    made = QModbusRtuSerialServer(parent2)
    made = QModbusRtuSerialServer()

class TestQModbusRtuSerialServerOfQt(TestQModbusRtuSerialServer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
