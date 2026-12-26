"""
TestQVXYModelMapper asks each function of QVXYModelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QLineSeries, QVXYModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQVXYModelMapper(CharonTest):
  """The functions of QVXYModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QVXYModelMapper()
    self.other = QVXYModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QVXYModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QVXYModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QVXYModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QVXYModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QVXYModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QVXYModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QVXYModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QXYSeries *QVXYModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_x_column(self) -> None:
    """What 'xColumn' answers."""
    one, other = self.one, self.other
    #  int QVXYModelMapper::xColumn() const
    self.assertAnswer(one.xColumn(), -1)
    self.assertAnswer(other.xColumn(), -1)

  def test_y_column(self) -> None:
    """What 'yColumn' answers."""
    one, other = self.one, self.other
    #  int QVXYModelMapper::yColumn() const
    self.assertAnswer(one.yColumn(), -1)
    self.assertAnswer(other.yColumn(), -1)

  def test_first_row(self) -> None:
    """What 'firstRow' answers."""
    one, other = self.one, self.other
    #  int QVXYModelMapper::firstRow() const
    self.assertAnswer(one.firstRow(), 0)
    self.assertAnswer(other.firstRow(), 0)

  def test_row_count(self) -> None:
    """What 'rowCount' answers."""
    one, other = self.one, self.other
    #  int QVXYModelMapper::rowCount() const
    self.assertAnswer(one.rowCount(), -1)
    self.assertAnswer(other.rowCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setSeries(QXYSeries *series)
    series = QLineSeries()
    one.setSeries(series)
    series2 = QLineSeries()
    other.setSeries(series2)

  def test_set_xcolumn(self) -> None:
    """What 'setXColumn' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setXColumn(int xColumn)
    one.setXColumn(2)
    self.assertAnswer(one.xColumn(), 2)
    self.assertAnswer(one.xSection(), 2)
    other.setXColumn(3)
    self.assertAnswer(other.xColumn(), 3)
    self.assertAnswer(other.xSection(), 3)

  def test_set_ycolumn(self) -> None:
    """What 'setYColumn' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setYColumn(int yColumn)
    one.setYColumn(2)
    self.assertAnswer(one.yColumn(), 2)
    self.assertAnswer(one.ySection(), 2)
    other.setYColumn(3)
    self.assertAnswer(other.yColumn(), 3)
    self.assertAnswer(other.ySection(), 3)

  def test_set_first_row(self) -> None:
    """What 'setFirstRow' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setFirstRow(int firstRow)
    one.setFirstRow(2)
    self.assertAnswer(one.firstRow(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstRow(3)
    self.assertAnswer(other.firstRow(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_row_count(self) -> None:
    """What 'setRowCount' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::setRowCount(int rowCount)
    one.setRowCount(2)
    self.assertAnswer(one.rowCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setRowCount(3)
    self.assertAnswer(other.rowCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QVXYModelMapper answers."""
    #  QVXYModelMapper::QVXYModelMapper(QObject *parent)
    parent = QObject()
    made = QVXYModelMapper(parent)
    parent2 = QObject()
    made = QVXYModelMapper(parent2)
    made = QVXYModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_x_column_changed(self) -> None:
    """What 'xColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::xColumnChanged()
    self.assertEmits(one.xColumnChanged, (), ())
    self.assertEmits(other.xColumnChanged, (), ())

  def test_y_column_changed(self) -> None:
    """What 'yColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::yColumnChanged()
    self.assertEmits(one.yColumnChanged, (), ())
    self.assertEmits(other.yColumnChanged, (), ())

  def test_first_row_changed(self) -> None:
    """What 'firstRowChanged' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::firstRowChanged()
    self.assertEmits(one.firstRowChanged, (), ())
    self.assertEmits(other.firstRowChanged, (), ())

  def test_row_count_changed(self) -> None:
    """What 'rowCountChanged' answers."""
    one, other = self.one, self.other
    #  void QVXYModelMapper::rowCountChanged()
    self.assertEmits(one.rowCountChanged, (), ())
    self.assertEmits(other.rowCountChanged, (), ())
