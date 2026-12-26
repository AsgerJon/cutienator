"""
TestModelsOfQtAsked asks the models of a database what Qt asks them itself,
on models that pass for such as Qt made: C++ is asked, and no function of a
program. By hand: Charon leaves what works on databases to it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ctypes import addressof, c_char
from typing import Any, List

from cutienator.QtCore import QCoreApplication, QModelIndex, QVariant, Qt
from cutienator.QtSql import QSqlDatabase, QSqlDriverCreatorBase, QSqlQuery
from cutienator.QtSql import QSqlQueryModel, QSqlRelation
from cutienator.QtSql import QSqlRelationalTableModel, QSqlResult
from cutienator.QtSql import QSqlTableModel

from tests.asked_through_qt import AskedThroughQt
from tests.charon_test import CharonTest
from tests.called_by_name import asQts, written

NAME = 'test_models_of_qt_asked'
ACROSS, DOWN = Qt.Orientation.Horizontal, Qt.Orientation.Vertical
SHOWN, EDIT = Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole
STRATEGY = QSqlTableModel.EditStrategy
PEOPLE = 'SELECT id, name FROM person ORDER BY id'


class TestModelsOfQtAsked(AskedThroughQt, CharonTest):
  """QSqlRelationalTableModel, QSqlQueryModel, QSqlResult and who makes a
  driver."""

  @classmethod
  def setUpClass(cls) -> None:
    """The databases need an application."""
    super().setUpClass()
    cls.app = QCoreApplication.instance() or QCoreApplication([])

  def setUp(self) -> None:
    """Two tables, in memory."""
    super().setUp()
    if not QSqlDatabase.isDriverAvailable('QSQLITE'):
      self.skipTest('there is no SQLite here')
    self.base = QSqlDatabase.addDatabase('QSQLITE', NAME)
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
      self.rows(words)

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

  def question(self) -> QSqlQueryModel:
    """Gives a model of a question that passes for one of Qt."""
    self.model = one = QSqlQueryModel()
    self.takeForQts(one)
    one.setQuery(PEOPLE, self.base)
    return one

  def people(self) -> QSqlRelationalTableModel:
    """Gives a model of the persons, each with the name of a town."""
    self.model = one = QSqlRelationalTableModel(None, self.base)
    self.takeForQts(one)
    one.setTable('person')
    one.setRelation(2, QSqlRelation('town', 'id', 'name'))
    self.assertTrue(one.select(), one.lastError().text())
    return one

  def test_question(self) -> None:
    """How many rows, what is in them, and what stands beside them."""
    one = self.question()
    self.assertEqual(one.rowCount(), 3)
    self.assertEqual(one.rowCount(one.index(0, 0)), 0)
    self.assertEqual(self.column(one, 1), ['Ann', 'Bo', 'Cy'])
    self.assertEqual(self.column(one, 0, EDIT), [1, 2, 3])
    self.assertFalse(one.data(QModelIndex(), SHOWN.value).isValid())
    self.assertFalse(one.data(
        one.index(0, 0), Qt.ItemDataRole.ToolTipRole.value).isValid())
    self.assertEqual(
        [one.headerData(at, ACROSS).value() for at in range(2)],
        ['id', 'name'])
    self.assertEqual(one.headerData(2, DOWN).value(), 3)
    self.assertTrue(one.setHeaderData(1, ACROSS, QVariant('Name')))
    self.assertEqual(
        one.headerData(1, ACROSS, SHOWN.value).value(), 'Name')
    one.clear()
    self.assertEqual((one.rowCount(), one.columnCount()), (0, 0))

  def test_question_without_a_column(self) -> None:
    """A column that is taken out, and one more: where each of the others
    lies in the question."""
    one = self.question()
    self.assertFalse(one.removeColumns(1, 2))
    self.assertFalse(one.removeColumns(0, 1, one.index(0, 0)))
    self.assertTrue(one.removeColumns(0, 1))
    self.assertEqual(one.columnCount(), 1)
    self.assertEqual(self.column(one, 0), ['Ann', 'Bo', 'Cy'])
    place = one.indexInQuery(one.index(2, 0))
    self.assertEqual((place.row(), place.column()), (2, 1))
    self.assertFalse(one.indexInQuery(QModelIndex()).isValid())
    other = self.question()
    self.assertTrue(other.insertColumns(1, 1))
    self.assertFalse(other.indexInQuery(other.index(0, 1)).isValid())
    place = other.indexInQuery(other.index(1, 2))
    self.assertEqual((place.row(), place.column()), (1, 1))

  def test_two_tables(self) -> None:
    """The name of a town stands in the place of its number, and the rows
    are asked for in that way."""
    one = self.people()
    self.assertEqual(self.column(one, 2), ['Bern', 'Aarhus', 'Bern'])
    one.setSort(2, Qt.SortOrder.DescendingOrder)
    self.assertEqual(
        one.orderByClause(), 'ORDER BY relTblAl_2.name DESC')
    words = one.selectStatement()
    self.assertTrue(words.startswith('SELECT person."id",'), words)
    self.assertTrue(words.endswith(one.orderByClause()), words)
    self.assertTrue(one.select())
    self.assertEqual(self.column(one, 2), ['Bern', 'Bern', 'Aarhus'])
    #  The rows come as that question gives them.
    self.assertEqual(
        [row[2] for row in self.rows(words)], ['Bern', 'Bern', 'Aarhus'])
    towns = one.relationModel(2)
    self.assertEqual(towns.tableName(), 'town')
    self.assertEqual(self.column(towns, 1), ['Bern', 'Aarhus'])
    self.assertIsNone(one.relationModel(0))

  def test_set_and_taken_back(self) -> None:
    """A town is set by its number, one there is, and shown by its name."""
    one = self.people()
    one.setEditStrategy(STRATEGY.OnManualSubmit)
    place = one.index(1, 2)
    self.assertEqual(one.data(place).value(), 'Aarhus')
    self.assertFalse(one.setData(place, QVariant(9)))
    self.assertTrue(one.setData(place, QVariant(1), EDIT.value))
    self.assertEqual(one.data(place).value(), 'Bern')
    self.assertEqual(one.data(place, EDIT.value).value(), 1)
    self.assertTrue(one.isDirty(place))
    one.revertRow(0)
    self.assertEqual(one.data(place).value(), 'Bern')
    one.revertRow(1)
    self.assertEqual(one.data(place).value(), 'Aarhus')
    self.assertFalse(one.isDirty(place))

  def test_written(self) -> None:
    """One row is written, a new one and one there was, with the number of
    the town: the name of it goes nowhere."""
    one = self.people()
    record = self.base.record('person')
    for name, value in (('id', 4), ('name', 'Di'), ('town', 2)):
      record.setValue(name, QVariant(value))
      record.setGenerated(name, True)
    self.assertTrue(one.insertRowIntoTable(record), one.lastError().text())
    self.assertEqual(self.rows('SELECT * FROM person WHERE id = 4'),
                     [[4, 'Di', 2]])
    record = self.base.record('person')
    for name in ('id', 'town'):
      record.setGenerated(name, False)
    record.setValue('name', QVariant('Bob'))
    record.setGenerated('name', True)
    self.assertTrue(one.updateRowInTable(1, record), one.lastError().text())
    self.assertEqual(self.rows('SELECT * FROM person ORDER BY id'), [
        [1, 'Ann', 1], [2, 'Bob', 2], [3, 'Cy', 1], [4, 'Di', 2]])

  def test_without_a_column(self) -> None:
    """With its column a relation goes, and with 'clear' all that is."""
    one = self.people()
    self.assertIn('person."name"', one.selectStatement())
    self.assertFalse(one.removeColumns(2, 2))
    self.assertFalse(one.removeColumns(0, 1, one.index(0, 0)))
    self.assertTrue(one.removeColumns(1, 1))
    self.assertEqual(one.columnCount(), 2)
    self.assertNotIn('person."name"', one.selectStatement())
    self.assertFalse(one.relation(2).isValid())
    self.assertEqual(one.relation(1).tableName(), 'town')
    self.assertEqual(self.column(one, 1), ['Bern', 'Aarhus', 'Bern'])
    #  From the first on, two of them.
    other = self.people()
    self.assertTrue(other.removeColumns(0, 2))
    self.assertEqual(self.column(other, 0), ['Bern', 'Aarhus', 'Bern'])
    self.assertEqual(other.relation(0).tableName(), 'town')
    one.clear()
    self.assertEqual(
        (one.tableName(), one.rowCount(), one.columnCount()), ('', 0, 0))
    self.assertFalse(one.relation(1).isValid())
    one.setTable('town')
    self.assertTrue(one.select())
    self.assertEqual(self.column(one, 1), ['Bern', 'Aarhus'])

  def test_door_for_later(self) -> None:
    """'virtual_hook' is the door Qt keeps for functions to come. It is
    handed on, and Qt behind it does nothing yet: not to what is handed
    over, nor to where the result stands."""
    came = []

    def hook(self, which: int, data: Any) -> None:
      """Notes it, and hands it on."""
      came.append((which, data))
      super(kind, self).virtual_hook(which, data)

    kind = type(QSqlResult)('Own', (written(QSqlResult),), {
        '__module__': __name__, '__qualname__': 'Own',
        'virtual_hook': hook})
    one, memory = kind(self.base.driver()), bytearray(b'needle')
    one.virtual_hook(7, memory)
    self.assertEqual(came, [(7, memory)])
    self.assertEqual(memory, b'needle')
    #  Asked by Qt it is handed the number, and where the memory lies.
    other = written(QSqlResult, virtual_hook=None)(self.base.driver())
    place = addressof((c_char * len(memory)).from_buffer(memory))
    with asQts(other):
      QSqlResult.virtual_hook(other, 8, memory)
      QSqlResult.virtual_hook(other, 9, None)
    self.assertEqual(type(other).heard, [
        ('virtual_hook', (8, place)), ('virtual_hook', (9, None))])
    query = QSqlQuery(self.base)
    self.assertTrue(query.exec(PEOPLE))
    self.assertTrue(query.next())
    found = query.result()
    found.virtual_hook(7, memory)
    self.assertEqual(memory, b'needle')
    self.assertEqual((found.at(), found.data(1).value()), (0, 'Ann'))

  def test_maker_of_drivers(self) -> None:
    """Who makes the drivers of a name is asked through Qt, and gives the
    very one the program has."""
    driver = self.base.driver()
    self.assertAsked(
        QSqlDriverCreatorBase, ('createObject', (), driver),
        ('createObject', (), None), look=lambda each: each)
