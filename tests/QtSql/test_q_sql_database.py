"""
TestQSqlDatabase asks each function of QSqlDatabase what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtSql import QSql, QSqlDatabase

from tests.charon_test import CharonTest


class TestQSqlDatabase(CharonTest):
  """The functions of QSqlDatabase."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSqlDatabase()
    self.other = QSqlDatabase()

  def test_database_name(self) -> None:
    """What 'databaseName' answers."""
    one, other = self.one, self.other
    #  QString QSqlDatabase::databaseName() const
    self.assertAnswer(one.databaseName(), '')
    self.assertAnswer(other.databaseName(), '')

  def test_user_name(self) -> None:
    """What 'userName' answers."""
    one, other = self.one, self.other
    #  QString QSqlDatabase::userName() const
    self.assertAnswer(one.userName(), '')
    self.assertAnswer(other.userName(), '')

  def test_password(self) -> None:
    """What 'password' answers."""
    one, other = self.one, self.other
    #  QString QSqlDatabase::password() const
    self.assertAnswer(one.password(), '')
    self.assertAnswer(other.password(), '')

  def test_host_name(self) -> None:
    """What 'hostName' answers."""
    one, other = self.one, self.other
    #  QString QSqlDatabase::hostName() const
    self.assertAnswer(one.hostName(), '')
    self.assertAnswer(other.hostName(), '')

  def test_port(self) -> None:
    """What 'port' answers."""
    one, other = self.one, self.other
    #  int QSqlDatabase::port() const
    self.assertAnswer(one.port(), -1)
    self.assertAnswer(other.port(), -1)

  def test_connect_options(self) -> None:
    """What 'connectOptions' answers."""
    one, other = self.one, self.other
    #  QString QSqlDatabase::connectOptions() const
    self.assertAnswer(one.connectOptions(), '')
    self.assertAnswer(other.connectOptions(), '')

  def test_numerical_precision_policy(self) -> None:
    """What 'numericalPrecisionPolicy' answers."""
    one, other = self.one, self.other
    #  QSql::NumericalPrecisionPolicy
    #      QSqlDatabase::numericalPrecisionPolicy() const
    self.assertAnswer(
        one.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)
    self.assertAnswer(
        other.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)

  def test_set_database_name(self) -> None:
    """What 'setDatabaseName' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setDatabaseName(const QString &name)
    one.setDatabaseName('Hello World')
    other.setDatabaseName('abcdefgh')

  def test_set_user_name(self) -> None:
    """What 'setUserName' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setUserName(const QString &name)
    one.setUserName('Hello World')
    other.setUserName('abcdefgh')

  def test_set_password(self) -> None:
    """What 'setPassword' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setPassword(const QString &password)
    one.setPassword('Hello World')
    other.setPassword('abcdefgh')

  def test_set_host_name(self) -> None:
    """What 'setHostName' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setHostName(const QString &host)
    one.setHostName('Hello World')
    other.setHostName('abcdefgh')

  def test_set_port(self) -> None:
    """What 'setPort' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setPort(int p)
    one.setPort(2)
    other.setPort(3)

  def test_set_connect_options(self) -> None:
    """What 'setConnectOptions' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setConnectOptions(const QString &options)
    one.setConnectOptions('Hello World')
    other.setConnectOptions('abcdefgh')
    one.setConnectOptions()

  def test_set_numerical_precision_policy(self) -> None:
    """What 'setNumericalPrecisionPolicy' answers."""
    one, other = self.one, self.other
    #  void QSqlDatabase::setNumericalPrecisionPolicy(QSql::NumericalPrecisio
    #      nPolicy precisionPolicy)
    one.setNumericalPrecisionPolicy(
        QSql.NumericalPrecisionPolicy.LowPrecisionInt32)
    self.assertAnswer(
        one.numericalPrecisionPolicy(),
        QSql.NumericalPrecisionPolicy.LowPrecisionInt32)
    other.setNumericalPrecisionPolicy(
        QSql.NumericalPrecisionPolicy.LowPrecisionDouble)

  def test_made(self) -> None:
    """What a new QSqlDatabase answers."""
    one, other = self.one, self.other
    #  QSqlDatabase::QSqlDatabase()
    made = QSqlDatabase()
    #  QSqlDatabase::QSqlDatabase(const QSqlDatabase &other)
    made = QSqlDatabase(other)
    made = QSqlDatabase(one)
    #  QSqlDatabase::QSqlDatabase(const QString &type)
    made = QSqlDatabase('Hello World')
