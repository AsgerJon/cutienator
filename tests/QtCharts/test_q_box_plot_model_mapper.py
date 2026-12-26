"""
TestQBoxPlotModelMapper asks each function of QBoxPlotModelMapper what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QBoxPlotModelMapper, QBoxPlotSeries
from cutienator.QtCore import QObject, QStringList, QStringListModel, Qt
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQBoxPlotModelMapper(CharonTest):
  """The functions of QBoxPlotModelMapper."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBoxPlotModelMapper()
    self.other = QBoxPlotModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBoxPlotModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBoxPlotModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBoxPlotModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBoxPlotModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBoxPlotModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBoxPlotModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QBoxPlotModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QBoxPlotSeries *QBoxPlotModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  int QBoxPlotModelMapper::first() const
    self.assertAnswer(one.first(), 0)
    self.assertAnswer(other.first(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QBoxPlotModelMapper::count() const
    self.assertAnswer(one.count(), -1)
    self.assertAnswer(other.count(), -1)

  def test_first_box_set_section(self) -> None:
    """What 'firstBoxSetSection' answers."""
    one, other = self.one, self.other
    #  int QBoxPlotModelMapper::firstBoxSetSection() const
    self.assertAnswer(one.firstBoxSetSection(), -1)
    self.assertAnswer(other.firstBoxSetSection(), -1)

  def test_last_box_set_section(self) -> None:
    """What 'lastBoxSetSection' answers."""
    one, other = self.one, self.other
    #  int QBoxPlotModelMapper::lastBoxSetSection() const
    self.assertAnswer(one.lastBoxSetSection(), -1)
    self.assertAnswer(other.lastBoxSetSection(), -1)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QBoxPlotModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
    series = QBoxPlotSeries()
    one.setSeries(series)
    series2 = QBoxPlotSeries()
    other.setSeries(series2)

  def test_set_first(self) -> None:
    """What 'setFirst' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setFirst(int first)
    one.setFirst(2)
    self.assertAnswer(one.first(), 2)
    other.setFirst(3)
    self.assertAnswer(other.first(), 3)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setCount(int count)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)

  def test_set_first_box_set_section(self) -> None:
    """What 'setFirstBoxSetSection' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setFirstBoxSetSection(int
    #      firstBoxSetSection)
    one.setFirstBoxSetSection(2)
    self.assertAnswer(one.firstBoxSetSection(), 2)
    other.setFirstBoxSetSection(3)
    self.assertAnswer(other.firstBoxSetSection(), 3)

  def test_set_last_box_set_section(self) -> None:
    """What 'setLastBoxSetSection' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setLastBoxSetSection(int lastBoxSetSection)
    one.setLastBoxSetSection(2)
    self.assertAnswer(one.lastBoxSetSection(), 2)
    other.setLastBoxSetSection(3)
    self.assertAnswer(other.lastBoxSetSection(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QBoxPlotModelMapper::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)

  def test_made(self) -> None:
    """What a new QBoxPlotModelMapper answers."""
    #  QBoxPlotModelMapper::QBoxPlotModelMapper(QObject *parent)
    parent = QObject()
    made = QBoxPlotModelMapper(parent)
    parent2 = QObject()
    made = QBoxPlotModelMapper(parent2)
    made = QBoxPlotModelMapper()
