"""
TestResults works on the result of a database as a driver does, on one Qt
made and on one of a program. By hand: Qt alone makes the first.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QVariant
from cutienator.QtSql import QSql, QSqlDatabase, QSqlError, QSqlQuery
from cutienator.QtSql import QSqlRecord, QSqlResult

IN = QSql.ParamTypeFlag.In


class Rows(QSqlResult):
  """A result of a program: three rows that lie in Python."""

  rows = [[1, 'a'], [2, 'b'], [3, None]]

  def data(self, index: int) -> QVariant:
    """Gives one of the row it is at."""
    return QVariant(self.rows[self.at()][index])

  def isNull(self, index: int) -> bool:
    """Says whether there is nothing there."""
    return self.rows[self.at()][index] is None

  def reset(self, query: str) -> bool:
    """Takes a question."""
    self.setQuery(query)
    self.setSelect(True)
    self.setActive(True)
    self.setAt(QSql.Location.BeforeFirstRow.value)
    return True

  def fetch(self, index: int) -> bool:
    """Goes to a row."""
    if 0 <= index < len(self.rows):
      self.setAt(index)
      return True
    return False

  def fetchFirst(self) -> bool:
    """Goes to the first."""
    return self.fetch(0)

  def fetchLast(self) -> bool:
    """Goes to the last."""
    return self.fetch(len(self.rows) - 1)

  def size(self) -> int:
    """How many there are."""
    return len(self.rows)

  def numRowsAffected(self) -> int:
    """It changes none."""
    return 0


class TestResults(BaseTest):
  """QSqlResult."""

  @classmethod
  def setUpClass(cls) -> None:
    """A driver is a plugin, which needs an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A database in memory, with three rows."""
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      self.skipTest('there is no SQLite here')
    self.base = QSqlDatabase.addDatabase('QSQLITE', 'results')
    self.base.setDatabaseName(':memory:')
    self.assertTrue(self.base.open())
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec('create table t (n integer, w text)'))
    for number, word in ((1, 'a'), (2, 'b'), (3, None)):
      query.prepare('insert into t values (?, ?)')
      query.addBindValue(number)
      query.addBindValue(word)
      self.assertTrue(query.exec())

  def tearDown(self) -> None:
    """Lets it go."""
    self.base.close()
    self.base = None
    QSqlDatabase.removeDatabase('results')

  def column(self, one: QSqlResult) -> List[Any]:
    """Gives the words of all rows, from the first on."""
    out = []
    isThere = one.fetchFirst()
    while isThere:
      out.append(None if one.isNull(1) else one.data(1).value())
      isThere = one.fetchNext()
    return out

  def test_of_a_query(self) -> None:
    """The result a query stands on, read past the query."""
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec('select n, w from t order by n'))
    one = query.result()
    self.assertTrue(one.isActive())
    self.assertTrue(one.isSelect())
    self.assertFalse(one.isForwardOnly())
    self.assertFalse(one.isValid())
    self.assertEqual(one.lastQuery(), 'select n, w from t order by n')
    self.assertEqual(one.lastError().type(), QSqlError.ErrorType.NoError)
    self.assertIs(one.driver(), self.base.driver())
    self.assertEqual(self.column(one), ['a', 'b', None])
    self.assertTrue(one.fetch(1))
    self.assertTrue(one.isValid())
    self.assertEqual(one.at(), 1)
    self.assertEqual(one.data(0).value(), 2)
    self.assertTrue(one.fetchPrevious())
    self.assertEqual(one.at(), 0)
    self.assertTrue(one.fetchLast())
    self.assertEqual(one.at(), 2)
    self.assertFalse(one.fetchNext())
    self.assertEqual(one.size(), -1)
    self.assertEqual(one.record().count(), 2)
    self.assertEqual(one.record().fieldName(1), 'w')
    self.assertTrue(one.handle().isValid())
    self.assertFalse(one.nextResult())
    one.detachFromResultSet()
    self.assertTrue(one.reset('update t set w = \'c\' where n > 1'))
    self.assertFalse(one.isSelect())
    self.assertEqual(one.numRowsAffected(), 2)
    self.assertTrue(one.reset('insert into t values (9, \'z\')'))
    self.assertEqual(one.lastInsertId().value(), 4)
    self.assertFalse(one.reset('no such thing'))
    self.assertEqual(
        one.lastError().type(), QSqlError.ErrorType.StatementError)

  def test_values_bound(self) -> None:
    """Handed over by their place, and by a name."""
    query = QSqlQuery(self.base)
    one = query.result()
    self.assertTrue(one.prepare('select w from t where n = ? or n = ?'))
    one.addBindValue(QVariant(1), IN)
    one.addBindValue(QVariant(7), IN)
    one.bindValue(1, QVariant(2), IN)
    self.assertEqual(one.boundValueCount(), 2)
    self.assertEqual([each.value() for each in one.boundValues()], [1, 2])
    self.assertEqual(one.boundValue(1).value(), 2)
    self.assertEqual(one.bindValueType(0), IN)
    self.assertEqual(
        one.bindingSyntax(), QSqlResult.BindingSyntax.PositionalBinding)
    self.assertFalse(one.hasOutValues())
    self.assertTrue(one.exec())
    self.assertTrue(one.fetchFirst())
    self.assertEqual(one.data(0).value(), 'a')
    one.resetBindCount()
    one.addBindValue(QVariant(3), IN)
    self.assertEqual(one.boundValue(0).value(), 3)
    one.clear()
    self.assertEqual(one.boundValueCount(), 0)
    self.assertTrue(one.savePrepare('select w from t where n = :number'))
    one.bindValue(':number', QVariant(2), IN)
    self.assertEqual([*one.boundValueNames()], [':number'])
    self.assertEqual(one.boundValueName(0), ':number')
    self.assertEqual(one.boundValue(':number').value(), 2)
    self.assertEqual(one.bindValueType(':number'), IN)
    self.assertEqual(
        one.bindingSyntax(), QSqlResult.BindingSyntax.NamedBinding)
    self.assertTrue(one.exec())
    self.assertTrue(one.fetchFirst())
    self.assertEqual(one.data(0).value(), 'b')
    self.assertTrue(one.savePrepare('select n from t where w = :word'))
    self.assertEqual([*one.boundValueNames()], [':word'])
    self.assertEqual(one.executedQuery(), 'select n from t where w = :word')

  def test_settings(self) -> None:
    """What a driver sets, read back, on both."""
    query = QSqlQuery(self.base)
    own = Rows(self.base.driver())
    precision = QSql.NumericalPrecisionPolicy
    for one in (query.result(), own):
      with self.subTest(one=type(one).__name__):
        for value in (precision.LowPrecisionInt32,
                      precision.LowPrecisionDouble):
          one.setNumericalPrecisionPolicy(value)
          self.assertEqual(one.numericalPrecisionPolicy(), value)
        for name in ('Active', 'ForwardOnly', 'Select',
                     'PositionalBindingEnabled'):
          for value in (True, False):
            getattr(one, 'set' + name)(value)
            self.assertIs(getattr(one, 'is' + name)(), value, name)
        one.setAt(2)
        self.assertEqual(one.at(), 2)
        one.setQuery('select 1')
        self.assertEqual(one.lastQuery(), 'select 1')
        one.setLastError(QSqlError(
            'mine', 'yours', QSqlError.ErrorType.UnknownError))
        self.assertEqual(one.lastError().driverText(), 'mine')

  def test_of_a_program(self) -> None:
    """Rows that lie in Python, walked through by Qt's own functions."""
    one = Rows(self.base.driver())
    self.assertFalse(one.isActive())
    query = QSqlQuery(one)
    self.assertTrue(query.exec('anything'))
    self.assertTrue(query.isActive())
    self.assertTrue(query.isSelect())
    #  The driver says that it knows no size, and nobody is asked then.
    self.assertEqual(query.size(), -1)
    self.assertEqual(one.size(), 3)
    found = []
    while query.next():
      found.append((query.value(0), query.isNull(1)))
    self.assertEqual(found, [(1, False), (2, False), (3, True)])
    self.assertTrue(query.seek(1))
    self.assertEqual(query.value(1), 'b')
    self.assertTrue(query.previous())
    self.assertEqual(query.value(1), 'a')
    self.assertEqual(one.record(), QSqlRecord())
    self.assertFalse(one.lastInsertId().isValid())
    self.assertFalse(one.handle().isValid())
    self.assertFalse(one.nextResult())
    self.assertEqual(query.lastQuery(), 'anything')
    self.assertEqual(self.column(one), ['a', 'b', None])
