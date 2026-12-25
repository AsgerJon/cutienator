"""
TestQPieModelMapper asks each function of QPieModelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList, QStringListModel, Qt
from cutienator.QtGraphs import QPieModelMapper, QPieSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPieModelMapper(CharonTest):
  """The functions of QPieModelMapper."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPieModelMapper()
    self.other = QPieModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPieModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPieModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QPieModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPieModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPieModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPieModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QPieSeries *QPieModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieModelMapper::first() const
    self.assertAnswer(one.first(), 0)
    self.assertAnswer(other.first(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieModelMapper::count() const
    self.assertAnswer(one.count(), -1)
    self.assertAnswer(other.count(), -1)

  def test_values_section(self) -> None:
    """What 'valuesSection' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieModelMapper::valuesSection() const
    self.assertAnswer(one.valuesSection(), -1)
    self.assertAnswer(other.valuesSection(), -1)

  def test_labels_section(self) -> None:
    """What 'labelsSection' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieModelMapper::labelsSection() const
    self.assertAnswer(one.labelsSection(), -1)
    self.assertAnswer(other.labelsSection(), -1)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QPieModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QPieModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setSeries(QPieSeries *series)
    series = QPieSeries()
    one.setSeries(series)
    series2 = QPieSeries()
    other.setSeries(series2)

  def test_set_first(self) -> None:
    """What 'setFirst' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setFirst(qsizetype first)
    one.setFirst(2)
    self.assertAnswer(one.first(), 2)
    other.setFirst(3)
    self.assertAnswer(other.first(), 3)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setCount(qsizetype count)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)

  def test_set_values_section(self) -> None:
    """What 'setValuesSection' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setValuesSection(qsizetype valuesSection)
    one.setValuesSection(2)
    self.assertAnswer(one.valuesSection(), 2)
    other.setValuesSection(3)
    self.assertAnswer(other.valuesSection(), 3)

  def test_set_labels_section(self) -> None:
    """What 'setLabelsSection' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setLabelsSection(qsizetype labelsSection)
    one.setLabelsSection(2)
    self.assertAnswer(one.labelsSection(), 2)
    other.setLabelsSection(3)
    self.assertAnswer(other.labelsSection(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_made(self) -> None:
    """What a new QPieModelMapper answers."""
    #  QPieModelMapper::QPieModelMapper(QObject *parent)
    parent = QObject()
    made = QPieModelMapper(parent)
    parent2 = QObject()
    made = QPieModelMapper(parent2)
    made = QPieModelMapper()

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::seriesChanged()
    self.assertEmits(one.seriesChanged, (), ())
    self.assertEmits(other.seriesChanged, (), ())

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::modelChanged()
    self.assertEmits(one.modelChanged, (), ())
    self.assertEmits(other.modelChanged, (), ())

  def test_values_section_changed(self) -> None:
    """What 'valuesSectionChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::valuesSectionChanged()
    self.assertEmits(one.valuesSectionChanged, (), ())
    self.assertEmits(other.valuesSectionChanged, (), ())

  def test_labels_section_changed(self) -> None:
    """What 'labelsSectionChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::labelsSectionChanged()
    self.assertEmits(one.labelsSectionChanged, (), ())
    self.assertEmits(other.labelsSectionChanged, (), ())

  def test_first_changed(self) -> None:
    """What 'firstChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::firstChanged()
    self.assertEmits(one.firstChanged, (), ())
    self.assertEmits(other.firstChanged, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_orientation_changed(self) -> None:
    """What 'orientationChanged' answers."""
    one, other = self.one, self.other
    #  void QPieModelMapper::orientationChanged()
    self.assertEmits(one.orientationChanged, (), ())
    self.assertEmits(other.orientationChanged, (), ())
