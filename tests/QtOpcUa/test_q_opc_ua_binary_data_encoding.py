"""
TestQOpcUaBinaryDataEncoding asks each function of QOpcUaBinaryDataEncoding
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtOpcUa import QOpcUaBinaryDataEncoding

from tests.charon_test import CharonTest


class TestQOpcUaBinaryDataEncoding(CharonTest):
  """The functions of QOpcUaBinaryDataEncoding."""


  def test_made(self) -> None:
    """What a new QOpcUaBinaryDataEncoding answers."""
    #  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QByteArray *buffer)
    buffer = QByteArray(b'Hello World')
    QOpcUaBinaryDataEncoding(buffer)
    self.assertAnswer(buffer, QByteArray(b'Hello World'))
    buffer = QByteArray(b'abcdefgh')
    QOpcUaBinaryDataEncoding(buffer)
    self.assertAnswer(buffer, QByteArray(b'abcdefgh'))
