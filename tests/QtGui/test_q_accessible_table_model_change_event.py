"""
TestQAccessibleTableModelChangeEvent asks each function of
QAccessibleTableModelChangeEvent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QAccessibleTableModelChangeEvent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAccessibleTableModelChangeEvent(CharonTest):
  """The functions of QAccessibleTableModelChangeEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAccessibleTableModelChangeEvent(
        QObject(),
        QAccessibleTableModelChangeEvent.ModelChangeType.DataChanged)
    self.other = QAccessibleTableModelChangeEvent(
        QObject(),
        QAccessibleTableModelChangeEvent.ModelChangeType.ColumnsRemoved)

  def test_model_change_type(self) -> None:
    """What 'modelChangeType' answers."""
    one, other = self.one, self.other
    #  ModelChangeType QAccessibleTableModelChangeEvent::modelChangeType()
    #      const
    self.assertAnswer(
        one.modelChangeType(),
        QAccessibleTableModelChangeEvent.ModelChangeType.DataChanged)
    self.assertAnswer(
        other.modelChangeType(),
        QAccessibleTableModelChangeEvent.ModelChangeType.ColumnsRemoved)

  def test_first_row(self) -> None:
    """What 'firstRow' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTableModelChangeEvent::firstRow() const
    self.assertAnswer(one.firstRow(), -1)
    self.assertAnswer(other.firstRow(), -1)

  def test_first_column(self) -> None:
    """What 'firstColumn' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTableModelChangeEvent::firstColumn() const
    self.assertAnswer(one.firstColumn(), -1)
    self.assertAnswer(other.firstColumn(), -1)

  def test_last_row(self) -> None:
    """What 'lastRow' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTableModelChangeEvent::lastRow() const
    self.assertAnswer(one.lastRow(), -1)
    self.assertAnswer(other.lastRow(), -1)

  def test_last_column(self) -> None:
    """What 'lastColumn' answers."""
    one, other = self.one, self.other
    #  int QAccessibleTableModelChangeEvent::lastColumn() const
    self.assertAnswer(one.lastColumn(), -1)
    self.assertAnswer(other.lastColumn(), -1)

  def test_set_model_change_type(self) -> None:
    """What 'setModelChangeType' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTableModelChangeEvent::setModelChangeType(
    #      ModelChangeType changeType)
    one.setModelChangeType(
        QAccessibleTableModelChangeEvent.ModelChangeType.DataChanged)
    other.setModelChangeType(
        QAccessibleTableModelChangeEvent.ModelChangeType.ColumnsRemoved)

  def test_set_first_row(self) -> None:
    """What 'setFirstRow' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTableModelChangeEvent::setFirstRow(int row)
    one.setFirstRow(2)
    self.assertAnswer(one.firstRow(), 2)
    other.setFirstRow(3)
    self.assertAnswer(other.firstRow(), 3)

  def test_set_first_column(self) -> None:
    """What 'setFirstColumn' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTableModelChangeEvent::setFirstColumn(int col)
    one.setFirstColumn(2)
    self.assertAnswer(one.firstColumn(), 2)
    other.setFirstColumn(3)
    self.assertAnswer(other.firstColumn(), 3)

  def test_set_last_row(self) -> None:
    """What 'setLastRow' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTableModelChangeEvent::setLastRow(int row)
    one.setLastRow(2)
    self.assertAnswer(one.lastRow(), 2)
    other.setLastRow(3)
    self.assertAnswer(other.lastRow(), 3)

  def test_set_last_column(self) -> None:
    """What 'setLastColumn' answers."""
    one, other = self.one, self.other
    #  void QAccessibleTableModelChangeEvent::setLastColumn(int col)
    one.setLastColumn(2)
    self.assertAnswer(one.lastColumn(), 2)
    other.setLastColumn(3)
    self.assertAnswer(other.lastColumn(), 3)

  def test_made(self) -> None:
    """What a new QAccessibleTableModelChangeEvent answers."""
    #  QAccessibleTableModelChangeEvent::QAccessibleTableModelChangeEvent(QOb
    #      ject *obj, ModelChangeType changeType)
    obj3 = QObject()
    made = QAccessibleTableModelChangeEvent(
        obj3, QAccessibleTableModelChangeEvent.ModelChangeType.DataChanged)
    obj4 = QObject()
    made = QAccessibleTableModelChangeEvent(
        obj4,
        QAccessibleTableModelChangeEvent.ModelChangeType.ColumnsRemoved)
    self.assertAnswer(
        made.modelChangeType(),
        QAccessibleTableModelChangeEvent.ModelChangeType.ColumnsRemoved)
