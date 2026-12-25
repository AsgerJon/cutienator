"""
TestQAbstractEventDispatcher asks each function of QAbstractEventDispatcher
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractEventDispatcher

from tests.charon_test import CharonTest


class TestQAbstractEventDispatcher(CharonTest):
  """The functions of QAbstractEventDispatcher."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractEventDispatcher::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QAbstractEventDispatcher.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractEventDispatcher.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractEventDispatcher.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractEventDispatcher.tr('Hello World', 'abcdefgh'),
        'Hello World')
