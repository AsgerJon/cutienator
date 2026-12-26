"""
TestQHXYModelMapper asks each function of QHXYModelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QHXYModelMapper, QLineSeries
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHXYModelMapper(CharonTest):
  """The functions of QHXYModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHXYModelMapper()
    self.other = QHXYModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHXYModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHXYModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHXYModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHXYModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHXYModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHXYModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QHXYModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QXYSeries *QHXYModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_x_row(self) -> None:
    """What 'xRow' answers."""
    one, other = self.one, self.other
    #  int QHXYModelMapper::xRow() const
    self.assertAnswer(one.xRow(), -1)
    self.assertAnswer(other.xRow(), -1)

  def test_y_row(self) -> None:
    """What 'yRow' answers."""
    one, other = self.one, self.other
    #  int QHXYModelMapper::yRow() const
    self.assertAnswer(one.yRow(), -1)
    self.assertAnswer(other.yRow(), -1)

  def test_first_column(self) -> None:
    """What 'firstColumn' answers."""
    one, other = self.one, self.other
    #  int QHXYModelMapper::firstColumn() const
    self.assertAnswer(one.firstColumn(), 0)
    self.assertAnswer(other.firstColumn(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QHXYModelMapper::columnCount() const
    self.assertAnswer(one.columnCount(), -1)
    self.assertAnswer(other.columnCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setSeries(QXYSeries *series)
    series = QLineSeries()
    one.setSeries(series)
    series2 = QLineSeries()
    other.setSeries(series2)

  def test_set_xrow(self) -> None:
    """What 'setXRow' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setXRow(int xRow)
    one.setXRow(2)
    self.assertAnswer(one.xRow(), 2)
    self.assertAnswer(one.xSection(), 2)
    other.setXRow(3)
    self.assertAnswer(other.xRow(), 3)
    self.assertAnswer(other.xSection(), 3)

  def test_set_yrow(self) -> None:
    """What 'setYRow' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setYRow(int yRow)
    one.setYRow(2)
    self.assertAnswer(one.yRow(), 2)
    self.assertAnswer(one.ySection(), 2)
    other.setYRow(3)
    self.assertAnswer(other.yRow(), 3)
    self.assertAnswer(other.ySection(), 3)

  def test_set_first_column(self) -> None:
    """What 'setFirstColumn' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setFirstColumn(int firstColumn)
    one.setFirstColumn(2)
    self.assertAnswer(one.firstColumn(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstColumn(3)
    self.assertAnswer(other.firstColumn(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::setColumnCount(int columnCount)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QHXYModelMapper answers."""
    #  QHXYModelMapper::QHXYModelMapper(QObject *parent)
    parent = QObject()
    made = QHXYModelMapper(parent)
    parent2 = QObject()
    made = QHXYModelMapper(parent2)
    made = QHXYModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_x_row_changed(self) -> None:
    """What 'xRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::xRowChanged()
    self.assertEmits(one.xRowChanged, (), ())
    self.assertEmits(other.xRowChanged, (), ())

  def test_y_row_changed(self) -> None:
    """What 'yRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::yRowChanged()
    self.assertEmits(one.yRowChanged, (), ())
    self.assertEmits(other.yRowChanged, (), ())

  def test_first_column_changed(self) -> None:
    """What 'firstColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::firstColumnChanged()
    self.assertEmits(one.firstColumnChanged, (), ())
    self.assertEmits(other.firstColumnChanged, (), ())

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QHXYModelMapper::columnCountChanged()
    self.assertEmits(one.columnCountChanged, (), ())
    self.assertEmits(other.columnCountChanged, (), ())
