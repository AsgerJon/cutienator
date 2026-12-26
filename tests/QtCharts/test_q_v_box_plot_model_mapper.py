"""
TestQVBoxPlotModelMapper asks each function of QVBoxPlotModelMapper what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBoxPlotSeries, QVBoxPlotModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQVBoxPlotModelMapper(CharonTest):
  """The functions of QVBoxPlotModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVBoxPlotModelMapper()
    self.other = QVBoxPlotModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVBoxPlotModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVBoxPlotModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVBoxPlotModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVBoxPlotModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVBoxPlotModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVBoxPlotModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QVBoxPlotModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QBoxPlotSeries *QVBoxPlotModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first_box_set_column(self) -> None:
    """What 'firstBoxSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVBoxPlotModelMapper::firstBoxSetColumn() const
    self.assertAnswer(one.firstBoxSetColumn(), -1)
    self.assertAnswer(other.firstBoxSetColumn(), -1)

  def test_last_box_set_column(self) -> None:
    """What 'lastBoxSetColumn' answers."""
    one, other = self.one, self.other
    #  int QVBoxPlotModelMapper::lastBoxSetColumn() const
    self.assertAnswer(one.lastBoxSetColumn(), -1)
    self.assertAnswer(other.lastBoxSetColumn(), -1)

  def test_first_row(self) -> None:
    """What 'firstRow' answers."""
    one, other = self.one, self.other
    #  int QVBoxPlotModelMapper::firstRow() const
    self.assertAnswer(one.firstRow(), 0)
    self.assertAnswer(other.firstRow(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QVBoxPlotModelMapper::rowCount() const
    self.assertAnswer(one.rowCount(), -1)
    self.assertAnswer(other.rowCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
    series = QBoxPlotSeries()
    one.setSeries(series)
    series2 = QBoxPlotSeries()
    other.setSeries(series2)

  def test_set_first_box_set_column(self) -> None:
    """What 'setFirstBoxSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setFirstBoxSetColumn(int firstBoxSetColumn)
    one.setFirstBoxSetColumn(2)
    self.assertAnswer(one.firstBoxSetColumn(), 2)
    self.assertAnswer(one.firstBoxSetSection(), 2)
    other.setFirstBoxSetColumn(3)
    self.assertAnswer(other.firstBoxSetColumn(), 3)
    self.assertAnswer(other.firstBoxSetSection(), 3)

  def test_set_last_box_set_column(self) -> None:
    """What 'setLastBoxSetColumn' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setLastBoxSetColumn(int lastBoxSetColumn)
    one.setLastBoxSetColumn(2)
    self.assertAnswer(one.lastBoxSetColumn(), 2)
    self.assertAnswer(one.lastBoxSetSection(), 2)
    other.setLastBoxSetColumn(3)
    self.assertAnswer(other.lastBoxSetColumn(), 3)
    self.assertAnswer(other.lastBoxSetSection(), 3)

  def test_set_first_row(self) -> None:
    """What 'setFirstRow' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setFirstRow(int firstRow)
    one.setFirstRow(2)
    self.assertAnswer(one.firstRow(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstRow(3)
    self.assertAnswer(other.firstRow(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::setRowCount(int rowCount)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QVBoxPlotModelMapper answers."""
    #  QVBoxPlotModelMapper::QVBoxPlotModelMapper(QObject *parent)
    parent = QObject()
    made = QVBoxPlotModelMapper(parent)
    parent2 = QObject()
    made = QVBoxPlotModelMapper(parent2)
    made = QVBoxPlotModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_first_box_set_column_changed(self) -> None:
    """What 'firstBoxSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::firstBoxSetColumnChanged()
    self.assertEmits(one.firstBoxSetColumnChanged, (), ())
    self.assertEmits(other.firstBoxSetColumnChanged, (), ())

  def test_last_box_set_column_changed(self) -> None:
    """What 'lastBoxSetColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::lastBoxSetColumnChanged()
    self.assertEmits(one.lastBoxSetColumnChanged, (), ())
    self.assertEmits(other.lastBoxSetColumnChanged, (), ())

  def test_first_row_changed(self) -> None:
    """What 'firstRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::firstRowChanged()
    self.assertEmits(one.firstRowChanged, (), ())
    self.assertEmits(other.firstRowChanged, (), ())

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QVBoxPlotModelMapper::rowCountChanged()
    self.assertEmits(one.rowCountChanged, (), ())
    self.assertEmits(other.rowCountChanged, (), ())
