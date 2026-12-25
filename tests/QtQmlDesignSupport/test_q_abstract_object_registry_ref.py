"""
TestQAbstractObjectRegistryRef asks each function of
QAbstractObjectRegistryRef what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication
from cutienator.QtQmlDesignSupport import QAbstractObjectRegistryRef

from tests.charon_test import CharonTest


class TestQAbstractObjectRegistryRef(CharonTest):
  """The functions of QAbstractObjectRegistryRef."""

  __needed_application__ = QCoreApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractObjectRegistryRef::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractObjectRegistryRef.tr('Hello World', 'abcdefgh'),
        'Hello World')
