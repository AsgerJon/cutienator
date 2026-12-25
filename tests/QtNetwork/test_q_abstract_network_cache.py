"""
TestQAbstractNetworkCache asks each function of QAbstractNetworkCache what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtNetwork import QAbstractNetworkCache

from tests.charon_test import CharonTest


class TestQAbstractNetworkCache(CharonTest):
  """The functions of QAbstractNetworkCache."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractNetworkCache::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractNetworkCache.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractNetworkCache.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractNetworkCache.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractNetworkCache.tr('Hello World', 'abcdefgh'), 'Hello World')
