"""
TestRelationalDelegate tests QSqlRelationalDelegate on two tables in memory
(the ledger's P196).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
from typing import TYPE_CHECKING

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QCoreApplication, QModelIndex, Qt
from cutienator.QtSql import QSqlDatabase, QSqlQuery, QSqlRelation
from cutienator.QtSql import QSqlRelationalDelegate
from cutienator.QtSql import QSqlRelationalTableModel
from cutienator.QtWidgets import QApplication, QComboBox, QLineEdit
from cutienator.QtWidgets import QStyleOptionViewItem, QTableView
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover
  from typing import Any


class TestRelationalDelegate(BaseTest):
  """A column standing for a row of another table is edited by a list."""

  NAME = 'relational delegate'

  @classmethod
  def setUpClass(cls) -> None:
    """The application, and the tables."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    cls.database = None
    if 'QSQLITE' not in [str(one) for one in QSqlDatabase.drivers()]:
      return  # pragma: no cover
    cls.database = QSqlDatabase.addDatabase('QSQLITE', cls.NAME)
    cls.database.setDatabaseName(':memory:')
    cls.database.open()
    query = QSqlQuery(cls.database)
    for line in (
        'create table city (id integer primary key, name text)',
        "insert into city values (10, 'Oslo'), (20, 'Rome'), (30, 'Bern')",
        'create table person (id integer primary key, name text, city int)',
        "insert into person values (1, 'Ann', 20), (2, 'Bo', 10)"):
      query.exec(line)

  @classmethod
  def tearDownClass(cls) -> None:
    """Closes the tables."""
    if cls.database is not None:
      cls.database.close()

  def setUp(self) -> None:
    """A view of the persons."""
    if self.database is None:  # pragma: no cover
      self.skipTest("no driver 'QSQLITE' here")
    self.model = QSqlRelationalTableModel(None, self.database)
    self.model.setTable('person')
    self.model.setRelation(2, QSqlRelation('city', 'id', 'name'))
    self.model.setEditStrategy(
        QSqlRelationalTableModel.EditStrategy.OnManualSubmit)
    self.model.select()
    self.view = QTableView()
    self.view.setModel(self.model)
    self.delegate = QSqlRelationalDelegate(self.view)
    self.view.setItemDelegate(self.delegate)

  def _stored(self, key: int) -> Any:
    """The number of the city a person has in the table."""
    query = QSqlQuery(self.database)
    query.exec('select city from person where id = %d' % key)
    query.next()
    return query.value(0).value()

  def test_the_list(self) -> None:
    """The list shows the names, at the one the person has; the choice
    writes the name shown and the key stored."""
    index = self.model.index(0, 2)
    self.assertEqual(index.data().value(), 'Rome')
    editor = self.delegate.createEditor(
        self.view, QStyleOptionViewItem(), index)
    self.assertIsInstance(editor, QComboBox)
    self.assertEqual([str(editor.itemText(i)) for i in range(3)],
                     ['Oslo', 'Rome', 'Bern'])
    self.delegate.setEditorData(editor, index)
    self.assertEqual(editor.currentText(), 'Rome')
    editor.setCurrentIndex(2)
    self.delegate.setModelData(editor, self.model, index)
    self.assertEqual(index.data().value(), 'Bern')
    self.assertTrue(self.model.submitAll())
    self.assertEqual(self._stored(1), 30)

  def test_the_view_uses_it(self) -> None:
    """Qt opens the list as the program edits the cell, and an ordinary
    editor in any other column."""
    self.view.show()
    self.view.edit(self.model.index(1, 2))
    combo = self.view.findChild(QComboBox)
    self.assertIsNotNone(combo)
    self.assertEqual(combo.currentText(), 'Oslo')
    self.assertIs(combo.model(), self.model.relationModel(2))
    index = self.model.index(1, 1)
    line = self.delegate.createEditor(
        self.view, QStyleOptionViewItem(), index)
    self.assertIsInstance(line, QLineEdit)
    self.delegate.setEditorData(line, index)
    self.assertEqual(line.text(), 'Bo')
    line.setText('Bob')
    self.delegate.setModelData(line, self.model, index)
    self.assertEqual(index.data(Qt.ItemDataRole.EditRole).value(), 'Bob')

  def test_a_number_shown(self) -> None:
    """A relation that displays a number: Qt writes it as text, 0 too."""
    query = QSqlQuery(self.database)
    for line in (
        'create table if not exists rate '
        '(id integer primary key, much real)',
        'insert or replace into rate values (10, 0), (20, 2500000.0)'):
      query.exec(line)
    self.model.setRelation(2, QSqlRelation('rate', 'id', 'much'))
    self.model.select()
    for key in (1, 2):
      query.exec('update person set city = %d where id = %d'
                 % (30 - 10 * key, key))
    self.model.select()
    for row, text in ((0, '2500000'), (1, '0')):
      with self.subTest(text=text):
        index = self.model.index(row, 2)
        editor = self.delegate.createEditor(
            self.view, QStyleOptionViewItem(), index)
        editor.setCurrentIndex(-1)
        self.delegate.setEditorData(editor, index)
        self.assertEqual(editor.currentIndex(), 1 - row)

  def test_no_index(self) -> None:
    """An index of nothing changes nothing."""
    combo = QComboBox()
    combo.addItem('left')
    self.delegate.setEditorData(combo, QModelIndex())
    self.delegate.setModelData(combo, self.model, QModelIndex())
    self.assertEqual(combo.currentText(), 'left')
    self.assertFalse(self.model.isDirty())
