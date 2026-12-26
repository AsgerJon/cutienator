"""
TestQOpcUaEventFilterResult asks each function of QOpcUaEventFilterResult
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtOpcUa import QOpcUa, QOpcUaContentFilterElementResult
from cutienator.QtOpcUa import QOpcUaEventFilterResult

from tests.charon_test import CharonTest


class TestQOpcUaEventFilterResult(CharonTest):
  """The functions of QOpcUaEventFilterResult."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaEventFilterResult()
    self.other = QOpcUaEventFilterResult()

  def test_is_good(self) -> None:
    """What 'isGood' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaEventFilterResult::isGood() const
    self.assertAnswer(one.isGood(), True)
    self.assertAnswer(other.isGood(), True)

  def test_where_clause_results(self) -> None:
    """What 'whereClauseResults' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaContentFilterElementResult>
    #      QOpcUaEventFilterResult::whereClauseResults() const
    self.assertEqual(len(one.whereClauseResults()), 0)
    self.assertEqual(len(other.whereClauseResults()), 0)

  def test_set_where_clause_results(self) -> None:
    """What 'setWhereClauseResults' answers."""
    one, other = self.one, self.other
    #  void QOpcUaEventFilterResult::setWhereClauseResults(const
    #      QList<QOpcUaContentFilterElementResult> &whereClauseResult)
    one.setWhereClauseResults(
        QList[QOpcUaContentFilterElementResult](
            [
                QOpcUaContentFilterElementResult(),
                QOpcUaContentFilterElementResult(),
                QOpcUaContentFilterElementResult()]))
    self.assertEqual(len(one.whereClauseResults()), 3)
    other.setWhereClauseResults(
        QList[QOpcUaContentFilterElementResult](
            [
                QOpcUaContentFilterElementResult(),
                QOpcUaContentFilterElementResult(),
                QOpcUaContentFilterElementResult()]))
    self.assertEqual(len(other.whereClauseResults()), 3)

  def test_made(self) -> None:
    """What a new QOpcUaEventFilterResult answers."""
    one, other = self.one, self.other
    #  QOpcUaEventFilterResult::QOpcUaEventFilterResult()
    made = QOpcUaEventFilterResult()
    #  QOpcUaEventFilterResult::QOpcUaEventFilterResult(const
    #      QOpcUaEventFilterResult &a0)
    made = QOpcUaEventFilterResult(other)
    made = QOpcUaEventFilterResult(one)

  def test_select_clause_results(self) -> None:
    """What 'selectClauseResults' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUa::UaStatusCode>
    #      QOpcUaEventFilterResult::selectClauseResults() const
    self.assertAnswer(
        one.selectClauseResults(), QList[QOpcUa.UaStatusCode]([]))
    self.assertAnswer(
        other.selectClauseResults(), QList[QOpcUa.UaStatusCode]([]))

  def test_select_clause_results_ref(self) -> None:
    """What 'selectClauseResultsRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUa::UaStatusCode>
    #      &QOpcUaEventFilterResult::selectClauseResultsRef()
    self.assertAnswer(
        one.selectClauseResultsRef(), QList[QOpcUa.UaStatusCode]([]))
    self.assertAnswer(
        other.selectClauseResultsRef(), QList[QOpcUa.UaStatusCode]([]))

  def test_where_clause_results_ref(self) -> None:
    """What 'whereClauseResultsRef' answers."""
    one, other = self.one, self.other
    #  QList<QOpcUaContentFilterElementResult>
    #      &QOpcUaEventFilterResult::whereClauseResultsRef()
    self.assertEqual(len(one.whereClauseResultsRef()), 0)
    self.assertEqual(len(other.whereClauseResultsRef()), 0)
