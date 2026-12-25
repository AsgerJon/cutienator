"""
TestQAbstractItemModelReplica asks each function of QAbstractItemModelReplica
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtRemoteObjects import QAbstractItemModelReplica

from tests.charon_test import CharonTest


class TestQAbstractItemModelReplica(CharonTest):
  """The functions of QAbstractItemModelReplica."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractItemModelReplica::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractItemModelReplica.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractItemModelReplica.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractItemModelReplica.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractItemModelReplica.tr('Hello World', 'abcdefgh'),
        'Hello World')
