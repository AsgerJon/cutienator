"""
TestQDBusPendingCallWatcher asks each function of QDBusPendingCallWatcher
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtDBus import QDBusPendingCallWatcher

from tests.charon_test import CharonTest


class TestQDBusPendingCallWatcher(CharonTest):
  """The functions of QDBusPendingCallWatcher."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QDBusPendingCallWatcher::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QDBusPendingCallWatcher.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QDBusPendingCallWatcher.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QDBusPendingCallWatcher.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QDBusPendingCallWatcher.tr('Hello World', 'abcdefgh'), 'Hello World')
