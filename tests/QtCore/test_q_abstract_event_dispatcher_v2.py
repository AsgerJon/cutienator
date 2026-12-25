"""
TestQAbstractEventDispatcherV2 asks each function of
QAbstractEventDispatcherV2 what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractEventDispatcherV2

from tests.charon_test import CharonTest


class TestQAbstractEventDispatcherV2(CharonTest):
  """The functions of QAbstractEventDispatcherV2."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractEventDispatcherV2::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractEventDispatcherV2.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractEventDispatcherV2.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractEventDispatcherV2.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractEventDispatcherV2.tr('Hello World', 'abcdefgh'),
        'Hello World')
