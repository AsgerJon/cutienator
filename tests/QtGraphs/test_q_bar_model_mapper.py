"""
TestQBarModelMapper asks each function of QBarModelMapper what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QStringList, QStringListModel, Qt
from cutienator.QtGraphs import QBarModelMapper, QBarSeries
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBarModelMapper(CharonTest):
  """The functions of QBarModelMapper."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarModelMapper()
    self.other = QBarModelMapper()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarModelMapper::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarModelMapper.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBarModelMapper.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarModelMapper.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBarModelMapper.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarModelMapper::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_model(self) -> None:
    """What 'model' answers."""
    one, other = self.one, self.other
    #  QAbstractItemModel *QBarModelMapper::model() const
    self.assertIsNone(one.model())
    self.assertIsNone(other.model())

  def test_series(self) -> None:
    """What 'series' answers."""
    one, other = self.one, self.other
    #  QBarSeries *QBarModelMapper::series() const
    self.assertIsNone(one.series())
    self.assertIsNone(other.series())

  def test_first_bar_set_section(self) -> None:
    """What 'firstBarSetSection' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarModelMapper::firstBarSetSection() const
    self.assertAnswer(one.firstBarSetSection(), -1)
    self.assertAnswer(other.firstBarSetSection(), -1)

  def test_last_bar_set_section(self) -> None:
    """What 'lastBarSetSection' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarModelMapper::lastBarSetSection() const
    self.assertAnswer(one.lastBarSetSection(), -1)
    self.assertAnswer(other.lastBarSetSection(), -1)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarModelMapper::count() const
    self.assertAnswer(one.count(), -1)
    self.assertAnswer(other.count(), -1)

  def test_first(self) -> None:
    """What 'first' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarModelMapper::first() const
    self.assertAnswer(one.first(), 0)
    self.assertAnswer(other.first(), 0)

  def test_orientation(self) -> None:
    """What 'orientation' answers."""
    one, other = self.one, self.other
    #  Qt::Orientation QBarModelMapper::orientation() const
    self.assertAnswer(one.orientation(), Qt.Orientation.Vertical)
    self.assertAnswer(other.orientation(), Qt.Orientation.Vertical)

  def test_set_model(self) -> None:
    """What 'setModel' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setModel(QAbstractItemModel *model)
    model = QStringListModel(QStringList(['a', 'bc', 'def']))
    one.setModel(model)
    model2 = QStringListModel(QStringList(['x', 'gh']))
    other.setModel(model2)

  def test_set_series(self) -> None:
    """What 'setSeries' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setSeries(QBarSeries *series)
    series = QBarSeries()
    one.setSeries(series)
    series2 = QBarSeries()
    other.setSeries(series2)

  def test_set_first_bar_set_section(self) -> None:
    """What 'setFirstBarSetSection' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setFirstBarSetSection(qsizetype
    #      newFirstBarSetSection)
    one.setFirstBarSetSection(2)
    self.assertAnswer(one.firstBarSetSection(), 2)
    other.setFirstBarSetSection(3)
    self.assertAnswer(other.firstBarSetSection(), 3)

  def test_set_last_bar_set_section(self) -> None:
    """What 'setLastBarSetSection' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setLastBarSetSection(qsizetype
    #      newLastBarSetSection)
    one.setLastBarSetSection(2)
    self.assertAnswer(one.lastBarSetSection(), 2)
    other.setLastBarSetSection(3)
    self.assertAnswer(other.lastBarSetSection(), 3)

  def test_set_count(self) -> None:
    """What 'setCount' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setCount(qsizetype newCount)
    one.setCount(2)
    self.assertAnswer(one.count(), 2)
    other.setCount(3)
    self.assertAnswer(other.count(), 3)

  def test_set_first(self) -> None:
    """What 'setFirst' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setFirst(qsizetype newFirst)
    one.setFirst(2)
    self.assertAnswer(one.first(), 2)
    other.setFirst(3)
    self.assertAnswer(other.first(), 3)

  def test_set_orientation(self) -> None:
    """What 'setOrientation' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::setOrientation(Qt::Orientation orientation)
    one.setOrientation(Qt.Orientation.Horizontal)
    self.assertAnswer(one.orientation(), Qt.Orientation.Horizontal)
    other.setOrientation(Qt.Orientation.Vertical)

  def test_made(self) -> None:
    """What a new QBarModelMapper answers."""
    #  QBarModelMapper::QBarModelMapper(QObject *parent)
    parent = QObject()
    made = QBarModelMapper(parent)
    parent2 = QObject()
    made = QBarModelMapper(parent2)
    made = QBarModelMapper()

  def test_series_changed(self) -> None:
    """What 'seriesChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::seriesChanged()
    self.assertEmits(one.seriesChanged, (), ())
    self.assertEmits(other.seriesChanged, (), ())

  def test_model_changed(self) -> None:
    """What 'modelChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::modelChanged()
    self.assertEmits(one.modelChanged, (), ())
    self.assertEmits(other.modelChanged, (), ())

  def test_first_bar_set_section_changed(self) -> None:
    """What 'firstBarSetSectionChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::firstBarSetSectionChanged()
    self.assertEmits(one.firstBarSetSectionChanged, (), ())
    self.assertEmits(other.firstBarSetSectionChanged, (), ())

  def test_last_bar_set_section_changed(self) -> None:
    """What 'lastBarSetSectionChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::lastBarSetSectionChanged()
    self.assertEmits(one.lastBarSetSectionChanged, (), ())
    self.assertEmits(other.lastBarSetSectionChanged, (), ())

  def test_first_changed(self) -> None:
    """What 'firstChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::firstChanged()
    self.assertEmits(one.firstChanged, (), ())
    self.assertEmits(other.firstChanged, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_orientation_changed(self) -> None:
    """What 'orientationChanged' answers."""
    one, other = self.one, self.other
    #  void QBarModelMapper::orientationChanged()
    self.assertEmits(one.orientationChanged, (), ())
    self.assertEmits(other.orientationChanged, (), ())
