"""
TestQUdpSocket asks each function of QUdpSocket what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QNetworkInterface, QUdpSocket

from tests.charon_test import CharonTest


class TestQUdpSocket(CharonTest):
  """The functions of QUdpSocket."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QUdpSocket()
    self.other = QUdpSocket()

  def test_multicast_interface(self) -> None:
    """What 'multicastInterface' answers."""
    one, other = self.one, self.other
    #  QNetworkInterface QUdpSocket::multicastInterface() const
    given = one.multicastInterface()
    self.assertIs(type(given), QNetworkInterface)
    given = other.multicastInterface()
    self.assertIs(type(given), QNetworkInterface)

  def test_made(self) -> None:
    """What a new QUdpSocket answers."""
    #  QUdpSocket::QUdpSocket(QObject *parent)
    parent = QObject()
    made = QUdpSocket(parent)
    parent2 = QObject()
    made = QUdpSocket(parent2)
    made = QUdpSocket()
