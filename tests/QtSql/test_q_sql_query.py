"""
TestQSqlQuery asks each function of QSqlQuery what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSql import QSql, QSqlQuery

from tests.charon_test import CharonTest


class TestQSqlQuery(CharonTest):
  """The functions of QSqlQuery."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlQuery()
    self.other = QSqlQuery()

  def test_is_forward_only(self) -> None:
    """What 'isForwardOnly' answers."""
    one, other = self.one, self.other
    #  bool QSqlQuery::isForwardOnly() const
    self.assertAnswer(one.isForwardOnly(), False)
    self.assertAnswer(other.isForwardOnly(), False)

  def test_numerical_precision_policy(self) -> None:
    """What 'numericalPrecisionPolicy' answers."""
    one, other = self.one, self.other
    #  QSql::NumericalPrecisionPolicy QSqlQuery::numericalPrecisionPolicy()
    #      const
    self.assertAnswer(
        one.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)
    self.assertAnswer(
        other.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)

  def test_is_positional_binding_enabled(self) -> None:
    """What 'isPositionalBindingEnabled' answers."""
    one, other = self.one, self.other
    #  bool QSqlQuery::isPositionalBindingEnabled() const
    self.assertAnswer(one.isPositionalBindingEnabled(), True)
    self.assertAnswer(other.isPositionalBindingEnabled(), True)

  def test_set_forward_only(self) -> None:
    """What 'setForwardOnly' answers."""
    one, other = self.one, self.other
    #  void QSqlQuery::setForwardOnly(bool forward)
    one.setForwardOnly(True)
    other.setForwardOnly(False)

  def test_set_numerical_precision_policy(self) -> None:
    """What 'setNumericalPrecisionPolicy' answers."""
    one, other = self.one, self.other
    #  void
    #      QSqlQuery::setNumericalPrecisionPolicy(QSql::NumericalPrecisionPol
    #      icy precisionPolicy)
    one.setNumericalPrecisionPolicy(
        QSql.NumericalPrecisionPolicy.LowPrecisionInt32)
    self.assertAnswer(
        one.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionInt32)
    other.setNumericalPrecisionPolicy(
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)

  def test_set_positional_binding_enabled(self) -> None:
    """What 'setPositionalBindingEnabled' answers."""
    one, other = self.one, self.other
    #  void QSqlQuery::setPositionalBindingEnabled(bool enable)
    one.setPositionalBindingEnabled(True)
    other.setPositionalBindingEnabled(False)
    self.assertAnswer(other.isPositionalBindingEnabled(), False)

  def test_made(self) -> None:
    """What a new QSqlQuery answers."""
    one, other = self.one, self.other
    #  QSqlQuery::QSqlQuery(const QSqlQuery &other)
    made = QSqlQuery(other)
    made = QSqlQuery(one)
