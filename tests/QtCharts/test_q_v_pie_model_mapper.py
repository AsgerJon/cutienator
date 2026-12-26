"""
TestQVPieModelMapper asks each function of QVPieModelMapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QPieSeries, QVPieModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQVPieModelMapper(CharonTest):
  """The functions of QVPieModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVPieModelMapper()
    self.other = QVPieModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVPieModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVPieModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVPieModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVPieModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVPieModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVPieModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QVPieModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QPieSeries *QVPieModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_values_column(self) -> None:
    """What 'valuesColumn' answers."""
    one, other = self.one, self.other
    #  int QVPieModelMapper::valuesColumn() const
    self.assertAnswer(one.valuesColumn(), -1)
    self.assertAnswer(other.valuesColumn(), -1)

  def test_labels_column(self) -> None:
    """What 'labelsColumn' answers."""
    one, other = self.one, self.other
    #  int QVPieModelMapper::labelsColumn() const
    self.assertAnswer(one.labelsColumn(), -1)
    self.assertAnswer(other.labelsColumn(), -1)

  def test_first_row(self) -> None:
    """What 'firstRow' answers."""
    one, other = self.one, self.other
    #  int QVPieModelMapper::firstRow() const
    self.assertAnswer(one.firstRow(), 0)
    self.assertAnswer(other.firstRow(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QVPieModelMapper::rowCount() const
    self.assertAnswer(one.rowCount(), -1)
    self.assertAnswer(other.rowCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setSeries(QPieSeries *series)
    series = QPieSeries()
    one.setSeries(series)
    series2 = QPieSeries()
    other.setSeries(series2)

  def test_set_values_column(self) -> None:
    """What 'setValuesColumn' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setValuesColumn(int valuesColumn)
    one.setValuesColumn(2)
    self.assertAnswer(one.valuesColumn(), 2)
    self.assertAnswer(one.valuesSection(), 2)
    other.setValuesColumn(3)
    self.assertAnswer(other.valuesColumn(), 3)
    self.assertAnswer(other.valuesSection(), 3)

  def test_set_labels_column(self) -> None:
    """What 'setLabelsColumn' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setLabelsColumn(int labelsColumn)
    one.setLabelsColumn(2)
    self.assertAnswer(one.labelsColumn(), 2)
    self.assertAnswer(one.labelsSection(), 2)
    other.setLabelsColumn(3)
    self.assertAnswer(other.labelsColumn(), 3)
    self.assertAnswer(other.labelsSection(), 3)

  def test_set_first_row(self) -> None:
    """What 'setFirstRow' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setFirstRow(int firstRow)
    one.setFirstRow(2)
    self.assertAnswer(one.firstRow(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstRow(3)
    self.assertAnswer(other.firstRow(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::setRowCount(int rowCount)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QVPieModelMapper answers."""
    #  QVPieModelMapper::QVPieModelMapper(QObject *parent)
    parent = QObject()
    made = QVPieModelMapper(parent)
    parent2 = QObject()
    made = QVPieModelMapper(parent2)
    made = QVPieModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_values_column_changed(self) -> None:
    """What 'valuesColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::valuesColumnChanged()
    self.assertEmits(one.valuesColumnChanged, (), ())
    self.assertEmits(other.valuesColumnChanged, (), ())

  def test_labels_column_changed(self) -> None:
    """What 'labelsColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::labelsColumnChanged()
    self.assertEmits(one.labelsColumnChanged, (), ())
    self.assertEmits(other.labelsColumnChanged, (), ())

  def test_first_row_changed(self) -> None:
    """What 'firstRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::firstRowChanged()
    self.assertEmits(one.firstRowChanged, (), ())
    self.assertEmits(other.firstRowChanged, (), ())

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QVPieModelMapper::rowCountChanged()
    self.assertEmits(one.rowCountChanged, (), ())
    self.assertEmits(other.rowCountChanged, (), ())
