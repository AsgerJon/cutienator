"""
TestQScxmlStaticScxmlServiceFactory asks each function of
QScxmlStaticScxmlServiceFactory what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtScxml import QScxmlStaticScxmlServiceFactory

from tests.charon_test import CharonTest


class TestQScxmlStaticScxmlServiceFactory(CharonTest):
  """The functions of QScxmlStaticScxmlServiceFactory."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QScxmlStaticScxmlServiceFactory::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QScxmlStaticScxmlServiceFactory.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QScxmlStaticScxmlServiceFactory.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QScxmlStaticScxmlServiceFactory.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QScxmlStaticScxmlServiceFactory.tr('Hello World', 'abcdefgh'),
        'Hello World')
