"""
TestQDebug asks each function of QDebug what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QDebug

from tests.charon_test import CharonTest


class TestQDebug(CharonTest):
  """The functions of QDebug."""


  def test_made(self) -> None:
    """What a new QDebug answers."""
    #  QDebug::QDebug(QIODevice *device)
    device5 = QBuffer()
    QDebug(device5)
    device6 = QBuffer()
    QDebug(device6)
    #  QDebug::QDebug(QByteArray *bytes)
    bytes = QByteArray(b'Hello World')
    QDebug(bytes)
    self.assertAnswer(bytes, QByteArray(b'Hello World'))
    bytes = QByteArray(b'abcdefgh')
    QDebug(bytes)
    self.assertAnswer(bytes, QByteArray(b'abcdefgh'))
