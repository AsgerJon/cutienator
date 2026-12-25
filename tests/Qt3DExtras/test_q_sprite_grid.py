"""
TestQSpriteGrid asks each function of QSpriteGrid what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DExtras import QSpriteGrid
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSpriteGrid(CharonTest):
  """The functions of QSpriteGrid."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSpriteGrid()
    self.other = QSpriteGrid()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::QSpriteGrid::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSpriteGrid.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSpriteGrid.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSpriteGrid.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSpriteGrid.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::QSpriteGrid::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_rows(self) -> None:
    """What 'rows' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteGrid::rows() const
    self.assertAnswer(one.rows(), 1)
    self.assertAnswer(other.rows(), 1)

  def test_columns(self) -> None:
    """What 'columns' answers."""
    one, other = self.one, self.other
    #  int Qt3DExtras::QSpriteGrid::columns() const
    self.assertAnswer(one.columns(), 1)
    self.assertAnswer(other.columns(), 1)

  def test_set_rows(self) -> None:
    """What 'setRows' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteGrid::setRows(int rows)
    one.setRows(2)
    self.assertAnswer(one.rows(), 2)
    other.setRows(3)
    self.assertAnswer(other.rows(), 3)

  def test_set_columns(self) -> None:
    """What 'setColumns' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteGrid::setColumns(int columns)
    one.setColumns(2)
    self.assertAnswer(one.columns(), 2)
    other.setColumns(3)
    self.assertAnswer(other.columns(), 3)

  def test_made(self) -> None:
    """What a new QSpriteGrid answers."""
    #  Qt3DExtras::QSpriteGrid::QSpriteGrid(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSpriteGrid(parent)
    parent2 = QNode()
    made = QSpriteGrid(parent2)
    made = QSpriteGrid()

  def test_rows_changed(self) -> None:
    """What 'rowsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteGrid::rowsChanged(int rows)
    self.assertEmits(one.rowsChanged, (2,), (2,))
    self.assertEmits(other.rowsChanged, (3,), (3,))

  def test_columns_changed(self) -> None:
    """What 'columnsChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::QSpriteGrid::columnsChanged(int columns)
    self.assertEmits(one.columnsChanged, (2,), (2,))
    self.assertEmits(other.columnsChanged, (3,), (3,))
