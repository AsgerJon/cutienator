"""
TestQAbstractSocket asks each function of QAbstractSocket what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtNetwork import QAbstractSocket

from tests.charon_test import CharonTest


class TestQAbstractSocket(CharonTest):
  """The functions of QAbstractSocket."""


  def test_made(self) -> None:
    """What a new QAbstractSocket answers."""
    #  QAbstractSocket::QAbstractSocket(SocketType socketType, QObject
    #      *parent)
    parent3 = QObject()
    QAbstractSocket(QAbstractSocket.SocketType.UdpSocket, parent3)
    parent4 = QObject()
    QAbstractSocket(QAbstractSocket.SocketType.UnknownSocketType, parent4)
