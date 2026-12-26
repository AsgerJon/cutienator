"""
TestQOpcUaGenericStructHandler asks each function of
QOpcUaGenericStructHandler what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaGenericStructHandler

from tests.charon_test import CharonTest


class TestQOpcUaGenericStructHandler(CharonTest):
  """The functions of QOpcUaGenericStructHandler."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaGenericStructHandler::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QOpcUaGenericStructHandler.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QOpcUaGenericStructHandler.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QOpcUaGenericStructHandler.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaGenericStructHandler.tr('Hello World', 'abcdefgh'),
        'Hello World')
