"""
TestQBluetoothPermission asks each function of QBluetoothPermission what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBluetoothPermission

from tests.charon_test import CharonTest


class TestQBluetoothPermission(CharonTest):
  """The functions of QBluetoothPermission."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBluetoothPermission()
    self.other = QBluetoothPermission()

  def test_communication_modes(self) -> None:
    """What 'communicationModes' answers."""
    one, other = self.one, self.other
    #  CommunicationModes QBluetoothPermission::communicationModes() const
    self.assertAnswer(
        one.communicationModes(),
        QBluetoothPermission.CommunicationModes.Default)
    self.assertAnswer(
        other.communicationModes(),
        QBluetoothPermission.CommunicationModes.Default)

  def test_set_communication_modes(self) -> None:
    """What 'setCommunicationModes' answers."""
    one, other = self.one, self.other
    #  void QBluetoothPermission::setCommunicationModes(CommunicationModes
    #      modes)
    one.setCommunicationModes(QBluetoothPermission.CommunicationModes.Access)
    self.assertAnswer(
        one.communicationModes(),
        QBluetoothPermission.CommunicationModes.Access)
    other.setCommunicationModes(
        QBluetoothPermission.CommunicationModes.Default)

  def test_made(self) -> None:
    """What a new QBluetoothPermission answers."""
    one, other = self.one, self.other
    #  QBluetoothPermission::QBluetoothPermission()
    made = QBluetoothPermission()
    #  QBluetoothPermission::QBluetoothPermission(const QBluetoothPermission
    #      &other)
    made = QBluetoothPermission(other)
    made = QBluetoothPermission(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QBluetoothPermission::swap(QBluetoothPermission &other)
    one.swap(other)
    other.swap(one)
