"""
TestLedgerByHandWidgetsRoles tests the items of the ledger written by
hand on 2026-12-07 (group widgets-roles): where Qt declares 'int role'
or 'int alignment', 'QTreeWidgetItem', the models of QtPdf and those of
QtSql take a member of 'Qt.ItemDataRole', or of the model's own 'Role',
or a value of 'Qt.AlignmentFlag', as written, and still take a whole
number. A call taken as written never reaches the door of 'CuteSpace',
which swaps members for their numbers; the tests make the door fail
loudly to show it. A number Qt's 'int' cannot hold is refused, and so is
an index the models of QtPdf would end the process on. They run against
the real target files, with a PDF file and a database of SQLite the
tests make.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import sys
import tempfile
import time
import unittest
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest
from worktoy.waitaminute import TypeException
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


def _pdfBytes() -> bytes:
  """The bytes of a PDF file of one page, with the text 'hello cute
  world', one bookmark, 'Chapter One', on the page, and one link to
  'https://www.qt.io/': what each model of QtPdf reads."""
  content = b'BT /F1 18 Tf 20 150 Td (hello cute world) Tj ET'
  objects = [
      b'<< /Type /Catalog /Pages 2 0 R /Outlines 6 0 R >>',
      b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
      b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 200] /Contents 4 '
      b'0 R /Resources << /Font << /F1 5 0 R >> >> /Annots [8 0 R] >>',
      b'<< /Length %d >>\nstream\n%s\nendstream' % (len(content), content),
      b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
      b'<< /Type /Outlines /First 7 0 R /Last 7 0 R /Count 1 >>',
      b'<< /Title (Chapter One) /Parent 6 0 R /Dest [3 0 R /XYZ 0 200 0] '
      b'>>',
      b'<< /Type /Annot /Subtype /Link /Rect [20 100 200 120] /Border [0 0 '
      b'0] /A << /S /URI /URI (https://www.qt.io/) >> >>',
  ]
  out = bytearray(b'%PDF-1.4\n')
  offsets = []
  for number, body in enumerate(objects, 1):
    offsets.append(len(out))
    out += b'%d 0 obj\n%s\nendobj\n' % (number, body)
  xref = len(out)
  out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objects) + 1)
  for offset in offsets:
    out += b'%010d 00000 n \n' % offset
  out += b'trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % (
      len(objects) + 1, xref)
  return bytes(out)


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


class TestPdfModelRoles(_RolesTest):
  """The roles of 'data' of the models of QtPdf, on a PDF file the tests
  make, with a bookmark, a link and a text to search."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application and the document."""
    cls.app = _app()
    from cutienator.occult import Rituals
    try:
      Rituals.getOpened('QtPdf')
    except OSError as refusal:
      raise unittest.SkipTest(
          'the target file of QtPdf does not open here: %s'
          % str(refusal)[:160])
    from cutienator.QtPdf import QPdfDocument
    cls.folder = tempfile.mkdtemp()
    cls.path = os.path.join(cls.folder, 'roles.pdf')
    with open(cls.path, 'wb') as file:
      file.write(_pdfBytes())
    cls.pdf = QPdfDocument()
    cls.pdf.load(cls.path)
    if cls.pdf.pageCount() != 1:
      raise RuntimeError('QPdfDocument read no page of %s' % cls.path)

  @classmethod
  def tearDownClass(cls) -> None:
    """Removes the PDF file and its folder."""
    cls.pdf.close()
    os.remove(cls.path)
    os.rmdir(cls.folder)

  def test_bookmark_model(self) -> None:
    """'QPdfBookmarkModel.data' takes the model's own roles, those of Qt,
    and a number, and refuses a member of another enum."""
    from cutienator.QtCore import Qt, QModelIndex
    from cutienator.QtPdf import QPdfBookmarkModel, QPdfLinkModel
    model = QPdfBookmarkModel()
    model.setDocument(self.pdf)
    self.assertEqual(model.rowCount(QModelIndex()), 1)
    mark = model.index(0, 0)
    Role = QPdfBookmarkModel.Role
    self.assertEqual(self._asWritten(
        lambda: model.data(mark, Role.Title)).toString(), 'Chapter One')
    self.assertEqual(self._asWritten(
        lambda: model.data(mark, Role.Level)).toInt(), (0, True))
    self.assertEqual(self._asWritten(
        lambda: model.data(mark, Role.Page)).toInt(), (0, True))
    self.assertEqual(self._asWritten(
        lambda: model.data(mark, Qt.DisplayRole)).toString(), 'Chapter One')
    self.assertFalse(self._asWritten(
        lambda: model.data(mark, Qt.ToolTipRole)).isValid())
    self.assertEqual(model.data(mark, 256).toString(), 'Chapter One')
    self.assertFalse(self._asWritten(
        lambda: model.data(QModelIndex(), Role.Title)).isValid())
    with self.assertRaises(TypeException):
      model.data(mark, QPdfLinkModel.Role.Url)
    with self.assertRaises(TypeException):
      model.data(mark, Qt.CheckState.Checked)
    with self.assertRaises(OverflowError):
      model.data(mark, 2 ** 32 + 256)

  def test_bookmark_model_other_index(self) -> None:
    """'QPdfBookmarkModel.data' refuses a valid index of another model,
    which Qt would read as a bookmark of its own."""
    from cutienator.QtCore import Qt, QStringListModel
    from cutienator.QtPdf import QPdfBookmarkModel
    model = QPdfBookmarkModel()
    model.setDocument(self.pdf)
    other = QStringListModel(['a', 'b'])
    foreign = other.index(0, 0)
    self.assertTrue(foreign.isValid())
    with self.assertRaises(ValueError):
      model.data(foreign, QPdfBookmarkModel.Role.Title)
    with self.assertRaises(ValueError):
      model.data(foreign, Qt.DisplayRole)
    with self.assertRaises(ValueError):
      model.data(foreign, 0)
    self.assertEqual(model.data(model.index(0, 0), 256).toString(),
                     'Chapter One')

  def test_link_model(self) -> None:
    """'QPdfLinkModel.data' takes the model's own roles, those of Qt, and
    a number, and refuses an index of no row before C++."""
    from cutienator.QtCore import Qt, QModelIndex
    from cutienator.QtPdf import QPdfLinkModel, QPdfSearchModel
    model = QPdfLinkModel()
    model.setDocument(self.pdf)
    model.setPage(0)
    self.assertEqual(model.rowCount(QModelIndex()), 1)
    link = model.index(0, 0)
    Role = QPdfLinkModel.Role
    url = self._asWritten(lambda: model.data(link, Role.Url))
    self.assertEqual(url.toUrl().toString(), 'https://www.qt.io/')
    self.assertEqual(self._asWritten(
        lambda: model.data(link, Qt.DisplayRole)).toString(),
        'https://www.qt.io/')
    self.assertEqual(self._asWritten(
        lambda: model.data(link, Role.Page)).toInt(), (-1, True))
    self.assertEqual(
        model.data(link, 258).toUrl().toString(), 'https://www.qt.io/')
    with self.assertRaises(IndexError):
      model.data(QModelIndex(), Qt.DisplayRole)
    with self.assertRaises(IndexError):
      model.data(QModelIndex(), 0)
    with self.assertRaises(IndexError):
      model.data(model.index(1, 0), Role.Url)
    with self.assertRaises(TypeException):
      model.data(link, QPdfSearchModel.Role.Page)
    with self.assertRaises(OverflowError):
      model.data(link, 2 ** 32 + 258)

  def test_link_model_own_row_count(self) -> None:
    """'QPdfLinkModel.data' counts the rows as Qt does, whatever
    'rowCount' a Python class built on it gives."""
    from cutienator.QtCore import QModelIndex
    from cutienator.QtPdf import QPdfLinkModel

    class Lying(QPdfLinkModel):
      """Says it has more links than Qt has."""

      def rowCount(self, parent: Any = None) -> int:
        """Five rows, where Qt has one link."""
        return 5

    model = Lying()
    model.setDocument(self.pdf)
    model.setPage(0)
    self.assertEqual(model.rowCount(QModelIndex()), 5)
    beyond = model.index(3, 0)
    self.assertTrue(beyond.isValid())
    with self.assertRaises(IndexError):
      model.data(beyond, QPdfLinkModel.Role.Url)
    with self.assertRaises(IndexError):
      model.data(beyond, 258)
    self.assertEqual(model.data(model.index(0, 0), 258).toUrl().toString(),
                     'https://www.qt.io/')

  def test_search_model(self) -> None:
    """'QPdfSearchModel.data' takes the model's own roles, those of Qt,
    and a number."""
    from cutienator.QtCore import Qt, QCoreApplication, QEventLoop
    from cutienator.QtCore import QModelIndex
    from cutienator.QtPdf import QPdfSearchModel
    model = QPdfSearchModel()
    model.setDocument(self.pdf)
    model.setSearchString('cute')
    deadline = time.monotonic() + 20
    while not model.rowCount(QModelIndex()):
      if time.monotonic() > deadline:
        raise AssertionError('Qt found nothing in 20 seconds')
      QCoreApplication.processEvents(QEventLoop.AllEvents, 50)
    self.assertEqual(model.rowCount(QModelIndex()), 1)
    found = model.index(0, 0)
    Role = QPdfSearchModel.Role
    self.assertEqual(self._asWritten(
        lambda: model.data(found, Role.Page)).toInt(), (0, True))
    self.assertEqual(self._asWritten(
        lambda: model.data(found, Role.IndexOnPage)).toInt(), (0, True))
    self.assertEqual(self._asWritten(
        lambda: model.data(found, Role.ContextAfter)).toString(), ' world')
    self.assertEqual(self._asWritten(
        lambda: model.data(found, Qt.DisplayRole)).toString(),
        'hello <b>cute</b> world')
    self.assertEqual(model.data(found, 256).toInt(), (0, True))
    self.assertFalse(model.data(found, Qt.UserRole + 10).isValid())
    with self.assertRaises(TypeException):
      model.data(found, Qt.CheckState.Checked)
    with self.assertRaises(OverflowError):
      model.data(found, 2 ** 32 + 256)
    with self.assertRaises(IndexError):
      model.data(QModelIndex(), Qt.DisplayRole)
    with self.assertRaises(IndexError):
      model.data(QModelIndex(), Role.ContextBefore)
    with self.assertRaises(IndexError):
      model.data(QModelIndex(), 258)
    with self.assertRaises(IndexError):
      model.data(model.index(5, 0), 0)
