"""
TestQModbusRtuSerialClient asks each function of QModbusRtuSerialClient what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtSerialBus import QModbusRtuSerialClient

from tests.charon_test import CharonTest


class TestQModbusRtuSerialClient(CharonTest):
  """The functions of QModbusRtuSerialClient."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QModbusRtuSerialClient()
    self.other = QModbusRtuSerialClient()

  def test_inter_frame_delay(self) -> None:
    """What 'interFrameDelay' answers."""
    one, other = self.one, self.other
    #  int QModbusRtuSerialClient::interFrameDelay() const
    self.assertAnswer(one.interFrameDelay(), 2000)
    self.assertAnswer(other.interFrameDelay(), 2000)

  def test_turnaround_delay(self) -> None:
    """What 'turnaroundDelay' answers."""
    one, other = self.one, self.other
    #  int QModbusRtuSerialClient::turnaroundDelay() const
    self.assertAnswer(one.turnaroundDelay(), 100)
    self.assertAnswer(other.turnaroundDelay(), 100)

  def test_set_inter_frame_delay(self) -> None:
    """What 'setInterFrameDelay' answers."""
    one, other = self.one, self.other
    #  void QModbusRtuSerialClient::setInterFrameDelay(int microseconds)
    one.setInterFrameDelay(2)
    other.setInterFrameDelay(3)

  def test_set_turnaround_delay(self) -> None:
    """What 'setTurnaroundDelay' answers."""
    one, other = self.one, self.other
    #  void QModbusRtuSerialClient::setTurnaroundDelay(int turnaroundDelay)
    one.setTurnaroundDelay(2)
    self.assertAnswer(one.turnaroundDelay(), 2)
    other.setTurnaroundDelay(3)
    self.assertAnswer(other.turnaroundDelay(), 3)

  def test_made(self) -> None:
    """What a new QModbusRtuSerialClient answers."""
    #  QModbusRtuSerialClient::QModbusRtuSerialClient(QObject *parent)
    parent = QObject()
    made = QModbusRtuSerialClient(parent)
    parent2 = QObject()
    made = QModbusRtuSerialClient(parent2)
    made = QModbusRtuSerialClient()

class TestQModbusRtuSerialClientOfQt(TestQModbusRtuSerialClient):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
