"""
TestLedgerByHandQtGui2 tests the missing items of the ledger of QtGui
written by hand on 2026-12-07 (group qtgui-2): the roles Qt declares as
'int', taken as members of 'Qt.ItemDataRole' (and of
'QFileSystemModel.Roles') by QStandardItem, QStandardItemModel and
QFileSystemModel. They run against the real target files; every ritual
they call is one RitualGenerator wrote. The tests of QRhi's 'beginFrame'
and 'beginOffscreenFrame' with 'QRhi.BeginFrameFlag' went on 2026-12-08
with the class files of that time, to archive/tests/removed_20261212.py;
'beginOffscreenFrame' is written anew since 2026-12-15 and is tested in
tests/test_ledger_eldritch_render_target.py.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest
from worktoy.waitaminute.dispatch import DispatchException

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


def _app() -> Any:
  """Gives the application of the tests, made once: a QGuiApplication,
  which the models of QtGui want."""
  from cutienator.QtCore import QCoreApplication
  found = QCoreApplication.instance()
  if found is None:
    from cutienator.QtGui import QGuiApplication
    found = QGuiApplication(sys.argv[:1])
  return found


class TestLedgerByHandQtGui2(BaseTest):
  """The missing items of QtGui of group qtgui-2, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the models want."""
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def test_standard_item_data_role(self) -> None:
    """QStandardItem's 'data' and 'setData' take a member of
    Qt.ItemDataRole, and still a whole number."""
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtGui import QStandardItem
    item = QStandardItem('abc')
    self.assertEqual(item.data(Qt.ItemDataRole.DisplayRole).toString(),
                     'abc')
    self.assertEqual(item.data(Qt.DisplayRole).toString(), 'abc')
    self.assertEqual(item.data(Qt.EditRole).toString(), 'abc')
    item.setData(QVariant('tip'), Qt.ToolTipRole)
    self.assertEqual(item.toolTip(), 'tip')
    self.assertEqual(item.data(Qt.ToolTipRole).toString(), 'tip')
    self.assertEqual(item.data(3).toString(), 'tip')
    item.setData(QVariant('shown'), Qt.DisplayRole)
    self.assertEqual(item.text(), 'shown')
    #  The whole number form stays, for a role of a program's own.
    item.setData(QVariant(7), Qt.UserRole + 3)
    self.assertEqual(item.data(Qt.UserRole + 3).toInt()[0], 7)
    self.assertFalse(item.data(Qt.UserRole + 4).isValid())
    #  Left out, the role is Qt's Qt::UserRole + 1, as in C++.
    item.setData(QVariant('own'))
    self.assertEqual(item.data().toString(), 'own')
    self.assertEqual(item.data(Qt.UserRole + 1).toString(), 'own')
    #  A name Qt gives in Qt::ItemDataRole is that member, as everywhere
    #  an enum is taken; a name Qt does not give is refused.
    self.assertEqual(item.data('ToolTipRole').toString(), 'tip')
    with self.assertRaises(DispatchException):
      item.data('NoSuchRole')
    with self.assertRaises(DispatchException):
      item.data(None)
    with self.assertRaises(DispatchException):
      item.setData(QVariant('x'), 1.5)
    #  A role out of Qt's 'int' is refused, not cut to another role.
    self.assertFalse(item.data(-2 ** 31).isValid())
    self.assertFalse(item.data(2 ** 31 - 1).isValid())
    with self.assertRaises(OverflowError):
      item.data(2 ** 32)
    with self.assertRaises(OverflowError):
      item.data(-2 ** 31 - 1)
    with self.assertRaises(OverflowError):
      item.setData(QVariant('x'), 2 ** 31)
    self.assertEqual(item.text(), 'shown')
    #  A role given by its keyword is sorted as one given by position.
    item.setData(QVariant('by keyword'), role=Qt.WhatsThisRole)
    self.assertEqual(item.whatsThis(), 'by keyword')
    self.assertEqual(item.data(role=Qt.WhatsThisRole).toString(),
                     'by keyword')
    self.assertEqual(item.data(role=Qt.UserRole + 3).toInt()[0], 7)
    with self.assertRaises(DispatchException):
      item.data(role='NoSuchRole')
    with self.assertRaises(DispatchException):
      item.setData(QVariant('x'), role=None)
    with self.assertRaises(OverflowError):
      item.data(role=2 ** 40)

  def test_standard_item_model_data_role(self) -> None:
    """QStandardItemModel's 'data' and 'setSortRole' take a member of
    Qt.ItemDataRole, and still a whole number."""
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtGui import QStandardItem, QStandardItemModel
    model = QStandardItemModel()
    item = QStandardItem('b')
    item.setData(QVariant('tip of b'), Qt.ToolTipRole)
    item.setData(QVariant(2), Qt.UserRole + 1)
    model.appendRow(item)
    index = model.index(0, 0)
    self.assertEqual(model.data(index).toString(), 'b')
    self.assertEqual(model.data(index, Qt.DisplayRole).toString(), 'b')
    self.assertEqual(model.data(index, Qt.ToolTipRole).toString(),
                     'tip of b')
    self.assertEqual(model.data(index, 3).toString(), 'tip of b')
    self.assertEqual(model.data(index, Qt.UserRole + 1).toInt()[0], 2)
    self.assertEqual(model.sortRole(), 0)
    model.setSortRole(Qt.EditRole)
    self.assertEqual(model.sortRole(), 2)
    model.setSortRole(Qt.ItemDataRole.ToolTipRole)
    self.assertEqual(model.sortRole(), 3)
    model.setSortRole(Qt.UserRole + 1)
    self.assertEqual(model.sortRole(), 257)
    model.setSortRole('EditRole')
    self.assertEqual(model.sortRole(), 2)
    with self.assertRaises(DispatchException):
      model.setSortRole('NoSuchRole')
    with self.assertRaises(DispatchException):
      model.setSortRole(None)
    with self.assertRaises(DispatchException):
      model.data(index, 1.5)
    with self.assertRaises(OverflowError):
      model.data(index, 2 ** 32)
    with self.assertRaises(OverflowError):
      model.setSortRole(2 ** 40)
    self.assertEqual(model.sortRole(), 2)
    #  A role given by its keyword is sorted as one given by position.
    self.assertEqual(model.data(index, role=Qt.ToolTipRole).toString(),
                     'tip of b')
    self.assertEqual(model.data(index, role=Qt.UserRole + 1).toInt()[0],
                     2)
    self.assertEqual(model.data(index, role=3).toString(), 'tip of b')
    with self.assertRaises(DispatchException):
      model.data(index, role=None)
    with self.assertRaises(OverflowError):
      model.data(index, role=2 ** 40)

  def test_standard_item_model_sorts_by_role(self) -> None:
    """The sort role set from a member is the role Qt sorts by."""
    from cutienator.QtCore import Qt, QVariant
    from cutienator.QtGui import QStandardItem, QStandardItemModel
    model = QStandardItemModel()
    for text, tip in (('a', '3'), ('b', '1'), ('c', '2')):
      item = QStandardItem(text)
      item.setData(QVariant(tip), Qt.ToolTipRole)
      model.appendRow(item)
    model.setSortRole(Qt.ToolTipRole)
    model.sort(0)
    shown = [model.data(model.index(row, 0)).toString()
             for row in range(3)]
    self.assertEqual(shown, ['b', 'c', 'a'])

  def test_file_system_model_roles(self) -> None:
    """QFileSystemModel's 'data' and 'myComputer' take a member of
    Qt.ItemDataRole or of QFileSystemModel.Roles, and still a whole
    number."""
    from cutienator.QtCore import Qt
    from cutienator.QtGui import QFileSystemModel
    model = QFileSystemModel()
    computer = model.myComputer().toString()
    self.assertEqual(model.myComputer(Qt.DisplayRole).toString(),
                     computer)
    self.assertEqual(model.myComputer(0).toString(), computer)
    #  Qt answers no role but the two it knows.
    self.assertFalse(model.myComputer(Qt.ToolTipRole).isValid())
    self.assertEqual(
        model.myComputer(QFileSystemModel.Roles.FileIconRole).typeName(),
        model.myComputer(Qt.DecorationRole).typeName(),
    )
    folder = tempfile.mkdtemp()
    try:
      root = model.setRootPath(folder)
      self.assertTrue(root.isValid())
      self.assertEqual(
          model.data(root, QFileSystemModel.FilePathRole).toString(),
          model.filePath(root),
      )
      self.assertEqual(
          model.data(root, QFileSystemModel.Roles.FileNameRole).toString(),
          model.fileName(root),
      )
      self.assertEqual(model.data(root, 258).toString(),
                       model.fileName(root))
      self.assertEqual(model.data(root, Qt.DisplayRole).toString(),
                       model.data(root).toString())
      self.assertEqual(model.data(root, Qt.DisplayRole).toString(),
                       model.data(root, 0).toString())
      self.assertEqual(model.data(root, Qt.EditRole).toString(),
                       model.fileName(root))
      with self.assertRaises(DispatchException):
        model.data(root, 'NoSuchRole')
      with self.assertRaises(DispatchException):
        model.data(root, None)
      with self.assertRaises(DispatchException):
        model.myComputer(1.5)
      with self.assertRaises(OverflowError):
        model.myComputer(2 ** 32)
      with self.assertRaises(OverflowError):
        model.data(root, -2 ** 31 - 1)
      #  A role given by its keyword is sorted as one given by position.
      self.assertEqual(model.data(root, role=258).toString(),
                       model.fileName(root))
      self.assertEqual(model.myComputer(role=0).toString(), computer)
      self.assertEqual(
          model.data(root, role=QFileSystemModel.FilePathRole).toString(),
          model.filePath(root),
      )
      with self.assertRaises(DispatchException):
        model.myComputer(role='NoSuchRole')
    finally:
      os.rmdir(folder)


if __name__ == '__main__':  # pragma: no cover
  unittest.main()
