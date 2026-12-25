"""
TestQCborStreamWriter asks each function of QCborStreamWriter what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QByteArray, QCborStreamWriter

from tests.charon_test import CharonTest


class TestQCborStreamWriter(CharonTest):
  """The functions of QCborStreamWriter."""


  def test_made(self) -> None:
    """What a new QCborStreamWriter answers."""
    #  QCborStreamWriter::QCborStreamWriter(QIODevice *device)
    device3 = QBuffer()
    QCborStreamWriter(device3)
    device4 = QBuffer()
    QCborStreamWriter(device4)
    #  QCborStreamWriter::QCborStreamWriter(QByteArray *data)
    data = QByteArray(b'Hello World')
    QCborStreamWriter(data)
    self.assertAnswer(data, QByteArray(b'Hello World'))
    data = QByteArray(b'abcdefgh')
    QCborStreamWriter(data)
    self.assertAnswer(data, QByteArray(b'abcdefgh'))
