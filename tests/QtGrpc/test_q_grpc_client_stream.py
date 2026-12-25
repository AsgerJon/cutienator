"""
TestQGrpcClientStream asks each function of QGrpcClientStream what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGrpc import QGrpcClientStream

from tests.charon_test import CharonTest


class TestQGrpcClientStream(CharonTest):
  """The functions of QGrpcClientStream."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QGrpcClientStream::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QGrpcClientStream.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QGrpcClientStream.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QGrpcClientStream.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QGrpcClientStream.tr('Hello World', 'abcdefgh'), 'Hello World')
