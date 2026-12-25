"""
TestQScxmlInvokableService asks each function of QScxmlInvokableService what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml import QScxmlInvokableService

from tests.charon_test import CharonTest


class TestQScxmlInvokableService(CharonTest):
  """The functions of QScxmlInvokableService."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScxmlInvokableService::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QScxmlInvokableService.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QScxmlInvokableService.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QScxmlInvokableService.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScxmlInvokableService.tr('Hello World', 'abcdefgh'), 'Hello World')
