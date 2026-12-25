"""
TestQXYModelMapper asks each function of QXYModelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList, QStringListModel, Qt
from cutienator.QtGraphs import QLineSeries, QXYModelMapper
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQXYModelMapper(CharonTest):
  """The functions of QXYModelMapper."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QXYModelMapper()
    self.other = QXYModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QXYModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QXYModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QXYModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QXYModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QXYModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QXYModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QXYModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QXYSeries *QXYModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYModelMapper::first() const
    self.assertAnswer(one.first(), 0)
    self.assertAnswer(other.first(), 0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYModelMapper::count() const
    self.assertAnswer(one.count(), -1)
    self.assertAnswer(other.count(), -1)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QXYModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_x_section(self) -> None:
    """What 'xSection' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYModelMapper::xSection() const
    self.assertAnswer(one.xSection(), -1)
    self.assertAnswer(other.xSection(), -1)

  def test_y_section(self) -> None:
    """What 'ySection' answers."""
    one, other = self.one, self.other
    #  qsizetype QXYModelMapper::ySection() const
    self.assertAnswer(one.ySection(), -1)
    self.assertAnswer(other.ySection(), -1)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setSeries(QXYSeries *series)
    series = QLineSeries()
    one.setSeries(series)
    series2 = QLineSeries()
    other.setSeries(series2)

  def test_set_first(self) -> None:
    """What 'setFirst' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setFirst(qsizetype first)
    one.setFirst(2)
    self.assertAnswer(one.first(), 2)
    other.setFirst(3)
    self.assertAnswer(other.first(), 3)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setCount(qsizetype count)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)

  def test_set_xsection(self) -> None:
    """What 'setXSection' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setXSection(qsizetype xSection)
    one.setXSection(2)
    self.assertAnswer(one.xSection(), 2)
    other.setXSection(3)
    self.assertAnswer(other.xSection(), 3)

  def test_set_ysection(self) -> None:
    """What 'setYSection' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::setYSection(qsizetype ySection)
    one.setYSection(2)
    self.assertAnswer(one.ySection(), 2)
    other.setYSection(3)
    self.assertAnswer(other.ySection(), 3)

  def test_made(self) -> None:
    """What a new QXYModelMapper answers."""
    #  QXYModelMapper::QXYModelMapper(QObject *parent)
    parent = QObject()
    made = QXYModelMapper(parent)
    parent2 = QObject()
    made = QXYModelMapper(parent2)
    made = QXYModelMapper()

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::seriesChanged()
    self.assertEmits(one.seriesChanged, (), ())
    self.assertEmits(other.seriesChanged, (), ())

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::modelChanged()
    self.assertEmits(one.modelChanged, (), ())
    self.assertEmits(other.modelChanged, (), ())

  def test_x_section_changed(self) -> None:
    """What 'xSectionChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::xSectionChanged()
    self.assertEmits(one.xSectionChanged, (), ())
    self.assertEmits(other.xSectionChanged, (), ())

  def test_y_section_changed(self) -> None:
    """What 'ySectionChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::ySectionChanged()
    self.assertEmits(one.ySectionChanged, (), ())
    self.assertEmits(other.ySectionChanged, (), ())

  def test_first_changed(self) -> None:
    """What 'firstChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::firstChanged()
    self.assertEmits(one.firstChanged, (), ())
    self.assertEmits(other.firstChanged, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_orientation_changed(self) -> None:
    """What 'orientationChanged' answers."""
    one, other = self.one, self.other
    #  void QXYModelMapper::orientationChanged()
    self.assertEmits(one.orientationChanged, (), ())
    self.assertEmits(other.orientationChanged, (), ())
