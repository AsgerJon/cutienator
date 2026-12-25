"""
TestQQmlContext asks each function of QQmlContext what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtQml import QQmlContext

from tests.charon_test import CharonTest


class TestQQmlContext(CharonTest):
  """The functions of QQmlContext."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QQmlContext::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QQmlContext.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QQmlContext.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlContext.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlContext.tr('Hello World', 'abcdefgh'), 'Hello World')
