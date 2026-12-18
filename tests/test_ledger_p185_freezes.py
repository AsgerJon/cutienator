"""
TestLedgerP185Freezes tests the functions that ran for long, or without
end, on a number far out: a span of a table view past the cells of its
model, which Qt went through cell by cell at every drawing, is refused
with IndexError; a cursor moved 'NoMove' many times answers at once, and
in a hidden block with visual navigation answers at all; and the empty rows
of a form up to a row far past the last are made in a time that grows with
their count, not with its square. Cured by hand on 2026-12-18 (the ledger's
P185).
What each test expects was first seen with Qt 6.12.0.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import time

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication
from cutienator.QtGui import QStandardItem, QStandardItemModel
from cutienator.QtGui import QTextCursor, QTextDocument
from cutienator.QtWidgets import QApplication, QFormLayout, QLabel
from cutienator.QtWidgets import QSpacerItem, QTableView, QTableWidget
from cutienator.QtWidgets import QVBoxLayout, QWidget

#  The largest int: a span to it never ended, a cursor moved so often ran
#  for minutes.
F = 2 ** 31 - 1
Move = QTextCursor.MoveOperation
Mode = QTextCursor.MoveMode
Role = QFormLayout.ItemRole


class TestLedgerP185Freezes(BaseTest):
  """Tests of numbers far out that Qt took for long, or without end."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _view() -> QTableView:
    """A table view of a model of two rows and two columns."""
    model = QStandardItemModel(2, 2)
    for row in range(2):
      for column in range(2):
        model.setItem(row, column, QStandardItem('%d%d' % (row, column)))
    view = QTableView()
    view.setModel(model)
    view.resize(200, 200)
    return view

  @staticmethod
  def _cursor() -> QTextCursor:
    """A cursor at the start of a text of two lines."""
    document = QTextDocument()
    document.setPlainText('abc\ndef')
    return QTextCursor(document)

  @staticmethod
  def _form() -> tuple:
    """A widget with a form of one row."""
    host = QWidget()
    form = QFormLayout(host)
    form.addRow('a', QLabel('b'))
    return host, form

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TABLE VIEWS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_span_far(self) -> None:
    """A span past the rows or columns of the model is refused."""
    view = self._view()
    for span in ((0, 0, F, F), (1, 1, F, 1), (F, F, 2, 2), (1, 1, 2, 1),
                 (0, 1, 1, 2), (2, 0, 2, 1)):
      with self.assertRaises(IndexError):
        view.setSpan(*span)
    self.assertEqual(view.rowSpan(1, 1), 1)
    view.setSpan(0, 0, 2, 2)
    self.assertEqual(view.rowSpan(0, 0), 2)
    self.assertEqual(view.columnSpan(0, 0), 2)
    self.assertFalse(view.grab().isNull())

  def test_span_as_in_qt(self) -> None:
    """A span of one cell takes one away; Qt passes over one below 1."""
    view = self._view()
    view.setSpan(0, 0, 2, 1)
    view.setSpan(0, 0, 1, 1)
    self.assertEqual(view.rowSpan(0, 0), 1)
    view.setSpan(F, F, 1, 1)
    for span in ((-1, 0, 2, 2), (0, -1, 2, 2), (0, 0, 0, 2), (0, 0, 2, -5)):
      view.setSpan(*span)
      self.assertEqual(view.rowSpan(0, 0), 1)
      self.assertEqual(view.columnSpan(0, 0), 1)

  def test_span_before_model(self) -> None:
    """A span set before the model is refused: there are no cells yet."""
    view = QTableView()
    with self.assertRaises(IndexError):
      view.setSpan(0, 0, 2, 2)
    view.setModel(self._view().model())
    view.setSpan(0, 0, 2, 2)
    self.assertEqual(view.rowSpan(0, 0), 2)

  def test_span_table_widget(self) -> None:
    """A table widget is held to its rows and columns the same way."""
    table = QTableWidget(3, 3)
    with self.assertRaises(IndexError):
      table.setSpan(1, 1, F, 1)
    with self.assertRaises(IndexError):
      QTableWidget().setSpan(0, 0, 2, 2)
    table.setSpan(1, 1, 2, 2)
    self.assertEqual(table.rowSpan(1, 1), 2)
    table.resize(200, 200)
    self.assertFalse(table.grab().isNull())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  TEXT CURSORS # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_no_move_far(self) -> None:
    """'NoMove' many times answers at once, as once."""
    for mode in (Mode.MoveAnchor, Mode.KeepAnchor):
      cursor = self._cursor()
      cursor.setPosition(2)
      began = time.perf_counter()
      self.assertTrue(cursor.movePosition(Move.NoMove, mode, F))
      self.assertLess(time.perf_counter() - began, 2.0)
      self.assertEqual(cursor.position(), 2)
    cursor = self._cursor()
    self.assertTrue(cursor.movePosition(Move.NoMove, Mode.MoveAnchor, 0))

  def test_no_move_hidden(self) -> None:
    """'NoMove' in a hidden block with visual navigation answers."""
    document = QTextDocument()
    document.setPlainText('abc\ndef\nghi')
    document.findBlockByNumber(1).setVisible(False)
    cursor = QTextCursor(document)
    cursor.setPosition(5)
    cursor.setVisualNavigation(True)
    self.assertTrue(cursor.movePosition(Move.NoMove))
    self.assertEqual(cursor.position(), 5)
    self.assertTrue(cursor.visualNavigation())
    self.assertTrue(cursor.movePosition(Move.NextCharacter))
    self.assertEqual(cursor.position(), 7)

  def test_moves_far_stop(self) -> None:
    """A move that goes somewhere stops where the text does, as in Qt."""
    for op, where in ((Move.NextCharacter, 7), (Move.Down, 4),
                      (Move.NextWord, 7), (Move.NextCell, 0)):
      cursor = self._cursor()
      self.assertFalse(cursor.movePosition(op, Mode.MoveAnchor, F))
      self.assertEqual(cursor.position(), where)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  FORMS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_form_far_rows(self) -> None:
    """The empty rows up to a row far past the last are made quickly."""
    host, form = self._form()
    label = QLabel('c')
    began = time.perf_counter()
    form.setWidget(160000, Role.FieldRole, label)
    form.setLayout(200000, Role.LabelRole, QVBoxLayout())
    form.setItem(250000, Role.SpanningRole, QSpacerItem(1, 1))
    #  Qt took 7.4 seconds for the first alone.
    self.assertLess(time.perf_counter() - began, 2.0)
    self.assertEqual(form.rowCount(), 250001)
    self.assertIs(form.itemAt(160000, Role.FieldRole).widget(), label)
    self.assertIsNotNone(form.itemAt(200000, Role.LabelRole).layout())
    self.assertIsNotNone(form.itemAt(250000, Role.SpanningRole))
    for row in (1, 1023, 1024, 159999, 160001, 249999):
      for role in (Role.LabelRole, Role.FieldRole):
        self.assertIsNone(form.itemAt(row, role))

  def test_form_near_rows(self) -> None:
    """A row near the last is made as before, with the rows between."""
    host, form = self._form()
    form.setWidget(3, Role.FieldRole, QLabel('c'))
    self.assertEqual(form.rowCount(), 4)
    form.setWidget(1027, Role.LabelRole, QLabel('d'))
    form.setWidget(1028, Role.LabelRole, QLabel('e'))
    form.setWidget(2053, Role.LabelRole, QLabel('f'))
    self.assertEqual(form.rowCount(), 2054)
    self.assertEqual(form.itemAt(1027, Role.LabelRole).widget().text(), 'd')
    self.assertEqual(form.itemAt(2053, Role.LabelRole).widget().text(), 'f')
    self.assertIsNone(form.itemAt(2052, Role.LabelRole))
