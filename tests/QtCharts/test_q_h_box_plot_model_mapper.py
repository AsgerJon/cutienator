"""
TestQHBoxPlotModelMapper asks each function of QHBoxPlotModelMapper what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBoxPlotSeries, QHBoxPlotModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHBoxPlotModelMapper(CharonTest):
  """The functions of QHBoxPlotModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHBoxPlotModelMapper()
    self.other = QHBoxPlotModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHBoxPlotModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHBoxPlotModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHBoxPlotModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHBoxPlotModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHBoxPlotModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHBoxPlotModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QHBoxPlotModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QBoxPlotSeries *QHBoxPlotModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first_box_set_row(self) -> None:
    """What 'firstBoxSetRow' answers."""
    one, other = self.one, self.other
    #  int QHBoxPlotModelMapper::firstBoxSetRow() const
    self.assertAnswer(one.firstBoxSetRow(), -1)
    self.assertAnswer(other.firstBoxSetRow(), -1)

  def test_last_box_set_row(self) -> None:
    """What 'lastBoxSetRow' answers."""
    one, other = self.one, self.other
    #  int QHBoxPlotModelMapper::lastBoxSetRow() const
    self.assertAnswer(one.lastBoxSetRow(), -1)
    self.assertAnswer(other.lastBoxSetRow(), -1)

  def test_first_column(self) -> None:
    """What 'firstColumn' answers."""
    one, other = self.one, self.other
    #  int QHBoxPlotModelMapper::firstColumn() const
    self.assertAnswer(one.firstColumn(), 0)
    self.assertAnswer(other.firstColumn(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QHBoxPlotModelMapper::columnCount() const
    self.assertAnswer(one.columnCount(), -1)
    self.assertAnswer(other.columnCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
    series = QBoxPlotSeries()
    one.setSeries(series)
    series2 = QBoxPlotSeries()
    other.setSeries(series2)

  def test_set_first_box_set_row(self) -> None:
    """What 'setFirstBoxSetRow' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setFirstBoxSetRow(int firstBoxSetRow)
    one.setFirstBoxSetRow(2)
    self.assertAnswer(one.firstBoxSetRow(), 2)
    self.assertAnswer(one.firstBoxSetSection(), 2)
    other.setFirstBoxSetRow(3)
    self.assertAnswer(other.firstBoxSetRow(), 3)
    self.assertAnswer(other.firstBoxSetSection(), 3)

  def test_set_last_box_set_row(self) -> None:
    """What 'setLastBoxSetRow' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setLastBoxSetRow(int lastBoxSetRow)
    one.setLastBoxSetRow(2)
    self.assertAnswer(one.lastBoxSetRow(), 2)
    self.assertAnswer(one.lastBoxSetSection(), 2)
    other.setLastBoxSetRow(3)
    self.assertAnswer(other.lastBoxSetRow(), 3)
    self.assertAnswer(other.lastBoxSetSection(), 3)

  def test_set_first_column(self) -> None:
    """What 'setFirstColumn' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setFirstColumn(int firstColumn)
    one.setFirstColumn(2)
    self.assertAnswer(one.firstColumn(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstColumn(3)
    self.assertAnswer(other.firstColumn(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::setColumnCount(int rowCount)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QHBoxPlotModelMapper answers."""
    #  QHBoxPlotModelMapper::QHBoxPlotModelMapper(QObject *parent)
    parent = QObject()
    made = QHBoxPlotModelMapper(parent)
    parent2 = QObject()
    made = QHBoxPlotModelMapper(parent2)
    made = QHBoxPlotModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_first_box_set_row_changed(self) -> None:
    """What 'firstBoxSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::firstBoxSetRowChanged()
    self.assertEmits(one.firstBoxSetRowChanged, (), ())
    self.assertEmits(other.firstBoxSetRowChanged, (), ())

  def test_last_box_set_row_changed(self) -> None:
    """What 'lastBoxSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::lastBoxSetRowChanged()
    self.assertEmits(one.lastBoxSetRowChanged, (), ())
    self.assertEmits(other.lastBoxSetRowChanged, (), ())

  def test_first_column_changed(self) -> None:
    """What 'firstColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::firstColumnChanged()
    self.assertEmits(one.firstColumnChanged, (), ())
    self.assertEmits(other.firstColumnChanged, (), ())

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QHBoxPlotModelMapper::columnCountChanged()
    self.assertEmits(one.columnCountChanged, (), ())
    self.assertEmits(other.columnCountChanged, (), ())
