"""
TestLedgerByHandWidgetsRoles tests the items of the ledger written by
hand on 2026-12-07 (group widgets-roles): where Qt declares 'int role'
or 'int alignment', 'QTreeWidgetItem' and the models of QtSql take a
member of 'Qt.ItemDataRole', or of the model's own 'Role', or a value of
'Qt.AlignmentFlag', as written, and still take a whole number. A call
taken as written never reaches the door of 'CuteSpace', which swaps
members for their numbers; the tests make the door fail loudly to show
it. A number Qt's 'int' cannot hold is refused. They run against the real
target files, with a database of SQLite the tests make. The models of
QtPdf were tested here until QtPdf left cutienator (his word of
2026-12-20).
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import unittest
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable


def _app() -> Any:
  """Gives the application of the tests, made once: a QApplication,
  which the items of a QTreeWidget want, where none was made before."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtWidgets import QApplication
    found = QApplication(sys.argv[:1])
  return found


class _DoorReached(Exception):
  """The door of 'CuteSpace' was reached, where the call should have been
  taken as written."""


class _RolesTest(BaseTest):
  """What the tests of the group share."""

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _asWritten(self, call: Callable) -> Any:
    """Gives what 'call' gives, failing where the call reaches the door
    that swaps members of enums for their numbers."""
    from cutienator.cute import _cute_space

    def refuse(*args: Any, **kwargs: Any) -> Any:
      raise _DoorReached('the call went through the door')

    with mock.patch.object(_cute_space, 'DoorNumber', refuse):
      return self._orSkip(call)


class TestTreeWidgetItemRoles(_RolesTest):
  """The roles and the alignment of a QTreeWidgetItem."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the item wants."""
    cls.app = _app()
    from cutienator.QtWidgets import QApplication
    if not isinstance(cls.app, QApplication):
      raise unittest.SkipTest(
          'these tests need a QApplication, and another '
          'application was made before them in this run')

  def _item(self) -> Any:
    """An item of two columns, 'text' and 'second'."""
    from cutienator.QtWidgets import QTreeWidgetItem
    item = QTreeWidgetItem()
    item.setText(0, 'text')
    item.setText(1, 'second')
    return item

  def test_data_and_set_data(self) -> None:
    """'data' and 'setData' take a role Qt names, at each column."""
    from cutienator.QtCore import Qt, QVariant
    item = self._item()
    self._asWritten(
        lambda: item.setData(0, Qt.ToolTipRole, QVariant('a tip')))
    self.assertEqual(item.toolTip(0), 'a tip')
    self.assertEqual(item.toolTip(1), '')
    tip = self._asWritten(lambda: item.data(0, Qt.ToolTipRole))
    self.assertEqual(tip.toString(), 'a tip')
    self.assertEqual(
        self._asWritten(lambda: item.data(1, Qt.DisplayRole)).toString(),
        'second')
    self._asWritten(
        lambda: item.setData(1, Qt.ItemDataRole.UserRole, QVariant(42)))
    self.assertEqual(item.data(1, 256).toInt(), (42, True))
    self.assertFalse(item.data(0, 256).isValid())
    self._asWritten(
        lambda: item.setData(1, Qt.EditRole, QVariant('edited')))
    self.assertEqual(item.text(1), 'edited')

  def test_roles_by_number(self) -> None:
    """A role of a program's own is a whole number, as in C++."""
    from cutienator.QtCore import Qt, QVariant
    item = self._item()
    item.setData(0, Qt.UserRole + 1, QVariant(43))
    self.assertEqual(item.data(0, Qt.UserRole + 1).toInt(), (43, True))
    item.setData(0, 3, QVariant('by number'))
    self.assertEqual(
        self._asWritten(lambda: item.data(0, Qt.ToolTipRole)).toString(),
        'by number')

  def test_wrong_role_refused(self) -> None:
    """What is no role is refused in Python."""
    from cutienator.QtCore import QVariant
    item = self._item()
    with self.assertRaises(DispatchException):
      item.data(0, 'NoSuchRole')
    with self.assertRaises(DispatchException):
      item.setData(0, 'NoSuchRole', QVariant(1))

  def test_text_alignment(self) -> None:
    """'setTextAlignment' takes flags of the alignment, joined or not, as
    written, a join with other flags, and a number."""
    from cutienator.QtCore import Qt
    item = self._item()
    both = Qt.AlignRight | Qt.AlignTop
    self._asWritten(lambda: item.setTextAlignment(0, both))
    self.assertEqual(item.textAlignment(0), 0x22)
    self._asWritten(lambda: item.setTextAlignment(1, Qt.AlignHCenter))
    self.assertEqual(item.textAlignment(1), 0x4)
    item.setTextAlignment(0, Qt.AlignLeft | Qt.TextWordWrap)
    self.assertEqual(item.textAlignment(0), 0x1001)
    item.setTextAlignment(0, 0x84)
    self.assertEqual(item.textAlignment(0), 0x84)

  def test_too_wide_refused(self) -> None:
    """A number Qt's 'int' cannot hold is refused, not cut short to
    another column, role or flags."""
    from cutienator.QtCore import Qt, QVariant
    item = self._item()
    with self.assertRaises(OverflowError):
      item.data(2 ** 32, Qt.DisplayRole)
    with self.assertRaises(OverflowError):
      item.data(0, 2 ** 32 + 3)
    with self.assertRaises(OverflowError):
      item.setData(2 ** 32, Qt.ToolTipRole, QVariant('lost'))
    with self.assertRaises(OverflowError):
      item.setData(0, 2 ** 31, QVariant('lost'))
    with self.assertRaises(OverflowError):
      item.setTextAlignment(0, 2 ** 32 + 1)
    with self.assertRaises(OverflowError):
      item.setTextAlignment(-2 ** 31 - 1, Qt.AlignRight)
    self.assertEqual(item.toolTip(0), '')
    self.assertEqual(item.text(0), 'text')
    item.setData(0, 2 ** 31 - 1, QVariant(7))
    self.assertEqual(item.data(0, 2 ** 31 - 1).toInt(), (7, True))
    self.assertFalse(item.data(-1, Qt.DisplayRole).isValid())


class TestSqlModelRoles(_RolesTest):
  """The roles of 'data' of QSqlQueryModel and QSqlTableModel, on a
  database of SQLite in memory."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application and the database, of one table, 't', of two
    rows."""
    cls.app = _app()
    from cutienator.QtSql import QSqlDatabase, QSqlQuery
    cls.db = QSqlDatabase.addDatabase('QSQLITE', 'widgets-roles')
    cls.db.setDatabaseName(':memory:')
    if not cls.db.open():
      raise RuntimeError('SQLite opens no database in memory here')
    query = QSqlQuery(cls.db)
    for line in (
        'create table t (name text, n int)',
        "insert into t values ('anna', 3)",
        "insert into t values ('bo', 5)",
    ):
      if not query.exec(line):
        raise RuntimeError('SQLite refused %r' % line)

  @classmethod
  def tearDownClass(cls) -> None:
    """Closes the database."""
    cls.db.close()

  def test_query_model(self) -> None:
    """'QSqlQueryModel.data' takes a role Qt names, a number, and none."""
    from cutienator.QtCore import Qt
    from cutienator.QtSql import QSqlQueryModel
    model = QSqlQueryModel()
    model.setQuery('select name, n from t order by n', self.db)
    self.assertEqual(model.rowCount(), 2)
    first = model.index(0, 0)
    self.assertEqual(self._asWritten(
        lambda: model.data(first, Qt.DisplayRole)).toString(), 'anna')
    self.assertEqual(self._asWritten(
        lambda: model.data(first, Qt.EditRole)).toString(), 'anna')
    number = model.index(1, 1)
    self.assertEqual(self._asWritten(
        lambda: model.data(number, Qt.DisplayRole)).toInt(), (5, True))
    self.assertFalse(self._asWritten(
        lambda: model.data(first, Qt.ToolTipRole)).isValid())
    self.assertFalse(self._asWritten(
        lambda: model.data(first, Qt.UserRole)).isValid())
    self.assertEqual(model.data(first).toString(), 'anna')
    self.assertEqual(model.data(first, 0).toString(), 'anna')
    self.assertFalse(model.data(first, Qt.UserRole + 1).isValid())
    with self.assertRaises(DispatchException):
      model.data(first, 'NoSuchRole')
    with self.assertRaises(OverflowError):
      model.data(first, 2 ** 32)

  def test_table_model(self) -> None:
    """'QSqlTableModel.data' takes a role Qt names, a number, and none,
    and gives a value changed and not yet written to the table."""
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtSql import QSqlTableModel
    model = QSqlTableModel(None, self.db)
    model.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
    model.setTable('t')
    model.setSort(1, Qt.AscendingOrder)
    self.assertTrue(model.select())
    self.assertEqual(model.rowCount(), 2)
    second = model.index(1, 0)
    self.assertEqual(self._asWritten(
        lambda: model.data(second, Qt.DisplayRole)).toString(), 'bo')
    self.assertTrue(model.setData(second, QVariant('cy')))
    self.assertEqual(self._asWritten(
        lambda: model.data(second, Qt.EditRole)).toString(), 'cy')
    self.assertEqual(model.data(second).toString(), 'cy')
    self.assertEqual(model.data(second, 2).toString(), 'cy')
    model.revertAll()
    self.assertEqual(self._asWritten(
        lambda: model.data(second, Qt.EditRole)).toString(), 'bo')
    self.assertEqual(self._asWritten(lambda: model.data(
        model.index(0, 1), Qt.DisplayRole)).toInt(), (3, True))
    with self.assertRaises(DispatchException):
      model.data(second, 'NoSuchRole')
    with self.assertRaises(OverflowError):
      model.data(second, -2 ** 31 - 1)
