"""
TestQCoapReply asks each function of QCoapReply what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCoap import QCoapReply

from tests.charon_test import CharonTest


class TestQCoapReply(CharonTest):
  """The functions of QCoapReply."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCoapReply::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCoapReply.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QCoapReply.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCoapReply.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCoapReply.tr('Hello World', 'abcdefgh'), 'Hello World')
