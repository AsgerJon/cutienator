"""
TestQHPieModelMapper asks each function of QHPieModelMapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QHPieModelMapper, QPieSeries
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHPieModelMapper(CharonTest):
  """The functions of QHPieModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHPieModelMapper()
    self.other = QHPieModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHPieModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHPieModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHPieModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHPieModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHPieModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHPieModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QHPieModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QPieSeries *QHPieModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_values_row(self) -> None:
    """What 'valuesRow' answers."""
    one, other = self.one, self.other
    #  int QHPieModelMapper::valuesRow() const
    self.assertAnswer(one.valuesRow(), -1)
    self.assertAnswer(other.valuesRow(), -1)

  def test_labels_row(self) -> None:
    """What 'labelsRow' answers."""
    one, other = self.one, self.other
    #  int QHPieModelMapper::labelsRow() const
    self.assertAnswer(one.labelsRow(), -1)
    self.assertAnswer(other.labelsRow(), -1)

  def test_first_column(self) -> None:
    """What 'firstColumn' answers."""
    one, other = self.one, self.other
    #  int QHPieModelMapper::firstColumn() const
    self.assertAnswer(one.firstColumn(), 0)
    self.assertAnswer(other.firstColumn(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QHPieModelMapper::columnCount() const
    self.assertAnswer(one.columnCount(), -1)
    self.assertAnswer(other.columnCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setSeries(QPieSeries *series)
    series = QPieSeries()
    one.setSeries(series)
    series2 = QPieSeries()
    other.setSeries(series2)

  def test_set_values_row(self) -> None:
    """What 'setValuesRow' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setValuesRow(int valuesRow)
    one.setValuesRow(2)
    self.assertAnswer(one.valuesRow(), 2)
    self.assertAnswer(one.valuesSection(), 2)
    other.setValuesRow(3)
    self.assertAnswer(other.valuesRow(), 3)
    self.assertAnswer(other.valuesSection(), 3)

  def test_set_labels_row(self) -> None:
    """What 'setLabelsRow' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setLabelsRow(int labelsRow)
    one.setLabelsRow(2)
    self.assertAnswer(one.labelsRow(), 2)
    self.assertAnswer(one.labelsSection(), 2)
    other.setLabelsRow(3)
    self.assertAnswer(other.labelsRow(), 3)
    self.assertAnswer(other.labelsSection(), 3)

  def test_set_first_column(self) -> None:
    """What 'setFirstColumn' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setFirstColumn(int firstColumn)
    one.setFirstColumn(2)
    self.assertAnswer(one.firstColumn(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstColumn(3)
    self.assertAnswer(other.firstColumn(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::setColumnCount(int columnCount)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QHPieModelMapper answers."""
    #  QHPieModelMapper::QHPieModelMapper(QObject *parent)
    parent = QObject()
    made = QHPieModelMapper(parent)
    parent2 = QObject()
    made = QHPieModelMapper(parent2)
    made = QHPieModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_values_row_changed(self) -> None:
    """What 'valuesRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::valuesRowChanged()
    self.assertEmits(one.valuesRowChanged, (), ())
    self.assertEmits(other.valuesRowChanged, (), ())

  def test_labels_row_changed(self) -> None:
    """What 'labelsRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::labelsRowChanged()
    self.assertEmits(one.labelsRowChanged, (), ())
    self.assertEmits(other.labelsRowChanged, (), ())

  def test_first_column_changed(self) -> None:
    """What 'firstColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::firstColumnChanged()
    self.assertEmits(one.firstColumnChanged, (), ())
    self.assertEmits(other.firstColumnChanged, (), ())

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QHPieModelMapper::columnCountChanged()
    self.assertEmits(one.columnCountChanged, (), ())
    self.assertEmits(other.columnCountChanged, (), ())
