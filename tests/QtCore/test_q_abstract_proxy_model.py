"""
TestQAbstractProxyModel asks each function of QAbstractProxyModel what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QAbstractProxyModel

from tests.charon_test import CharonTest


class TestQAbstractProxyModel(CharonTest):
  """The functions of QAbstractProxyModel."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractProxyModel::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractProxyModel.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractProxyModel.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractProxyModel.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractProxyModel.tr('Hello World', 'abcdefgh'), 'Hello World')
