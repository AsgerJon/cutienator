"""
TestQOpcUaHistoryReadResponse asks each function of QOpcUaHistoryReadResponse
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaHistoryReadResponse

from tests.charon_test import CharonTest


class TestQOpcUaHistoryReadResponse(CharonTest):
  """The functions of QOpcUaHistoryReadResponse."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaHistoryReadResponse::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QOpcUaHistoryReadResponse.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QOpcUaHistoryReadResponse.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QOpcUaHistoryReadResponse.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaHistoryReadResponse.tr('Hello World', 'abcdefgh'),
        'Hello World')
