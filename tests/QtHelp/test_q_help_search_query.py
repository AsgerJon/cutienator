"""
TestQHelpSearchQuery asks each function of QHelpSearchQuery what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QStringList
from cutienator.QtHelp import QHelpSearchQuery
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHelpSearchQuery(CharonTest):
  """The functions of QHelpSearchQuery."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHelpSearchQuery(
        QHelpSearchQuery.FieldName.FUZZY,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.other = QHelpSearchQuery()

  def test_made(self) -> None:
    """What a new QHelpSearchQuery answers."""
    one, other = self.one, self.other
    #  QHelpSearchQuery::QHelpSearchQuery()
    made = QHelpSearchQuery()
    #  QHelpSearchQuery::QHelpSearchQuery(FieldName field, const QStringList
    #      &wordList_)
    made = QHelpSearchQuery(
        QHelpSearchQuery.FieldName.FUZZY,
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    made = QHelpSearchQuery(
        QHelpSearchQuery.FieldName.ATLEAST,
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    #  QHelpSearchQuery::QHelpSearchQuery(const QHelpSearchQuery &other)
    made = QHelpSearchQuery(other)
    made = QHelpSearchQuery(one)
