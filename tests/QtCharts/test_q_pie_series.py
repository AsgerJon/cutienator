"""
TestQPieSeries asks each function of QPieSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QPieSeries, QPieSlice
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQPieSeries(CharonTest):
  """The functions of QPieSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPieSeries()
    self.other = QPieSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QPieSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QPieSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QPieSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QPieSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QPieSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QPieSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QPieSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.SeriesTypePie)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.SeriesTypePie)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QPieSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_is_empty(self) -> None:
    """What 'isEmpty' answers."""
    one, other = self.one, self.other
    #  bool QPieSeries::isEmpty() const
    self.assertAnswer(one.isEmpty(), True)
    self.assertAnswer(other.isEmpty(), True)

  def test_sum(self) -> None:
    """What 'sum' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::sum() const
    self.assertAnswer(one.sum(), 0.0)
    self.assertAnswer(other.sum(), 0.0)

  def test_hole_size(self) -> None:
    """What 'holeSize' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::holeSize() const
    self.assertAnswer(one.holeSize(), 0.0)
    self.assertAnswer(other.holeSize(), 0.0)

  def test_horizontal_position(self) -> None:
    """What 'horizontalPosition' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::horizontalPosition() const
    self.assertAnswer(one.horizontalPosition(), 0.5)
    self.assertAnswer(other.horizontalPosition(), 0.5)

  def test_vertical_position(self) -> None:
    """What 'verticalPosition' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::verticalPosition() const
    self.assertAnswer(one.verticalPosition(), 0.5)
    self.assertAnswer(other.verticalPosition(), 0.5)

  def test_pie_size(self) -> None:
    """What 'pieSize' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::pieSize() const
    self.assertAnswer(one.pieSize(), 0.7)
    self.assertAnswer(other.pieSize(), 0.7)

  def test_pie_start_angle(self) -> None:
    """What 'pieStartAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::pieStartAngle() const
    self.assertAnswer(one.pieStartAngle(), 0.0)
    self.assertAnswer(other.pieStartAngle(), 0.0)

  def test_pie_end_angle(self) -> None:
    """What 'pieEndAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::pieEndAngle() const
    self.assertAnswer(one.pieEndAngle(), 360.0)
    self.assertAnswer(other.pieEndAngle(), 360.0)

  def test_set_hole_size(self) -> None:
    """What 'setHoleSize' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setHoleSize(qreal holeSize)
    one.setHoleSize(1.5)
    self.assertAnswer(one.holeSize(), 1.0)
    self.assertAnswer(one.pieSize(), 1.0)
    other.setHoleSize(0.25)
    self.assertAnswer(other.holeSize(), 0.25)

  def test_set_horizontal_position(self) -> None:
    """What 'setHorizontalPosition' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setHorizontalPosition(qreal relativePosition)
    one.setHorizontalPosition(1.5)
    self.assertAnswer(one.horizontalPosition(), 1.0)
    other.setHorizontalPosition(0.25)
    self.assertAnswer(other.horizontalPosition(), 0.25)

  def test_set_vertical_position(self) -> None:
    """What 'setVerticalPosition' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setVerticalPosition(qreal relativePosition)
    one.setVerticalPosition(1.5)
    self.assertAnswer(one.verticalPosition(), 1.0)
    other.setVerticalPosition(0.25)
    self.assertAnswer(other.verticalPosition(), 0.25)

  def test_set_pie_size(self) -> None:
    """What 'setPieSize' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setPieSize(qreal relativeSize)
    one.setPieSize(1.5)
    self.assertAnswer(one.pieSize(), 1.0)
    other.setPieSize(0.25)
    self.assertAnswer(other.pieSize(), 0.25)

  def test_set_pie_start_angle(self) -> None:
    """What 'setPieStartAngle' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setPieStartAngle(qreal startAngle)
    one.setPieStartAngle(1.5)
    self.assertAnswer(one.pieStartAngle(), 1.5)
    other.setPieStartAngle(0.25)
    self.assertAnswer(other.pieStartAngle(), 0.25)

  def test_set_pie_end_angle(self) -> None:
    """What 'setPieEndAngle' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setPieEndAngle(qreal endAngle)
    one.setPieEndAngle(1.5)
    self.assertAnswer(one.pieEndAngle(), 1.5)
    other.setPieEndAngle(0.25)
    self.assertAnswer(other.pieEndAngle(), 0.25)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)
    one.setLabelsVisible()

  def test_set_labels_position(self) -> None:
    """What 'setLabelsPosition' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setLabelsPosition(QPieSlice::LabelPosition position)
    one.setLabelsPosition(QPieSlice.LabelPosition.LabelInsideHorizontal)
    other.setLabelsPosition(QPieSlice.LabelPosition.LabelInsideNormal)

  def test_made(self) -> None:
    """What a new QPieSeries answers."""
    #  QPieSeries::QPieSeries(QObject *parent)
    parent = QObject()
    made = QPieSeries(parent)
    parent2 = QObject()
    made = QPieSeries(parent2)
    made = QPieSeries()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  QPieSlice *QPieSeries::append(const QString &label, qreal value)
    self.assertIs(type(one.append('Hello World', 1.5)), QPieSlice)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertAnswer(one.sum(), 1.5)
    self.assertIs(type(other.append('abcdefgh', 0.25)), QPieSlice)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertAnswer(other.sum(), 0.25)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::clear()
    one.clear()
    other.clear()

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_sum_changed(self) -> None:
    """What 'sumChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::sumChanged()
    self.assertEmits(one.sumChanged, (), ())
    self.assertEmits(other.sumChanged, (), ())
