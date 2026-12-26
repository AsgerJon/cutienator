"""
TestQPieSeries asks each function of QPieSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QPieSeries, QPieSlice
from cutienator.QtCore import QList, QObject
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

  def test_slices(self) -> None:
    """What 'slices' answers."""
    one, other = self.one, self.other
    #  QList<QPieSlice *> QPieSeries::slices() const
    self.assertEqual(len(one.slices()), 0)
    self.assertEqual(len(other.slices()), 0)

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

  def test_lshift(self) -> None:
    """What 'operator<<' answers."""
    one, other = self.one, self.other
    #  QPieSeries &QPieSeries::operator<<(QPieSlice *slice)
    slice = QPieSlice()
    one << slice
    self.assertEqual(len(one.slices()), 1)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.children()), 1)
    slice2 = QPieSlice()
    other << slice2
    self.assertEqual(len(other.slices()), 1)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.children()), 1)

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
    #  bool QPieSeries::append(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.append(slice), True)
    self.assertEqual(len(one.slices()), 1)
    self.assertAnswer(one.count(), 1)
    self.assertAnswer(one.isEmpty(), False)
    self.assertEqual(len(one.children()), 1)
    slice2 = QPieSlice()
    self.assertAnswer(other.append(slice2), True)
    self.assertEqual(len(other.slices()), 1)
    self.assertAnswer(other.count(), 1)
    self.assertAnswer(other.isEmpty(), False)
    self.assertEqual(len(other.children()), 1)
    slice3 = QPieSlice()
    self.assertAnswer(one.append(slice3), True)
    self.assertEqual(len(one.slices()), 2)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.children()), 2)
    slice4 = QPieSlice()
    self.assertAnswer(other.append(slice4), True)
    self.assertEqual(len(other.slices()), 2)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.children()), 2)
    #  bool QPieSeries::append(const QList<QPieSlice *> &slices)
    self.assertAnswer(
        one.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(one.slices()), 4)
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.children()), 4)
    self.assertAnswer(
        other.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(other.slices()), 4)
    self.assertAnswer(other.count(), 4)
    self.assertEqual(len(other.children()), 4)
    self.assertAnswer(
        one.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(one.slices()), 6)
    self.assertAnswer(one.count(), 6)
    self.assertEqual(len(one.children()), 6)
    self.assertAnswer(
        other.append(QList[QPieSlice]([QPieSlice(), QPieSlice()])), True)
    self.assertEqual(len(other.slices()), 6)
    self.assertAnswer(other.count(), 6)
    self.assertEqual(len(other.children()), 6)
    #  QPieSlice *QPieSeries::append(const QString &label, qreal value)
    self.assertIs(type(one.append('Hello World', 1.5)), QPieSlice)
    self.assertEqual(len(one.slices()), 7)
    self.assertAnswer(one.count(), 7)
    self.assertAnswer(one.sum(), 1.5)
    self.assertEqual(len(one.children()), 7)
    self.assertIs(type(other.append('abcdefgh', 0.25)), QPieSlice)
    self.assertEqual(len(other.slices()), 7)
    self.assertAnswer(other.count(), 7)
    self.assertAnswer(other.sum(), 0.25)
    self.assertEqual(len(other.children()), 7)

  def test_insert(self) -> None:
    """What 'insert' answers."""
    one, other = self.one, self.other
    #  bool QPieSeries::insert(int index, QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.insert(2, slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.insert(3, slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.insert(5, slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.insert(7, slice4), False)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QPieSeries::remove(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.remove(slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.remove(slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.remove(slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.remove(slice4), False)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QPieSeries::take(QPieSlice *slice)
    slice = QPieSlice()
    self.assertAnswer(one.take(slice), False)
    slice2 = QPieSlice()
    self.assertAnswer(other.take(slice2), False)
    slice3 = QPieSlice()
    self.assertAnswer(one.take(slice3), False)
    slice4 = QPieSlice()
    self.assertAnswer(other.take(slice4), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::clear()
    one.clear()
    other.clear()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::clicked(QPieSlice *slice)
    slice = QPieSlice()
    self.assertEmits(one.clicked, (slice,), (slice,))
    slice2 = QPieSlice()
    self.assertEmits(other.clicked, (slice2,), (slice2,))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::hovered(QPieSlice *slice, bool state)
    slice = QPieSlice()
    self.assertEmits(one.hovered, (slice, True), (slice, True))
    slice2 = QPieSlice()
    self.assertEmits(other.hovered, (slice2, False), (slice2, False))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::pressed(QPieSlice *slice)
    slice = QPieSlice()
    self.assertEmits(one.pressed, (slice,), (slice,))
    slice2 = QPieSlice()
    self.assertEmits(other.pressed, (slice2,), (slice2,))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::released(QPieSlice *slice)
    slice = QPieSlice()
    self.assertEmits(one.released, (slice,), (slice,))
    slice2 = QPieSlice()
    self.assertEmits(other.released, (slice2,), (slice2,))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::doubleClicked(QPieSlice *slice)
    slice = QPieSlice()
    self.assertEmits(one.doubleClicked, (slice,), (slice,))
    slice2 = QPieSlice()
    self.assertEmits(other.doubleClicked, (slice2,), (slice2,))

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

class TestQPieSeriesOfQt(TestQPieSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
