"""
TestQVBarModelMapper asks each function of QVBarModelMapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBarSeries, QVBarModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQVBarModelMapper(CharonTest):
  """The functions of QVBarModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVBarModelMapper()
    self.other = QVBarModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVBarModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVBarModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVBarModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVBarModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVBarModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVBarModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QVBarModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QAbstractBarSeries *QVBarModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first_bar_set_column(self) -> None:
    """What 'firstBarSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVBarModelMapper::firstBarSetColumn() const
    self.assertAnswer(one.firstBarSetColumn(), -1)
    self.assertAnswer(other.firstBarSetColumn(), -1)

  def test_last_bar_set_column(self) -> None:
    """What 'lastBarSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVBarModelMapper::lastBarSetColumn() const
    self.assertAnswer(one.lastBarSetColumn(), -1)
    self.assertAnswer(other.lastBarSetColumn(), -1)

  def test_first_row(self) -> None:
    """What 'firstRow' answers."""
    one, other = self.one, self.other
    #  int QVBarModelMapper::firstRow() const
    self.assertAnswer(one.firstRow(), 0)
    self.assertAnswer(other.firstRow(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QVBarModelMapper::rowCount() const
    self.assertAnswer(one.rowCount(), -1)
    self.assertAnswer(other.rowCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setSeries(QAbstractBarSeries *series)
    series = QBarSeries()
    one.setSeries(series)
    series2 = QBarSeries()
    other.setSeries(series2)

  def test_set_first_bar_set_column(self) -> None:
    """What 'setFirstBarSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setFirstBarSetColumn(int firstBarSetColumn)
    one.setFirstBarSetColumn(2)
    self.assertAnswer(one.firstBarSetColumn(), 2)
    self.assertAnswer(one.firstBarSetSection(), 2)
    other.setFirstBarSetColumn(3)
    self.assertAnswer(other.firstBarSetColumn(), 3)
    self.assertAnswer(other.firstBarSetSection(), 3)

  def test_set_last_bar_set_column(self) -> None:
    """What 'setLastBarSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setLastBarSetColumn(int lastBarSetColumn)
    one.setLastBarSetColumn(2)
    self.assertAnswer(one.lastBarSetColumn(), 2)
    self.assertAnswer(one.lastBarSetSection(), 2)
    other.setLastBarSetColumn(3)
    self.assertAnswer(other.lastBarSetColumn(), 3)
    self.assertAnswer(other.lastBarSetSection(), 3)

  def test_set_first_row(self) -> None:
    """What 'setFirstRow' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setFirstRow(int firstRow)
    one.setFirstRow(2)
    self.assertAnswer(one.firstRow(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstRow(3)
    self.assertAnswer(other.firstRow(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::setRowCount(int rowCount)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QVBarModelMapper answers."""
    #  QVBarModelMapper::QVBarModelMapper(QObject *parent)
    parent = QObject()
    made = QVBarModelMapper(parent)
    parent2 = QObject()
    made = QVBarModelMapper(parent2)
    made = QVBarModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_first_bar_set_column_changed(self) -> None:
    """What 'firstBarSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::firstBarSetColumnChanged()
    self.assertEmits(one.firstBarSetColumnChanged, (), ())
    self.assertEmits(other.firstBarSetColumnChanged, (), ())

  def test_last_bar_set_column_changed(self) -> None:
    """What 'lastBarSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::lastBarSetColumnChanged()
    self.assertEmits(one.lastBarSetColumnChanged, (), ())
    self.assertEmits(other.lastBarSetColumnChanged, (), ())

  def test_first_row_changed(self) -> None:
    """What 'firstRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::firstRowChanged()
    self.assertEmits(one.firstRowChanged, (), ())
    self.assertEmits(other.firstRowChanged, (), ())

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QVBarModelMapper::rowCountChanged()
    self.assertEmits(one.rowCountChanged, (), ())
    self.assertEmits(other.rowCountChanged, (), ())
