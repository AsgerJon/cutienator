"""
TestModelsOfAProgram has a program write the functions Qt asks of the models
of a database, note each call and hand it on. By hand: Charon leaves what
works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QByteArray, QCoreApplication, QModelIndex
from cutienator.QtCore import QVariant, Qt
from cutienator.QtSql import QSqlDatabase, QSqlQuery, QSqlQueryModel
from cutienator.QtSql import QSqlRecord, QSqlRelation
from cutienator.QtSql import QSqlRelationalTableModel, QSqlTableModel

from tests.noted_test import NotedTest

NAME = 'test_models_of_a_program'
ACROSS, DOWN = Qt.Orientation.Horizontal, Qt.Orientation.Vertical
SHOWN, EDIT = Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole
UP, BACK = Qt.SortOrder.AscendingOrder, Qt.SortOrder.DescendingOrder
STRATEGY = QSqlTableModel.EditStrategy
#  300 numbers: more than the 255 rows a model reads at once.
MANY = ('WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n '
        'WHERE i < 300) SELECT i FROM n')


class TestModelsOfAProgram(NotedTest):
  """QSqlQueryModel, QSqlTableModel and QSqlRelationalTableModel."""

  @classmethod
  def setUpClass(cls) -> None:
    """The databases need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """Two tables, in memory."""
    super().setUp()
    self.base = QSqlDatabase.addDatabase('QSQLITE', NAME)
    self.assertTrue(self.base.isValid(), 'Qt has no driver for SQLite')
    self.addCleanup(self.leave)
    self.base.setDatabaseName(':memory:')
    self.assertTrue(self.base.open(), self.base.lastError().text())
    for words in (
        'CREATE TABLE town (id INTEGER PRIMARY KEY, name TEXT)',
        'CREATE TABLE person (id INTEGER PRIMARY KEY, name TEXT, '
        'town INTEGER)',
        "INSERT INTO town VALUES (1, 'Bern'), (2, 'Aarhus')",
        "INSERT INTO person VALUES (1, 'Ann', 1), (2, 'Bo', 2), "
        "(3, 'Cy', 1)"):
      query = QSqlQuery(self.base)
      self.assertTrue(query.exec(words), query.lastError().text())

  def leave(self) -> None:
    """Lets go of the database: Qt warns of one that is still in use."""
    self.model = None
    self.base.close()
    self.base = QSqlDatabase()
    QSqlDatabase.removeDatabase(NAME)

  def rows(self, words: str) -> List[List[Any]]:
    """Gives what a question gives."""
    query, out = QSqlQuery(self.base), []
    self.assertTrue(query.exec(words), query.lastError().text())
    while query.next():
      out.append([query.value(at).value()
                  for at in range(query.record().count())])
    return out

  @staticmethod
  def column(model: Any, at: int, role: Any = SHOWN) -> List[Any]:
    """Gives what a column of a model shows."""
    return [model.data(model.index(row, at), role).value()
            for row in range(model.rowCount())]

  def test_question(self) -> None:
    """What a model of a question is asked, and what it answers."""
    kind = self.noting(
        QSqlQueryModel, 'rowCount', 'columnCount', 'data', 'headerData',
        'setHeaderData', 'insertColumns', 'removeColumns', 'clear',
        'fetchMore', 'canFetchMore', 'roleNames', 'queryChange',
        'indexInQuery')
    model = self.model = kind()
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec('SELECT id, name FROM person ORDER BY id'))
    model.setQuery(query)
    #  Both are called by 'setQuery', in this order.
    names = [note[0] for note in kind.notes]
    self.assertLess(names.index('fetchMore'), names.index('queryChange'))
    self.assertEqual(names.count('queryChange'), 1)
    del kind.notes[:]
    self.assertEqual((model.rowCount(), model.columnCount()), (3, 2))
    self.assertEqual(model.rowCount(model.index(0, 0)), 0)
    self.assertEqual(model.columnCount(model.index(0, 0)), 0)
    self.assertEqual(self.column(model, 1), ['Ann', 'Bo', 'Cy'])
    #  'record' asks for each value with the role for editing.
    del kind.notes[:]
    self.assertEqual(model.record(1).value('name').value(), 'Bo')
    self.assertNoted(model, 'data', (1, 0), EDIT.value, gives=2)
    self.assertNoted(model, 'data', (1, 1), EDIT.value, gives='Bo')
    self.assertNoted(model, 'indexInQuery', (1, 1), gives=(1, 1))
    self.assertEqual(model.headerData(1, ACROSS).value(), 'name')
    self.assertEqual(model.headerData(1, DOWN).value(), 2)
    self.assertTrue(model.setHeaderData(1, ACROSS, QVariant('Name')))
    self.assertFalse(model.setHeaderData(1, DOWN, QVariant('Name')))
    self.assertFalse(model.setHeaderData(2, ACROSS, QVariant('Name')))
    self.assertEqual(model.headerData(1, ACROSS, SHOWN).value(), 'Name')
    self.assertEqual(
        dict(model.roleNames()), {SHOWN.value: QByteArray(b'display')})

  def test_columns_of_a_program(self) -> None:
    """A column that is not in the question has no place there."""
    kind = self.noting(QSqlQueryModel, 'insertColumns', 'removeColumns',
                       'indexInQuery')
    model = self.model = kind()
    model.setQuery('SELECT id, name FROM person ORDER BY id', self.base)
    self.assertFalse(model.insertColumns(3, 1))
    self.assertTrue(model.insertColumns(1, 1))
    self.assertEqual(model.columnCount(), 3)
    self.assertIsNone(model.data(model.index(0, 1)).value())
    self.assertFalse(model.indexInQuery(model.index(0, 1)).isValid())
    place = model.indexInQuery(model.index(2, 2))
    self.assertEqual((place.row(), place.column()), (2, 1))
    self.assertEqual(self.column(model, 2), ['Ann', 'Bo', 'Cy'])
    #  'removeColumn' of every model asks 'removeColumns'. The question is
    #  asked anew before: Qt loses its place when both are done in turn.
    model.setQuery('SELECT id, name FROM person ORDER BY id', self.base)
    model.setQuery('SELECT town, name FROM person ORDER BY id', self.base)
    self.assertTrue(model.removeColumn(0))
    self.assertNoted(model, 'removeColumns', 0, 1, None, gives=True)
    self.assertFalse(model.removeColumns(1, 1))
    self.assertEqual(model.columnCount(), 1)
    self.assertEqual(self.column(model, 0), ['Ann', 'Bo', 'Cy'])

  def test_fetched_piece_by_piece(self) -> None:
    """255 rows at a time, until there are no more."""
    kind = self.noting(QSqlQueryModel, 'fetchMore', 'canFetchMore')
    model, told = kind(), []
    self.model = model
    #  Nothing was asked yet, and Qt does not know that it is all.
    self.assertTrue(model.canFetchMore())
    model.setQuery(MANY, self.base)
    model.rowsInserted.connect(
        lambda parent, first, last: told.append((first, last)))
    first = model.rowCount()
    self.assertLess(first, 300)
    self.assertTrue(model.canFetchMore())
    self.assertFalse(model.canFetchMore(model.index(0, 0)))
    model.fetchMore(model.index(0, 0))
    self.assertEqual((model.rowCount(), told), (first, []))
    model.fetchMore()
    self.assertEqual((model.rowCount(), told), (300, [(first, 299)]))
    self.assertFalse(model.canFetchMore())
    self.assertEqual(model.data(model.index(299, 0)).value(), 300)

  def test_asked_again(self) -> None:
    """'refresh' asks the same question of what is there now."""
    model = self.model = QSqlQueryModel()
    model.setQuery('SELECT name FROM town ORDER BY id', self.base)
    self.rows("INSERT INTO town VALUES (3, 'Cork')")
    self.assertEqual(self.column(model, 0), ['Bern', 'Aarhus'])
    model.refresh()
    self.assertEqual(self.column(model, 0), ['Bern', 'Aarhus', 'Cork'])

  def test_reset_within_a_reset(self) -> None:
    """Only the outermost tells of it."""

    class Own(QSqlQueryModel):
      """Asks two questions as one step."""

      def both(self, base: QSqlDatabase) -> None:
        """'setQuery' begins and ends a reset of its own."""
        self.beginResetModel()
        self.setQuery('SELECT id FROM town', base)
        steps.append('asked')
        self.setQuery('SELECT name FROM town', base)
        self.endResetModel()

    model, steps = Own(), []
    self.model = model
    model.modelAboutToBeReset.connect(lambda: steps.append('begin'))
    model.modelReset.connect(lambda: steps.append('end'))
    model.both(self.base)
    self.assertEqual(steps, ['begin', 'asked', 'end'])
    self.assertEqual(model.record().fieldName(0), 'name')

  def table(self, base: type, *names: str) -> Any:
    """Gives a model of 'person' that notes what it is asked."""
    kind = self.noting(base, *names)
    model = self.model = kind(None, self.base)
    model.setTable('person')
    return model

  def test_table_read(self) -> None:
    """What selects the rows of a table, and in which order."""
    model = self.table(
        QSqlTableModel, 'setTable', 'select', 'selectStatement',
        'orderByClause', 'sort', 'setSort', 'clear', 'rowCount',
        'headerData', 'flags', 'indexInQuery')
    notes = type(model).notes
    self.assertNoted(model, 'setTable', 'person')
    self.assertNoted(model, 'clear')
    self.assertEqual(model.tableName(), 'person')
    self.assertEqual(model.orderByClause(), '')
    del notes[:]
    model.sort(1, BACK)
    self.assertEqual(self.column(model, 1), ['Cy', 'Bo', 'Ann'])
    self.assertNoted(model, 'setSort', 1, BACK)
    self.assertNoted(model, 'select', gives=True)
    self.assertNoted(model, 'orderByClause',
                     gives='ORDER BY "person"."name" DESC')
    self.assertNoted(
        model, 'selectStatement',
        gives='SELECT "id", "name", "town" FROM "person" '
        'ORDER BY "person"."name" DESC')
    model.setSort(1, UP)
    self.assertEqual(self.column(model, 1), ['Cy', 'Bo', 'Ann'])
    #  A filter selects anew by itself.
    del notes[:]
    model.setFilter('id > 1')
    self.assertNoted(model, 'select', gives=True)
    self.assertEqual(self.column(model, 1), ['Bo', 'Cy'])
    self.assertEqual(model.rowCount(model.index(0, 0)), 0)
    self.assertEqual(model.headerData(1, ACROSS).value(), 'name')
    self.assertEqual(model.headerData(1, DOWN).value(), 2)
    self.assertTrue(
        model.flags(model.index(0, 1)) & Qt.ItemFlag.ItemIsEditable)
    self.assertFalse(
        model.flags(QModelIndex()) & Qt.ItemFlag.ItemIsEditable)
    model.setTable('no such table')
    self.assertFalse(model.select())
    self.assertIn('no such table', model.lastError().text())
    model.setTable('town')
    self.assertEqual(model.columnCount(), 2)
    model.clear()
    self.assertEqual((model.tableName(), model.columnCount()), ('', 0))

  def test_table_without_a_column(self) -> None:
    """A column that is taken out is not asked for any more."""
    model = self.table(QSqlTableModel, 'removeColumns', 'select')
    self.assertTrue(model.select())
    self.assertFalse(model.removeColumns(2, 2))
    self.assertTrue(model.removeColumn(1))
    self.assertNoted(model, 'removeColumns', 1, 1, None, gives=True)
    self.assertEqual(
        model.selectStatement(), 'SELECT "id", "town" FROM "person"')
    self.assertEqual(self.column(model, 1), [1, 2, 1])

  def test_table_changed_by_the_row(self) -> None:
    """Kept until it is submitted, or taken back."""
    model = self.table(
        QSqlTableModel, 'setData', 'clearItemData', 'submit', 'revert',
        'revertRow', 'selectRow', 'updateRowInTable', 'headerData',
        'insertRows', 'removeRows', 'insertRowIntoTable',
        'deleteRowFromTable')
    notes = type(model).notes
    self.assertEqual(model.editStrategy(), STRATEGY.OnRowChange)
    self.assertTrue(model.select())
    question = 'SELECT name FROM person ORDER BY id'
    place = model.index(1, 1)
    self.assertFalse(model.setData(QModelIndex(), QVariant('x')))
    self.assertTrue(model.setData(place, QVariant('Bob')))
    self.assertEqual(model.data(place).value(), 'Bob')
    self.assertEqual(self.rows(question), [['Ann'], ['Bo'], ['Cy']])
    model.revert()
    self.assertNoted(model, 'revertRow', 1)
    self.assertEqual(model.data(place).value(), 'Bo')
    self.assertTrue(model.setData(place, QVariant('Bob')))
    self.assertTrue(model.submit())
    self.assertNoted(
        model, 'updateRowInTable', 1, 'QSqlRecord', gives=True)
    self.assertNoted(model, 'selectRow', 1, gives=True)
    self.assertEqual(self.rows(question), [['Ann'], ['Bob'], ['Cy']])
    #  Emptied: 'clearItemData' sets no value at all.
    del notes[:]
    self.assertTrue(model.clearItemData(place))
    self.assertNoted(
        model, 'setData', (1, 1), None, EDIT.value, gives=True)
    self.assertTrue(model.submit())
    self.assertEqual(self.rows(question), [['Ann'], [''], ['Cy']])
    self.assertEqual(self.rows(
        'SELECT id FROM person WHERE name IS NULL'), [[2]])
    #  What somebody else has changed is read again, one row of it.
    self.rows("UPDATE person SET name = 'Di' || id")
    self.assertTrue(model.selectRow(2))
    self.assertEqual(self.column(model, 1), ['Ann', '', 'Di3'])
    self.assertFalse(model.selectRow(3))

  def test_table_with_more_and_fewer_rows(self) -> None:
    """A new row has a star before it, and one that goes a mark."""
    model = self.table(
        QSqlTableModel, 'insertRows', 'removeRows', 'insertRowIntoTable',
        'deleteRowFromTable', 'revertRow', 'indexInQuery', 'headerData',
        'select', 'submit', 'revert')
    model.setEditStrategy(STRATEGY.OnManualSubmit)
    self.assertTrue(model.select())
    primed = []

    def prime(row: int, record: QSqlRecord) -> None:
      """Fills the row that is new."""
      primed.append(row)
      record.setValue('name', QVariant('new'))
      record.setGenerated('name', True)

    model.primeInsert.connect(prime)
    self.assertFalse(model.insertRows(4, 1))
    #  'insertRow' of every model asks 'insertRows'.
    self.assertTrue(model.insertRow(1))
    self.assertNoted(model, 'insertRows', 1, 1, None, gives=True)
    self.assertEqual(primed, [1])
    self.assertEqual(self.column(model, 1), ['Ann', 'new', 'Bo', 'Cy'])
    self.assertEqual(model.headerData(1, DOWN).value(), '*')
    #  The new row is not in the question, and those after it lie before.
    self.assertFalse(model.indexInQuery(model.index(1, 1)).isValid())
    self.assertEqual(model.indexInQuery(model.index(2, 1)).row(), 1)
    self.assertTrue(model.removeRow(3))
    self.assertNoted(model, 'removeRows', 3, 1, None, gives=True)
    self.assertEqual(model.headerData(3, DOWN).value(), '!')
    #  Neither does a thing: this one is to be told by 'submitAll'.
    self.assertTrue(model.submit())
    model.revert()
    self.assertEqual(self.rows('SELECT count(*) FROM person'), [[3]])
    self.assertTrue(model.submitAll(), model.lastError().text())
    self.assertNoted(
        model, 'insertRowIntoTable', 'QSqlRecord', gives=True)
    self.assertNoted(model, 'deleteRowFromTable', 3, gives=True)
    self.assertEqual(self.rows('SELECT name FROM person ORDER BY id'),
                     [['Ann'], ['Bo'], ['new']])
    self.assertTrue(model.insertRows(0, 2))
    model.revertRow(0)
    self.assertEqual(model.rowCount(), 4)

  def test_rows_told_of(self) -> None:
    """Who hears that a row is about to be written may change it."""
    model = self.model = QSqlTableModel(None, self.base)
    model.setTable('town')
    self.assertTrue(model.select())

    def change(row: int, record: QSqlRecord) -> None:
      """Writes it large."""
      record.setValue(
          'name', QVariant(record.value('name').value().upper()))

    model.beforeUpdate.connect(change)
    self.assertTrue(model.setData(model.index(0, 1), QVariant('Biel')))
    self.assertTrue(model.submitAll(), model.lastError().text())
    self.assertEqual(self.rows('SELECT name FROM town WHERE id = 1'),
                     [['BIEL']])
    #  A program that tells of it itself hands over a row of its own.
    record = model.record(1)
    self.assertEqual(record.value('name').value(), 'Aarhus')
    model.beforeUpdate.emit(1, record)
    self.assertEqual(record.value('name').value(), 'AARHUS')
    model.primeInsert.connect(change)
    record = model.record(1)
    model.primeInsert.emit(1, record)
    self.assertEqual(record.value('name').value(), 'AARHUS')

  def test_two_tables(self) -> None:
    """The name of a town in the place of its number."""
    model = self.table(
        QSqlRelationalTableModel, 'setTable', 'setRelation', 'select',
        'selectStatement', 'orderByClause', 'data', 'setData', 'revertRow',
        'relationModel', 'updateRowInTable', 'insertRowIntoTable',
        'removeColumns', 'clear')
    notes = type(model).notes
    self.assertNoted(model, 'setTable', 'person')
    self.assertIn('id', model.selectStatement())
    model.setRelation(2, QSqlRelation('town', 'id', 'name'))
    model.sort(2, UP)
    self.assertNoted(model, 'orderByClause',
                     gives='ORDER BY relTblAl_2.name ASC')
    self.assertEqual(self.column(model, 2), ['Aarhus', 'Bern', 'Bern'])
    self.assertEqual(self.column(model, 1)[0], 'Bo')
    towns = model.relationModel(2)
    self.assertEqual(towns.tableName(), 'town')
    self.assertIsNone(model.relationModel(1))
    place = model.index(0, 2)
    #  There is no town 9.
    self.assertFalse(model.setData(place, QVariant(9)))
    self.assertTrue(model.setData(place, QVariant(1)))
    self.assertEqual(model.data(place).value(), 'Bern')
    self.assertEqual(model.data(place, EDIT.value).value(), 1)
    model.revertRow(0)
    self.assertEqual(model.data(place).value(), 'Aarhus')
    self.assertTrue(model.setData(place, QVariant(1)))
    self.assertTrue(model.submitAll(), model.lastError().text())
    self.assertNoted(
        model, 'updateRowInTable', 0, 'QSqlRecord', gives=True)
    self.assertEqual(
        self.rows('SELECT town FROM person WHERE id = 2'), [[1]])
    model.setEditStrategy(STRATEGY.OnManualSubmit)
    self.assertTrue(model.insertRow(0))
    self.assertTrue(model.setData(model.index(0, 1), QVariant('Di')))
    self.assertTrue(model.setData(model.index(0, 2), QVariant(2)))
    self.assertTrue(model.submitAll(), model.lastError().text())
    self.assertNoted(
        model, 'insertRowIntoTable', 'QSqlRecord', gives=True)
    self.assertEqual(
        self.rows("SELECT town FROM person WHERE name = 'Di'"), [[2]])
    del notes[:]
    self.assertTrue(model.removeColumns(2, 1))
    self.assertNoted(model, 'select', gives=True)
    self.assertNotIn('relTblAl_2', model.selectStatement())
    self.assertEqual(model.columnCount(), 2)
    model.clear()
    self.assertEqual((model.tableName(), model.rowCount()), ('', 0))
    self.assertEqual(model.selectStatement(), '')

  def made_by_qt(self) -> QSqlTableModel:
    """Gives a model Qt has made itself, of the table 'town'."""
    self.model = one = QSqlRelationalTableModel(None, self.base)
    one.setTable('person')
    one.setRelation(2, QSqlRelation('town', 'id', 'name'))
    towns = one.relationModel(2)
    self.assertEqual(type(towns).__name__, 'QSqlTableModel')
    return towns

  def test_made_by_qt_read(self) -> None:
    """The model of the other table Qt makes: what it is asked."""
    model = self.made_by_qt()
    self.assertEqual((model.rowCount(), model.columnCount()), (2, 2))
    self.assertEqual(model.rowCount(model.index(0, 0)), 0)
    self.assertEqual(self.column(model, 1), ['Bern', 'Aarhus'])
    self.assertEqual(model.orderByClause(), '')
    model.setSort(1, BACK)
    self.assertEqual(
        model.orderByClause(), 'ORDER BY "town"."name" DESC')
    self.assertEqual(self.column(model, 1), ['Bern', 'Aarhus'])
    model.sort(1, UP)
    self.assertEqual(self.column(model, 1), ['Aarhus', 'Bern'])
    self.assertEqual(
        model.selectStatement(), 'SELECT "id", "name" FROM "town" '
        'ORDER BY "town"."name" ASC')
    self.assertEqual(model.headerData(1, ACROSS).value(), 'name')
    self.assertTrue(model.setHeaderData(1, ACROSS, QVariant('Name')))
    self.assertEqual(model.headerData(1, ACROSS).value(), 'Name')
    self.assertTrue(
        model.flags(model.index(0, 1)) & Qt.ItemFlag.ItemIsEditable)
    self.assertEqual(
        dict(model.roleNames()), {SHOWN.value: QByteArray(b'display')})
    self.assertFalse(model.canFetchMore())
    model.fetchMore()
    self.assertEqual(model.rowCount(), 2)
    place = model.indexInQuery(model.index(1, 1))
    self.assertEqual((place.row(), place.column()), (1, 1))
    model.queryChange()
    self.assertTrue(model.insertColumns(1, 1))
    self.assertEqual(model.columnCount(), 3)
    self.assertTrue(model.removeColumns(1, 1))
    self.assertEqual(model.columnCount(), 2)
    model.setTable('person')
    self.assertTrue(model.select())
    self.assertEqual(model.columnCount(), 3)
    model.clear()
    self.assertEqual(model.tableName(), '')

  def test_made_by_qt_fetched(self) -> None:
    """The model of the other table Qt makes: 255 rows at a time."""
    self.rows('INSERT INTO town SELECT i + 2, i FROM (%s)' % MANY)
    model = self.made_by_qt()
    first = model.rowCount()
    self.assertLess(first, 302)
    self.assertTrue(model.canFetchMore())
    model.fetchMore()
    self.assertEqual(model.rowCount(), 302)
    self.assertFalse(model.canFetchMore())
    self.assertEqual(model.data(model.index(301, 0)).value(), 302)

  def test_made_by_qt_changed(self) -> None:
    """The model of the other table Qt makes: what it writes."""
    model = self.made_by_qt()
    question = 'SELECT name FROM town ORDER BY id'
    model.setEditStrategy(STRATEGY.OnRowChange)
    place = model.index(0, 1)
    self.assertTrue(model.setData(place, QVariant('Biel')))
    model.revertRow(0)
    self.assertEqual(model.data(place).value(), 'Bern')
    self.assertTrue(model.setData(place, QVariant('Biel')))
    model.revert()
    self.assertEqual(model.data(place).value(), 'Bern')
    self.assertTrue(model.setData(place, QVariant('Biel')))
    self.assertTrue(model.submit())
    self.assertEqual(self.rows(question), [['Biel'], ['Aarhus']])
    self.assertTrue(model.clearItemData(place))
    self.assertIsNone(model.data(place).value() or None)
    self.assertTrue(model.submit())
    self.assertEqual(self.rows(
        'SELECT id FROM town WHERE name IS NULL'), [[1]])
    self.rows("UPDATE town SET name = 'Chur' WHERE id = 1")
    self.assertTrue(model.selectRow(0))
    self.assertEqual(model.data(place).value(), 'Chur')
    #  Past the cache, straight to the table.
    record = model.record(1)
    record.setValue('name', QVariant('Aabenraa'))
    self.assertTrue(model.updateRowInTable(1, record))
    self.assertEqual(self.rows(question), [['Chur'], ['Aabenraa']])
    record.setValue('id', QVariant(7))
    record.setValue('name', QVariant('Cork'))
    self.assertTrue(model.insertRowIntoTable(record))
    self.assertEqual(
        self.rows(question), [['Chur'], ['Aabenraa'], ['Cork']])
    self.assertTrue(model.deleteRowFromTable(0))
    self.assertEqual(self.rows(question), [['Aabenraa'], ['Cork']])
    self.assertTrue(model.select())
    self.assertTrue(model.insertRows(2, 1))
    self.assertEqual(model.rowCount(), 3)
    model.revertRow(2)
    self.assertEqual(model.rowCount(), 2)
    self.assertTrue(model.removeRows(0, 1))
    self.assertEqual(self.rows(question), [['Cork']])
