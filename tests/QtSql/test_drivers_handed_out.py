"""
TestDriversHandedOut asks the driver and the results Qt itself has made, has
a program hand out drivers under a name of its own, and lets a database go
to another thread. By hand: Charon leaves what works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import Any, List, Optional

from cutienator.QtCore import QCoreApplication, QLibraryInfo
from cutienator.QtCore import QPluginLoader, QThread, QVariant
from cutienator.QtSql import QSql, QSqlDatabase
from cutienator.QtSql import QSqlDatabaseDefaultConnectionName, QSqlDriver
from cutienator.QtSql import QSqlDriverCreatorBase, QSqlDriverPlugin
from cutienator.QtSql import QSqlError, QSqlQuery, QSqlResult

from tests.noted_test import NotedTest

NAME = 'test_drivers_handed_out'
MADE = NotedTest.noting(
    QSqlDriver, 'beginTransaction', 'commitTransaction',
    'rollbackTransaction', 'handle', 'subscribeToNotification',
    'unsubscribeFromNotification', 'subscribedToNotifications',
    'maximumIdentifierLength', 'cancelQuery', 'setOpen', 'setOpenError',
    'setLastError')
#  The largest number an 'int' of C++ holds: no limit at all.
LARGEST = 2 ** 31 - 1


class Bare(MADE):
  """A driver that writes no more than it must."""

  def hasFeature(self, feature: QSqlDriver.DriverFeature) -> bool:
    """It can do transactions."""
    return feature == QSqlDriver.DriverFeature.Transactions

  def open(self, name: str, user: str, password: str, host: str, port: int,
           options: str) -> bool:
    """Opens for everybody, and notes who came."""
    self.who = (name, user, password, host, port, options)
    self.setOpen(True)
    return True

  def close(self) -> None:
    """Closes it."""
    self.setOpen(False)

  def createResult(self) -> Optional[QSqlResult]:
    """It has none."""
    return None


class Creator(QSqlDriverCreatorBase):
  """Hands out drivers, and keeps them."""

  def __init__(self) -> None:
    """None yet."""
    super().__init__()
    self.made = []  # type: List[QSqlDriver]

  def createObject(self) -> QSqlDriver:
    """One more."""
    self.made.append(Bare())
    return self.made[-1]


class Plugin(QSqlDriverPlugin):
  """Hands out a driver for one word."""

  def create(self, key: str) -> Optional[QSqlDriver]:
    """Gives one for 'bare'."""
    self.key = key
    return Bare() if key == 'bare' else None


class Rows(QSqlResult):
  """Notes the values each run has."""

  def __init__(self, driver: Optional[QSqlDriver]) -> None:
    """None yet."""
    super().__init__(driver)
    self.runs = []  # type: List[Any]

  def exec(self) -> bool:
    """Notes them, and stops at a 9."""
    self.runs.append([each.value() for each in self.boundValues()])
    return self.runs[-1][0] != 9

  def data(self, index: int) -> QVariant:
    """It has no rows."""
    return QVariant()

  def isNull(self, index: int) -> bool:
    """It has no rows."""
    return True

  def reset(self, query: str) -> bool:
    """It has no rows."""
    return False

  def fetch(self, index: int) -> bool:
    """It has no rows."""
    return False

  def fetchFirst(self) -> bool:
    """It has no rows."""
    return False

  def fetchLast(self) -> bool:
    """It has no rows."""
    return False

  def size(self) -> int:
    """It has no rows."""
    return 0

  def numRowsAffected(self) -> int:
    """It has no rows."""
    return 0


class TestDriversHandedOut(NotedTest):
  """QSqlDriver, QSqlDatabase, QSqlDriverCreatorBase, QSqlResult."""

  @classmethod
  def setUpClass(cls) -> None:
    """The databases need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    #  Qt keeps it to the end, and has no function that takes it back.
    cls.creator = Creator()
    QSqlDatabase.registerSqlDriver('CHARON', cls.creator)

  def setUp(self) -> None:
    """A database in memory."""
    super().setUp()
    self.base = self.lite(NAME)
    self.assertTrue(self.base.open(), self.base.lastError().text())
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec('CREATE TABLE t (n INTEGER, w TEXT)'))

  def lite(self, name: str) -> QSqlDatabase:
    """Gives a database of SQLite in memory that is not open yet."""
    base = QSqlDatabase.addDatabase('QSQLITE', name)
    self.assertTrue(base.isValid(), 'Qt has no driver for SQLite')
    base.setDatabaseName(':memory:')
    self.addCleanup(self.leave, name)
    return base

  def leave(self, name: str) -> None:
    """Lets go of a database."""
    if name == NAME:
      self.base.close()
      self.base = QSqlDatabase()
    if QSqlDatabase.contains(name):
      QSqlDatabase.removeDatabase(name)

  def rows(self, words: str = 'SELECT * FROM t ORDER BY n') -> List[Any]:
    """Gives what the table holds."""
    query, out = QSqlQuery(self.base), []
    self.assertTrue(query.exec(words), query.lastError().text())
    while query.next():
      out.append(tuple(query.value(at).value()
                       for at in range(query.record().count())))
    return out

  def test_driver_of_qt(self) -> None:
    """The driver of SQLite, asked past the database."""
    driver = self.base.driver()
    self.assertTrue(driver.handle().isValid())
    self.assertEqual(driver.handle().typeName(), 'sqlite3*')
    for name in (QSqlDriver.IdentifierType.FieldName,
                 QSqlDriver.IdentifierType.TableName):
      self.assertEqual(driver.maximumIdentifierLength(name), LARGEST)
    self.assertFalse(driver.cancelQuery())
    self.assertFalse(driver.isOpenError())
    self.assertFalse(driver.lastError().isValid())
    policy = QSql.NumericalPrecisionPolicy
    for each in (policy.LowPrecisionInt32, policy.HighPrecision):
      driver.setNumericalPrecisionPolicy(each)
      self.assertEqual(driver.numericalPrecisionPolicy(), each)
    self.assertTrue(driver.beginTransaction())
    #  SQLite has no transaction within one.
    self.assertFalse(driver.beginTransaction())
    self.assertEqual(driver.lastError().type(),
                     QSqlError.ErrorType.TransactionError)
    self.rows("INSERT INTO t VALUES (1, 'gone')")
    self.assertTrue(driver.rollbackTransaction())
    self.assertEqual(self.rows(), [])
    self.assertTrue(driver.beginTransaction())
    self.rows("INSERT INTO t VALUES (2, 'kept')")
    self.assertTrue(driver.commitTransaction())
    self.assertFalse(driver.commitTransaction())
    self.assertEqual(self.rows(), [(2, 'kept')])

  def test_opened_by_hand(self) -> None:
    """What a database does with a driver, done without one."""
    base = QSqlDatabase('QSQLITE')
    self.assertTrue(base.isValid())
    self.assertEqual(base.driverName(), 'QSQLITE')
    self.assertEqual(base.connectionName(), '')
    driver = base.driver()
    self.assertFalse(driver.isOpen())
    self.assertFalse(driver.open('/no/such/folder/a.db', '', '', '', -1, ''))
    self.assertTrue(driver.isOpenError())
    self.assertEqual(driver.lastError().type(),
                     QSqlError.ErrorType.ConnectionError)
    self.assertTrue(driver.open(':memory:', '', '', '', -1, ''))
    self.assertTrue(driver.isOpen() and base.isOpen())
    self.assertFalse(driver.isOpenError())
    query = QSqlQuery(driver.createResult())
    self.assertIs(query.driver(), driver)
    self.assertTrue(query.exec('SELECT 5'), query.lastError().text())
    self.assertTrue(query.next())
    self.assertEqual(query.value(0).value(), 5)
    query.clear()
    driver.close()
    self.assertFalse(driver.isOpen() or base.isOpen())
    #  What its class tells the others, told by the program.
    driver.setLastError(QSqlError('mine', 'yours'))
    self.assertEqual(base.lastError().driverText(), 'mine')
    driver.setOpenError(True)
    self.assertTrue(base.isOpenError())
    driver.setOpen(True)
    self.assertTrue(base.isOpen())
    driver.setOpen(False)

  def test_told_of_rows(self) -> None:
    """Who has asked for it hears of each row of a table that changes."""
    driver, told = self.base.driver(), []
    driver.notification.connect(
        lambda name, source, value: told.append(
            (name, source, value.value())))
    self.assertEqual([*driver.subscribedToNotifications()], [])
    self.assertTrue(driver.subscribeToNotification('t'))
    self.assertFalse(driver.subscribeToNotification('t'))
    self.assertTrue(driver.subscribeToNotification('other'))
    self.assertEqual(
        [*driver.subscribedToNotifications()], ['t', 'other'])
    self.rows("INSERT INTO t VALUES (1, 'a')")
    self.rows("INSERT INTO t VALUES (2, 'b')")
    self.until(lambda: len(told) >= 2)
    source = QSqlDriver.NotificationSource
    self.assertEqual(told, [('t', source.UnknownSource, 1),
                            ('t', source.UnknownSource, 2)])
    self.assertFalse(driver.unsubscribeFromNotification('none'))
    self.assertTrue(driver.unsubscribeFromNotification('t'))
    self.assertEqual([*driver.subscribedToNotifications()], ['other'])

  def test_driver_of_a_program(self) -> None:
    """What a driver does that writes none of it: nothing."""
    one = Bare()
    for name in ('beginTransaction', 'commitTransaction',
                 'rollbackTransaction', 'cancelQuery'):
      self.assertIs(getattr(one, name)(), False, name)
      self.assertNoted(one, name, gives=False)
    self.assertFalse(one.handle().isValid())
    self.assertFalse(one.subscribeToNotification('t'))
    self.assertFalse(one.unsubscribeFromNotification('t'))
    self.assertEqual([*one.subscribedToNotifications()], [])
    kind = QSqlDriver.IdentifierType.TableName
    self.assertEqual(one.maximumIdentifierLength(kind), LARGEST)
    source = QSqlDriver.NotificationSource.OtherSource
    self.assertTold(one, 'notification', 't', source, QVariant(3))
    #  A database asks it, and gives what it says.
    del MADE.notes[:]
    base = QSqlDatabase(one)
    self.assertIs(base.driver(), one)
    self.assertFalse(base.transaction())
    self.assertNoted(one, 'beginTransaction', gives=False)
    self.assertFalse(base.isOpen())
    self.assertTrue(base.open('me', 'secret'))
    self.assertTrue(base.isOpen())
    self.assertEqual(one.who, ('', 'me', 'secret', '', -1, ''))
    self.assertEqual((base.userName(), base.password()), ('me', ''))
    self.assertFalse(base.commit())
    self.assertFalse(base.rollback())
    self.assertNoted(one, 'commitTransaction', gives=False)
    self.assertNoted(one, 'rollbackTransaction', gives=False)
    base.setNumericalPrecisionPolicy(
        QSql.NumericalPrecisionPolicy.HighPrecision)
    self.assertEqual(one.numericalPrecisionPolicy(),
                     QSql.NumericalPrecisionPolicy.HighPrecision)
    one.setLastError(QSqlError('mine', 'yours'))
    self.assertEqual(base.lastError().databaseText(), 'yours')
    one.setOpenError(True)
    self.assertTrue(base.isOpenError())
    self.assertFalse(base.isOpen())

  def test_handed_out_by_name(self) -> None:
    """A database asks for a driver by the name a program has given it."""
    self.assertIn('CHARON', [*QSqlDatabase.drivers()])
    self.assertTrue(QSqlDatabase.isDriverAvailable('CHARON'))
    before = len(self.creator.made)
    base = QSqlDatabase.addDatabase('CHARON', 'by name')
    self.assertEqual(len(self.creator.made), before + 1)
    self.assertIs(base.driver(), self.creator.made[-1])
    self.assertEqual(base.driverName(), 'CHARON')
    del base
    QSqlDatabase.removeDatabase('by name')
    plugin = Plugin()
    one = plugin.create('bare')
    self.assertIsInstance(one, Bare)
    self.assertIsNone(plugin.create('other'))
    self.assertEqual(plugin.key, 'other')

  def test_plugin_of_qt(self) -> None:
    """The plugin Qt loads its driver for SQLite from hands one out to
    who asks for it by its name."""
    place = os.path.join(QLibraryInfo.path(
        QLibraryInfo.LibraryPath.PluginsPath), 'sqldrivers')
    found = [os.path.join(place, name) for name in (
        'libqsqlite.so', 'libqsqlite.dylib', 'qsqlite.dll')
             if os.path.exists(os.path.join(place, name))]
    if not found:
      self.skipTest('the driver is no file of its own here')
    loader = QPluginLoader(found[0])
    plugin = loader.instance()
    self.assertIsInstance(plugin, QSqlDriverPlugin, loader.errorString())
    driver = plugin.create('QSQLITE')
    self.assertIsInstance(driver, QSqlDriver)
    self.assertEqual(driver.dbmsType(), QSqlDriver.DbmsType.SQLite)
    self.assertIsNone(plugin.create('other'))

  def test_cloned_by_name(self) -> None:
    """A second one like the first, by the name of the first."""
    self.base.setUserName('me')
    other = QSqlDatabase.cloneDatabase(NAME, 'second')
    self.addCleanup(self.leave, 'second')
    self.assertEqual(other.connectionName(), 'second')
    self.assertEqual(
        (other.databaseName(), other.userName()), (':memory:', 'me'))
    self.assertFalse(other.isOpen())
    self.assertFalse(QSqlDatabase.cloneDatabase('none', 'third').isValid())
    self.assertFalse(QSqlDatabase.contains('third'))

  def test_in_another_thread(self) -> None:
    """A database belongs to a thread, and goes to another one."""
    here = QThread.currentThread()
    base, other = self.lite('moved'), QThread()
    self.assertIs(base.thread(), here)
    self.assertTrue(base.moveToThread(other))
    self.assertIs(base.thread(), other)
    self.assertIs(base.driver().thread(), other)
    #  Only the thread it is in can give it away.
    self.assertFalse(base.moveToThread(here))
    self.assertFalse(QSqlDatabase().moveToThread(other))

  def test_asked_by_the_database(self) -> None:
    """A question put without a query, and what was asked in the end."""
    self.assertTrue(
        self.base.exec("INSERT INTO t VALUES (4, 'd')").isActive())
    query = self.base.exec('SELECT w FROM t')
    self.assertTrue(query.next())
    self.assertEqual(query.value(0).value(), 'd')
    self.assertFalse(self.base.exec('nonsense').isActive())
    query = QSqlQuery(self.base)
    self.assertTrue(query.prepare('SELECT w FROM t WHERE n = :n'))
    query.bindValue(':n', QVariant(4))
    self.assertTrue(query.exec())
    self.assertEqual(query.executedQuery(), 'SELECT w FROM t WHERE n = :n')
    #  SQLite answers one question at a time: there is no next one.
    self.assertFalse(query.nextResult())

  def test_name_of_the_first(self) -> None:
    """The database that has no name has one all the same."""
    name = QSqlDatabaseDefaultConnectionName()
    self.assertEqual(
        name.defaultConnectionName(), 'qt_sql_default_connection')
    copy = QSqlDatabaseDefaultConnectionName(name)
    self.assertIsNot(copy, name)
    self.assertEqual(copy.defaultConnectionName(),
                     name.defaultConnectionName())
    self.assertFalse(QSqlDatabase.contains())
    base = QSqlDatabase.addDatabase('QSQLITE')
    self.assertEqual(base.connectionName(), name.defaultConnectionName())
    del base
    QSqlDatabase.removeDatabase(name.defaultConnectionName())

  def test_many_at_once(self) -> None:
    """A row of values for each place, run through one after another."""
    query = QSqlQuery(self.base)
    self.assertTrue(query.prepare('INSERT INTO t VALUES (?, ?)'))
    query.addBindValue(QVariant([1, 2, 3]))
    query.addBindValue(QVariant(['a', 'b', 'c']))
    self.assertTrue(query.result().execBatch(False))
    self.assertEqual(self.rows(), [(1, 'a'), (2, 'b'), (3, 'c')])
    one = Rows(self.base.driver())
    self.assertFalse(one.execBatch())
    one.bindValue(0, QVariant([7, 8]), QSql.ParamType.In)
    one.bindValue(1, QVariant(['x', 'y']), QSql.ParamType.In)
    self.assertTrue(one.execBatch(True))
    self.assertEqual(one.runs, [[7, 'x'], [8, 'y']])
    #  It stops where one does not go through.
    del one.runs[:]
    one.bindValue(0, QVariant([7, 9, 8]), QSql.ParamType.In)
    one.bindValue(1, QVariant(['x', 'y', 'z']), QSql.ParamType.In)
    self.assertFalse(one.execBatch())
    self.assertEqual(one.runs, [[7, 'x'], [9, 'y']])
