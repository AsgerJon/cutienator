"""
TestQHBarModelMapper asks each function of QHBarModelMapper what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBarSeries, QHBarModelMapper
from cutienator.QtCore import QObject, QStringList, QStringListModel
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHBarModelMapper(CharonTest):
  """The functions of QHBarModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHBarModelMapper()
    self.other = QHBarModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHBarModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QHBarModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QHBarModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QHBarModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHBarModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHBarModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QHBarModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QAbstractBarSeries *QHBarModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first_bar_set_row(self) -> None:
    """What 'firstBarSetRow' answers."""
    one, other = self.one, self.other
    #  int QHBarModelMapper::firstBarSetRow() const
    self.assertAnswer(one.firstBarSetRow(), -1)
    self.assertAnswer(other.firstBarSetRow(), -1)

  def test_last_bar_set_row(self) -> None:
    """What 'lastBarSetRow' answers."""
    one, other = self.one, self.other
    #  int QHBarModelMapper::lastBarSetRow() const
    self.assertAnswer(one.lastBarSetRow(), -1)
    self.assertAnswer(other.lastBarSetRow(), -1)

  def test_first_column(self) -> None:
    """What 'firstColumn' answers."""
    one, other = self.one, self.other
    #  int QHBarModelMapper::firstColumn() const
    self.assertAnswer(one.firstColumn(), 0)
    self.assertAnswer(other.firstColumn(), 0)

  def test_column_count(self) -> None:
    """What 'columnCount' answers."""
    one, other = self.one, self.other
    #  int QHBarModelMapper::columnCount() const
    self.assertAnswer(one.columnCount(), -1)
    self.assertAnswer(other.columnCount(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setSeries(QAbstractBarSeries *series)
    series = QBarSeries()
    one.setSeries(series)
    series2 = QBarSeries()
    other.setSeries(series2)

  def test_set_first_bar_set_row(self) -> None:
    """What 'setFirstBarSetRow' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setFirstBarSetRow(int firstBarSetRow)
    one.setFirstBarSetRow(2)
    self.assertAnswer(one.firstBarSetRow(), 2)
    self.assertAnswer(one.firstBarSetSection(), 2)
    other.setFirstBarSetRow(3)
    self.assertAnswer(other.firstBarSetRow(), 3)
    self.assertAnswer(other.firstBarSetSection(), 3)

  def test_set_last_bar_set_row(self) -> None:
    """What 'setLastBarSetRow' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setLastBarSetRow(int lastBarSetRow)
    one.setLastBarSetRow(2)
    self.assertAnswer(one.lastBarSetRow(), 2)
    self.assertAnswer(one.lastBarSetSection(), 2)
    other.setLastBarSetRow(3)
    self.assertAnswer(other.lastBarSetRow(), 3)
    self.assertAnswer(other.lastBarSetSection(), 3)

  def test_set_first_column(self) -> None:
    """What 'setFirstColumn' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setFirstColumn(int firstColumn)
    one.setFirstColumn(2)
    self.assertAnswer(one.firstColumn(), 2)
    self.assertAnswer(one.first(), 2)
    other.setFirstColumn(3)
    self.assertAnswer(other.firstColumn(), 3)
    self.assertAnswer(other.first(), 3)

  def test_set_column_count(self) -> None:
    """What 'setColumnCount' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::setColumnCount(int columnCount)
    one.setColumnCount(2)
    self.assertAnswer(one.columnCount(), 2)
    self.assertAnswer(one.count(), 2)
    other.setColumnCount(3)
    self.assertAnswer(other.columnCount(), 3)
    self.assertAnswer(other.count(), 3)

  def test_made(self) -> None:
    """What a new QHBarModelMapper answers."""
    #  QHBarModelMapper::QHBarModelMapper(QObject *parent)
    parent = QObject()
    made = QHBarModelMapper(parent)
    parent2 = QObject()
    made = QHBarModelMapper(parent2)
    made = QHBarModelMapper()

  def test_series_replaced(self) -> None:
    """What 'seriesReplaced' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::seriesReplaced()
    self.assertEmits(one.seriesReplaced, (), ())
    self.assertEmits(other.seriesReplaced, (), ())

  def test_model_replaced(self) -> None:
    """What 'modelReplaced' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::modelReplaced()
    self.assertEmits(one.modelReplaced, (), ())
    self.assertEmits(other.modelReplaced, (), ())

  def test_first_bar_set_row_changed(self) -> None:
    """What 'firstBarSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::firstBarSetRowChanged()
    self.assertEmits(one.firstBarSetRowChanged, (), ())
    self.assertEmits(other.firstBarSetRowChanged, (), ())

  def test_last_bar_set_row_changed(self) -> None:
    """What 'lastBarSetRowChanged' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::lastBarSetRowChanged()
    self.assertEmits(one.lastBarSetRowChanged, (), ())
    self.assertEmits(other.lastBarSetRowChanged, (), ())

  def test_first_column_changed(self) -> None:
    """What 'firstColumnChanged' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::firstColumnChanged()
    self.assertEmits(one.firstColumnChanged, (), ())
    self.assertEmits(other.firstColumnChanged, (), ())

  def test_column_count_changed(self) -> None:
    """What 'columnCountChanged' answers."""
    one, other = self.one, self.other
    #  void QHBarModelMapper::columnCountChanged()
    self.assertEmits(one.columnCountChanged, (), ())
    self.assertEmits(other.columnCountChanged, (), ())
