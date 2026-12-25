"""
TestDatabases works on databases of SQLite, one in memory for each test, and
reads a file of one by the 'sqlite3' of Python. By hand: Charon leaves what
works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sqlite3
import unittest
from typing import Any, List

from cutienator.QtCore import QCoreApplication, QMetaType, QModelIndex
from cutienator.QtCore import Qt, QVariant
from cutienator.QtSql import QSql, QSqlDatabase, QSqlDriver, QSqlField
from cutienator.QtSql import QSqlQuery, QSqlQueryModel, QSqlRelation
from cutienator.QtSql import QSqlRelationalTableModel, QSqlTableModel

from tests.in_folder import InFolder

ROLE = Qt.ItemDataRole


class TestDatabases(InFolder):
  """QSqlDatabase, QSqlQuery, QSqlResult, QSqlDriver and the three models."""

  @classmethod
  def setUpClass(cls) -> None:
    """A driver is a plugin, which an application finds."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      raise unittest.SkipTest('this Qt has no driver for SQLite')

  def setUp(self) -> None:
    """Three rows of people, and the towns they live in."""
    super().setUp()
    self.base = QSqlDatabase.addDatabase('QSQLITE', 'charon')
    self.addCleanup(self.leave)
    self.base.setDatabaseName(':memory:')
    self.assertTrue(self.base.open(), self.base.lastError().text())
    self.ask('CREATE TABLE town (id INTEGER PRIMARY KEY, name TEXT)')
    self.ask('CREATE TABLE person (id INTEGER PRIMARY KEY, name TEXT, '
             'age INTEGER, town INTEGER)')
    self.ask("INSERT INTO town VALUES (1, 'Aarhus'), (2, 'Bern')")
    self.ask("INSERT INTO person VALUES (1, 'Ann', 30, 1), "
             "(2, 'Bo', 25, 2), (3, 'Cy', NULL, 1)")

  def leave(self) -> None:
    """Lets go of the database: Qt warns of one that is still in use."""
    self.base.close()
    self.base = QSqlDatabase()
    QSqlDatabase.removeDatabase('charon')

  def ask(self, words: str) -> QSqlQuery:
    """Runs a line of SQL."""
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec(words), query.lastError().text())
    return query

  def rows(self, words: str) -> List[List[Any]]:
    """Gives what a question gives, each value as text."""
    query, out = self.ask(words), []
    while query.next():
      out.append([query.value(at).toString()
                  for at in range(query.record().count())])
    return out

  def test_connection(self) -> None:
    """What it is called, and what was set."""
    base = self.base
    self.assertTrue(base.isValid())
    self.assertTrue(base.isOpen())
    self.assertFalse(base.isOpenError())
    self.assertEqual(base.connectionName(), 'charon')
    self.assertEqual(base.driverName(), 'QSQLITE')
    self.assertEqual(base.databaseName(), ':memory:')
    self.assertIn('QSQLITE', [*QSqlDatabase.drivers()])
    self.assertIn('charon', [*QSqlDatabase.connectionNames()])
    self.assertTrue(QSqlDatabase.contains('charon'))
    self.assertFalse(QSqlDatabase.contains('none'))
    self.assertEqual(
        QSqlDatabase.database('charon').databaseName(), ':memory:')
    self.assertFalse(QSqlDatabase().isValid())
    other = QSqlDatabase.cloneDatabase(base, 'other')
    for name, value in (('hostName', 'h'), ('userName', 'u'),
                        ('password', 'p'), ('port', 5),
                        ('connectOptions', 'QSQLITE_OPEN_READONLY'),
                        ('databaseName', 'x')):
      getattr(other, 'set%s%s' % (name[0].upper(), name[1:]))(value)
      self.assertEqual(getattr(other, name)(), value)
    policy = QSql.NumericalPrecisionPolicy.LowPrecisionInt32
    other.setNumericalPrecisionPolicy(policy)
    self.assertEqual(other.numericalPrecisionPolicy(), policy)
    self.assertFalse(other.open())
    self.assertTrue(other.isOpenError())
    del other
    QSqlDatabase.removeDatabase('other')

  def test_tables(self) -> None:
    """Which there are, and what is in one."""
    self.assertEqual(sorted(self.base.tables()), ['person', 'town'])
    record = self.base.record('person')
    self.assertEqual([record.fieldName(at) for at in range(record.count())],
                     ['id', 'name', 'age', 'town'])
    index = self.base.primaryIndex('person')
    self.assertEqual(index.count(), 1)
    self.assertEqual(index.fieldName(0), 'id')

  def test_question(self) -> None:
    """Up and down the rows, by number and by name."""
    query = QSqlQuery('SELECT id, name, age FROM person ORDER BY id',
                      self.base)
    self.assertTrue(query.isActive())
    self.assertTrue(query.isSelect())
    self.assertFalse(query.isValid())
    self.assertEqual(query.at(), QSql.Location.BeforeFirstRow.value)
    self.assertTrue(query.first())
    self.assertEqual(query.value(1).toString(), 'Ann')
    self.assertEqual(query.value('age').toInt()[0], 30)
    self.assertTrue(query.last())
    self.assertEqual(query.at(), 2)
    self.assertTrue(query.isNull(2))
    self.assertTrue(query.isNull('age'))
    self.assertFalse(query.isNull('name'))
    self.assertTrue(query.previous())
    self.assertEqual(query.value('name').toString(), 'Bo')
    self.assertTrue(query.seek(0))
    self.assertTrue(query.seek(1, True))
    self.assertEqual(query.at(), 1)
    self.assertFalse(query.seek(9))
    self.assertEqual(query.record().count(), 3)
    self.assertEqual(
        query.lastQuery(), 'SELECT id, name, age FROM person ORDER BY id')
    query.finish()
    self.assertFalse(query.isActive())
    query.clear()
    self.assertEqual(query.lastQuery(), '')
    self.assertFalse(query.exec('SELECT nothing FROM nowhere'))
    self.assertTrue(query.lastError().isValid())

  def test_values_bound(self) -> None:
    """By place, by name, one after another, and many at once."""
    query = QSqlQuery(self.base)
    self.assertTrue(query.prepare(
        'INSERT INTO person (name, age) VALUES (:name, :age)'))
    query.bindValue(':name', QVariant('Di'))
    query.bindValue(':age', QVariant(41))
    self.assertEqual(query.boundValue(':name').toString(), 'Di')
    self.assertEqual(query.boundValue(1).toInt()[0], 41)
    self.assertEqual([*query.boundValueNames()], [':name', ':age'])
    self.assertEqual(query.boundValueName(0), ':name')
    self.assertEqual(len(query.boundValues()), 2)
    self.assertTrue(query.exec())
    self.assertEqual(query.numRowsAffected(), 1)
    self.assertEqual(query.lastInsertId().toInt()[0], 4)
    self.assertTrue(query.prepare('INSERT INTO town (name) VALUES (?)'))
    query.addBindValue(QVariant('Cork'))
    self.assertTrue(query.exec())
    self.assertTrue(query.prepare('INSERT INTO town (name) VALUES (?)'))
    query.addBindValue(QVariant([QVariant('Dax'), QVariant('Ede')]))
    self.assertTrue(query.execBatch(), query.lastError().text())
    self.assertEqual(self.rows('SELECT name FROM town ORDER BY id'), [
        ['Aarhus'], ['Bern'], ['Cork'], ['Dax'], ['Ede']])

  def test_settings_of_a_question(self) -> None:
    """How it is asked."""
    query = QSqlQuery(self.base)
    self.assertFalse(query.isForwardOnly())
    query.setForwardOnly(True)
    self.assertTrue(query.isForwardOnly())
    self.assertTrue(query.isPositionalBindingEnabled())
    query.setPositionalBindingEnabled(False)
    self.assertFalse(query.isPositionalBindingEnabled())
    policy = QSql.NumericalPrecisionPolicy.HighPrecision
    query.setNumericalPrecisionPolicy(policy)
    self.assertEqual(query.numericalPrecisionPolicy(), policy)
    self.assertEqual(query.driver().connectionName(), 'charon')
    self.assertIsNotNone(query.result())

  def test_all_or_nothing(self) -> None:
    """What is taken back, and what stays."""
    self.assertTrue(self.base.transaction())
    self.ask('DELETE FROM person')
    self.assertTrue(self.base.rollback())
    self.assertEqual(self.rows('SELECT count(*) FROM person'), [['3']])
    self.assertTrue(self.base.transaction())
    self.ask('DELETE FROM person WHERE id = 1')
    self.assertTrue(self.base.commit())
    self.assertEqual(self.rows('SELECT count(*) FROM person'), [['2']])

  def test_file_read_by_python(self) -> None:
    """The same file, by two libraries."""
    base = QSqlDatabase.addDatabase('QSQLITE', 'file')
    base.setDatabaseName('a.db')
    self.assertTrue(base.open())
    query = QSqlQuery(base)
    self.assertTrue(query.exec('CREATE TABLE a (x TEXT, y REAL)'))
    self.assertTrue(query.exec("INSERT INTO a VALUES ('h\u00e4', 2.5)"))
    query.clear()
    base.close()
    del query, base
    QSqlDatabase.removeDatabase('file')
    held = sqlite3.connect('a.db')
    self.assertEqual(
        held.execute('SELECT * FROM a').fetchall(), [('h\u00e4', 2.5)])
    held.close()

  def test_driver(self) -> None:
    """What it can, and the SQL it writes."""
    driver = self.base.driver()
    can = QSqlDriver.DriverFeature
    self.assertTrue(driver.hasFeature(can.Transactions))
    self.assertFalse(driver.hasFeature(can.QuerySize))
    self.assertTrue(driver.isOpen())
    self.assertEqual(driver.dbmsType(), QSqlDriver.DbmsType.SQLite)
    field = QSqlField('a', QMetaType.fromName(b'QString'))
    field.setValue(QVariant("it's"))
    self.assertEqual(driver.formatValue(field), "'it''s'")
    kind = QSqlDriver.IdentifierType.FieldName
    self.assertEqual(driver.escapeIdentifier('a b', kind), '"a b"')
    self.assertTrue(driver.isIdentifierEscaped('"a b"', kind))
    self.assertEqual(driver.stripDelimiters('"a b"', kind), 'a b')
    text = driver.sqlStatement(
        QSqlDriver.StatementType.SelectStatement, 'town',
        self.base.record('town'), False)
    self.assertEqual(text, 'SELECT "id", "name" FROM "town"')
    self.assertEqual(sorted(driver.tables(QSql.TableType.Tables)),
                     ['person', 'town'])
    self.assertEqual(driver.record('town').count(), 2)
    self.assertEqual(driver.primaryIndex('town').fieldName(0), 'id')

  def test_model_of_a_question(self) -> None:
    """Read alone."""
    model = QSqlQueryModel()
    model.setQuery('SELECT name, age FROM person ORDER BY id', self.base)
    self.assertFalse(model.lastError().isValid())
    self.assertEqual((model.rowCount(), model.columnCount()), (3, 2))
    self.assertEqual(model.data(model.index(1, 0)).toString(), 'Bo')
    across = Qt.Orientation.Horizontal
    self.assertEqual(model.headerData(1, across).toString(), 'age')
    self.assertTrue(model.setHeaderData(1, across, QVariant('Years')))
    self.assertEqual(model.headerData(1, across).toString(), 'Years')
    self.assertEqual(model.record(0).value('age').toInt()[0], 30)
    self.assertEqual(model.record().count(), 2)
    self.assertFalse(model.canFetchMore())
    self.assertFalse(model.setData(model.index(0, 0), QVariant('x')))
    self.assertTrue(model.query().lastQuery().startswith('SELECT name'))
    model.clear()
    self.assertEqual(model.rowCount(), 0)

  def test_model_of_a_table(self) -> None:
    """Changed, sorted and filtered; written when it is told."""
    model = QSqlTableModel(None, self.base)
    model.setTable('person')
    self.assertEqual(model.tableName(), 'person')
    strategy = QSqlTableModel.EditStrategy.OnManualSubmit
    model.setEditStrategy(strategy)
    self.assertEqual(model.editStrategy(), strategy)
    model.setSort(1, Qt.SortOrder.DescendingOrder)
    self.assertIn('DESC', model.orderByClause())
    self.assertTrue(model.select())
    self.assertEqual(model.rowCount(), 3)
    self.assertEqual(model.data(model.index(0, 1)).toString(), 'Cy')
    self.assertEqual(model.fieldIndex('age'), 2)
    self.assertEqual(model.primaryKey().fieldName(0), 'id')
    self.assertTrue(model.flags(model.index(0, 1))
                    & Qt.ItemFlag.ItemIsEditable)
    self.assertFalse(model.isDirty())
    self.assertTrue(model.setData(model.index(0, 1), QVariant('Cyd')))
    self.assertTrue(model.isDirty())
    self.assertTrue(model.isDirty(model.index(0, 1)))
    self.assertEqual(self.rows('SELECT name FROM person WHERE id = 3'),
                     [['Cy']])
    self.assertTrue(model.submitAll())
    self.assertEqual(self.rows('SELECT name FROM person WHERE id = 3'),
                     [['Cyd']])
    self.assertTrue(model.setData(model.index(0, 1), QVariant('no')))
    model.revertAll()
    self.assertFalse(model.isDirty())
    record = model.record()
    record.setValue('name', QVariant('Di'))
    record.setValue('age', QVariant(41))
    self.assertTrue(model.insertRecord(-1, record))
    self.assertTrue(model.submitAll(), model.lastError().text())
    model.setFilter('age > 26')
    self.assertEqual(model.filter(), 'age > 26')
    self.assertEqual(model.rowCount(), 2)
    self.assertIn('age > 26', model.selectStatement())
    self.assertTrue(model.removeRows(0, 1))
    self.assertTrue(model.submitAll())
    self.assertEqual(self.rows('SELECT count(*) FROM person'), [['3']])
    self.assertEqual(
        model.primaryValues(0).value('id').toInt()[0], 1)
    self.assertEqual(model.database().connectionName(), 'charon')
    model.clear()
    self.assertEqual(model.tableName(), '')

  def test_signals_of_a_table(self) -> None:
    """They come before the database is changed, and may change the row."""
    model, told = QSqlTableModel(None, self.base), []
    model.setTable('town')
    model.setEditStrategy(QSqlTableModel.EditStrategy.OnFieldChange)
    self.assertTrue(model.select())
    model.beforeUpdate.connect(
        lambda row, record: told.append(('update', row)))
    model.beforeInsert.connect(
        lambda record: told.append(
            ('insert', record.value('name').toString())))
    model.beforeDelete.connect(lambda row: told.append(('delete', row)))
    self.assertTrue(model.setData(model.index(1, 1), QVariant('Biel')))
    record = model.record()
    record.setValue('name', QVariant('Cork'))
    self.assertTrue(model.insertRecord(-1, record))
    self.assertTrue(model.removeRow(0))
    self.assertEqual(
        told, [('update', 1), ('insert', 'Cork'), ('delete', 0)])
    self.assertEqual(self.rows('SELECT name FROM town ORDER BY id'),
                     [['Biel'], ['Cork']])

  def test_model_of_two_tables(self) -> None:
    """The name of a town in the place of its number."""
    model = QSqlRelationalTableModel(None, self.base)
    model.setTable('person')
    model.setRelation(3, QSqlRelation('town', 'id', 'name'))
    relation = model.relation(3)
    self.assertEqual(
        (relation.tableName(), relation.indexColumn(),
         relation.displayColumn()), ('town', 'id', 'name'))
    self.assertFalse(model.relation(1).isValid())
    model.setJoinMode(QSqlRelationalTableModel.JoinMode.LeftJoin)
    self.assertIn('LEFT JOIN', model.selectStatement())
    model.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
    self.assertTrue(model.select(), model.lastError().text())
    self.assertEqual(
        [model.data(model.index(row, 3)).toString() for row in range(3)],
        ['Aarhus', 'Bern', 'Aarhus'])
    towns = model.relationModel(3)
    self.assertEqual(towns.tableName(), 'town')
    self.assertIsNone(model.relationModel(1))
    self.assertTrue(model.setData(
        model.index(0, 3), QVariant(2), ROLE.EditRole))
    self.assertEqual(model.data(model.index(0, 3)).toString(), 'Bern')
    self.assertTrue(model.submitAll(), model.lastError().text())
    self.assertEqual(self.rows('SELECT town FROM person WHERE id = 1'),
                     [['2']])
    model.clear()
    self.assertEqual(model.rowCount(QModelIndex()), 0)
