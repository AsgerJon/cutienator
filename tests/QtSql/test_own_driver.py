"""
TestOwnDriver has a program write its own SQL driver in Python: a table kept
in a list, which QSqlQuery reads as it would any other. By hand: what Qt asks
of a driver comes from QSqlQuery alone.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
from typing import Any, List

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QMetaType, QVariant
from cutienator.QtSql import QSql, QSqlDatabase, QSqlDriver, QSqlError
from cutienator.QtSql import QSqlField, QSqlQuery, QSqlRecord, QSqlResult

ROWS = [[1, 'one'], [2, 'two'], [3, None]]
NAME = 'test_own_driver'


class OwnResult(QSqlResult):
  """The rows of the list, or those with one number."""

  def __init__(self, driver: QSqlDriver) -> None:
    """No row yet."""
    super().__init__(driver)
    self.rows = []  # type: List[List[Any]]
    self.asked = []  # type: List[str]

  def reset(self, sqlquery: str) -> bool:
    """Takes 'all' and 'none'; anything else is an error."""
    self.asked.append(sqlquery)
    self.setQuery(sqlquery)
    if sqlquery not in ('all', 'none'):
      self.setLastError(QSqlError(
          'own', 'not known', QSqlError.ErrorType.StatementError))
      return False
    self.rows = ROWS if sqlquery == 'all' else []
    self.setSelect(True)
    self.setActive(True)
    self.setAt(QSql.Location.BeforeFirstRow.value)
    return True

  def prepare(self, query: str) -> bool:
    """Keeps the text."""
    self.setQuery(query)
    return True

  def exec(self) -> bool:
    """Gives the rows whose number was bound."""
    wanted = self.boundValue(0).toInt()[0]
    self.rows = [row for row in ROWS if row[0] == wanted]
    self.setSelect(True)
    self.setActive(True)
    self.setAt(QSql.Location.BeforeFirstRow.value)
    return True

  def data(self, i: int) -> QVariant:
    """One value of the row."""
    value = self.rows[self.at()][i]
    return QVariant() if value is None else QVariant(value)

  def isNull(self, i: int) -> bool:
    """Whether there is none."""
    return self.rows[self.at()][i] is None

  def fetch(self, i: int) -> bool:
    """Goes to a row."""
    if not 0 <= i < len(self.rows):
      return False
    self.setAt(i)
    return True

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
    """None was changed."""
    return 0

  def lastInsertId(self) -> QVariant:
    """A made-up one."""
    return QVariant(77)

  def record(self) -> QSqlRecord:
    """The names of the columns."""
    record = QSqlRecord()
    for name, kind in (('number', QMetaType.Type.Int),
                       ('word', QMetaType.Type.QString)):
      record.append(QSqlField(name, QMetaType(kind.value)))
    return record


class OwnDriver(QSqlDriver):
  """Opens for one password, and hands out OwnResult."""

  def __init__(self) -> None:
    """Keeps what it hands out."""
    super().__init__()
    self.results = []  # type: List[OwnResult]
    self.steps = []  # type: List[str]

  def hasFeature(self, f: QSqlDriver.DriverFeature) -> bool:
    """What it can do."""
    kind = QSqlDriver.DriverFeature
    return f in (kind.QuerySize, kind.Transactions, kind.LastInsertId,
                 kind.PreparedQueries, kind.PositionalPlaceholders)

  def open(self, db: str, user: str, password: str, host: str, port: int,
           connOpts: str) -> bool:
    """Opens for 'secret'."""
    isGood = password == 'secret'
    self.setOpen(isGood)
    self.setOpenError(not isGood)
    if not isGood:
      self.setLastError(QSqlError(
          'own', 'wrong word', QSqlError.ErrorType.ConnectionError))
    return isGood

  def close(self) -> None:
    """Closes it."""
    self.steps.append('close')
    self.setOpen(False)

  def createResult(self) -> QSqlResult:
    """One for a query."""
    self.results.append(OwnResult(self))
    return self.results[-1]

  def beginTransaction(self) -> bool:
    """Notes it."""
    self.steps.append('begin')
    return True

  def commitTransaction(self) -> bool:
    """Notes it."""
    self.steps.append('commit')
    return True

  def rollbackTransaction(self) -> bool:
    """Notes it."""
    self.steps.append('rollback')
    return True


class TestOwnDriver(BaseTest):
  """QSqlDriver and QSqlResult, written in Python."""

  @classmethod
  def setUpClass(cls) -> None:
    """The databases need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def setUp(self) -> None:
    """A database of the driver, opened."""
    super().setUp()
    self.driver = OwnDriver()
    self.db = QSqlDatabase.addDatabase(self.driver, NAME)
    self.assertIs(self.db.driver(), self.driver)
    self.db.setPassword('wrong')
    self.assertFalse(self.db.open())
    self.assertTrue(self.db.isOpenError())
    self.assertEqual(self.db.lastError().driverText(), 'own')
    self.db.setPassword('secret')
    self.assertTrue(self.db.open())
    self.assertTrue(self.db.isOpen())

  def tearDown(self) -> None:
    """Closes it again."""
    self.db.close()
    self.assertFalse(self.driver.isOpen())
    self.db = QSqlDatabase()
    QSqlDatabase.removeDatabase(NAME)
    super().tearDown()

  def test_read(self) -> None:
    """Forward, back, to a place, and past the end."""
    query = QSqlQuery(self.db)
    self.assertTrue(query.exec('all'), query.lastError().text())
    self.assertEqual(self.driver.results[-1].asked, ['all'])
    self.assertEqual(query.size(), 3)
    self.assertTrue(query.isSelect())
    seen = []
    while query.next():
      seen.append((query.value(0).toInt()[0], query.value('word').toString(),
                   query.isNull(1)))
    self.assertEqual(seen, [
        (1, 'one', False), (2, 'two', False), (3, '', True)])
    self.assertEqual(query.at(), QSql.Location.AfterLastRow.value)
    self.assertTrue(query.first())
    self.assertEqual(query.at(), 0)
    self.assertTrue(query.last())
    self.assertEqual(query.at(), 2)
    self.assertTrue(query.previous())
    self.assertEqual(query.value(1).toString(), 'two')
    self.assertTrue(query.seek(0))
    self.assertTrue(query.seek(1, True))
    self.assertEqual(query.at(), 1)
    self.assertFalse(query.seek(9))
    self.assertEqual(query.lastInsertId().toInt()[0], 77)
    self.assertEqual(query.record().fieldName(1), 'word')
    self.assertEqual(query.lastQuery(), 'all')

  def test_bound(self) -> None:
    """A number handed over apart from the text."""
    query = QSqlQuery(self.db)
    self.assertTrue(query.prepare('one of ?'))
    query.addBindValue(2)
    self.assertTrue(query.exec())
    self.assertTrue(query.next())
    self.assertEqual(query.value(1).toString(), 'two')
    self.assertFalse(query.next())
    query.bindValue(0, 9)
    self.assertEqual(query.boundValue(0).toInt()[0], 9)
    self.assertTrue(query.exec())
    self.assertFalse(query.next())
    result = self.driver.results[-1]
    self.assertEqual(result.boundValueCount(), 1)
    self.assertEqual(result.bindValueType(0), QSql.ParamType.In)

  def test_error(self) -> None:
    """What the driver says is wrong the query says."""
    query = QSqlQuery(self.db)
    self.assertFalse(query.exec('nonsense'))
    self.assertEqual(query.lastError().type(),
                     QSqlError.ErrorType.StatementError)
    self.assertEqual(query.lastError().driverText(), 'own')
    self.assertFalse(query.isActive())

  def test_all_or_nothing(self) -> None:
    """The steps of a transaction reach it."""
    self.assertTrue(self.db.transaction())
    self.assertTrue(self.db.commit())
    self.assertTrue(self.db.transaction())
    self.assertTrue(self.db.rollback())
    self.assertEqual(
        self.driver.steps, ['begin', 'commit', 'begin', 'rollback'])
