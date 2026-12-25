"""
TestQPieSeries asks each function of QPieSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject, QStringList
from cutienator.QtGraphs import QAbstractSeries, QPieSeries, QPieSlice
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQPieSeries(CharonTest):
  """The functions of QPieSeries."""

  __needed_application__ = QGuiApplication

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
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Pie)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Pie)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QPieSeries::count() const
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

  def test_start_angle(self) -> None:
    """What 'startAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::startAngle() const
    self.assertAnswer(one.startAngle(), 0.0)
    self.assertAnswer(other.startAngle(), 0.0)

  def test_end_angle(self) -> None:
    """What 'endAngle' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::endAngle() const
    self.assertAnswer(one.endAngle(), 360.0)
    self.assertAnswer(other.endAngle(), 360.0)

  def test_hole_size(self) -> None:
    """What 'holeSize' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::holeSize() const
    self.assertAnswer(one.holeSize(), 0.0)
    self.assertAnswer(other.holeSize(), 0.0)

  def test_angle_span_visible_limit(self) -> None:
    """What 'angleSpanVisibleLimit' answers."""
    one, other = self.one, self.other
    #  qreal QPieSeries::angleSpanVisibleLimit() const
    self.assertAnswer(one.angleSpanVisibleLimit(), 0.0)
    self.assertAnswer(other.angleSpanVisibleLimit(), 0.0)

  def test_angle_span_label_visibility(self) -> None:
    """What 'angleSpanLabelVisibility' answers."""
    one, other = self.one, self.other
    #  LabelVisibility QPieSeries::angleSpanLabelVisibility() const
    self.assertAnswer(
        one.angleSpanLabelVisibility(), QPieSeries.LabelVisibility.First)
    self.assertAnswer(
        other.angleSpanLabelVisibility(), QPieSeries.LabelVisibility.First)

  def test_slice_data(self) -> None:
    """What 'sliceData' answers."""
    one, other = self.one, self.other
    #  QList<qreal> QPieSeries::sliceData() const
    self.assertAnswer(one.sliceData(), QList[float]([]))
    self.assertAnswer(other.sliceData(), QList[float]([]))

  def test_slice_labels(self) -> None:
    """What 'sliceLabels' answers."""
    one, other = self.one, self.other
    #  const QStringList &QPieSeries::sliceLabels() const
    self.assertAnswer(one.sliceLabels(), QStringList([]))
    self.assertAnswer(other.sliceLabels(), QStringList([]))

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

  def test_set_start_angle(self) -> None:
    """What 'setStartAngle' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setStartAngle(qreal startAngle)
    one.setStartAngle(1.5)
    self.assertAnswer(one.startAngle(), 1.5)
    other.setStartAngle(0.25)
    self.assertAnswer(other.startAngle(), 0.25)

  def test_set_end_angle(self) -> None:
    """What 'setEndAngle' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setEndAngle(qreal endAngle)
    one.setEndAngle(1.5)
    self.assertAnswer(one.endAngle(), 1.5)
    other.setEndAngle(0.25)
    self.assertAnswer(other.endAngle(), 0.25)

  def test_set_hole_size(self) -> None:
    """What 'setHoleSize' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setHoleSize(qreal holeSize)
    one.setHoleSize(1.5)
    self.assertAnswer(one.holeSize(), 1.0)
    other.setHoleSize(0.25)
    self.assertAnswer(other.holeSize(), 0.25)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    other.setLabelsVisible(False)

  def test_set_labels_position(self) -> None:
    """What 'setLabelsPosition' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setLabelsPosition(QPieSlice::LabelPosition position)
    one.setLabelsPosition(QPieSlice.LabelPosition.InsideHorizontal)
    other.setLabelsPosition(QPieSlice.LabelPosition.InsideNormal)

  def test_set_angle_span_visible_limit(self) -> None:
    """What 'setAngleSpanVisibleLimit' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setAngleSpanVisibleLimit(qreal
    #      newAngleSpanVisibleLimit)
    one.setAngleSpanVisibleLimit(1.5)
    self.assertAnswer(one.angleSpanVisibleLimit(), 1.5)
    other.setAngleSpanVisibleLimit(0.25)
    self.assertAnswer(other.angleSpanVisibleLimit(), 0.25)

  def test_set_angle_span_label_visibility(self) -> None:
    """What 'setAngleSpanLabelVisibility' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setAngleSpanLabelVisibility(LabelVisibility
    #      newAngleSpanVisibleMode)
    one.setAngleSpanLabelVisibility(QPieSeries.LabelVisibility.First)
    other.setAngleSpanLabelVisibility(QPieSeries.LabelVisibility.Odd)
    self.assertAnswer(
        other.angleSpanLabelVisibility(), QPieSeries.LabelVisibility.Odd)

  def test_set_slice_labels(self) -> None:
    """What 'setSliceLabels' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::setSliceLabels(QStringList newLabels)
    one.setSliceLabels(
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    self.assertAnswer(
        one.sliceLabels(),
        QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']))
    other.setSliceLabels(
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))
    self.assertAnswer(
        other.sliceLabels(),
        QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']))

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

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QPieSeries::remove(qsizetype index)
    self.assertAnswer(one.remove(2), False)
    self.assertAnswer(other.remove(3), False)
    self.assertAnswer(one.remove(5), False)
    self.assertAnswer(other.remove(7), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::clear()
    one.clear()
    other.clear()

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QPieSlice *QPieSeries::at(qsizetype index)
    self.assertIsNone(one.at(2))
    self.assertIsNone(other.at(3))

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  QPieSlice *QPieSeries::find(const QString &label)
    self.assertIsNone(one.find('Hello World'))
    self.assertIsNone(other.find('abcdefgh'))

  def test_remove_multiple(self) -> None:
    """What 'removeMultiple' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::removeMultiple(qsizetype index, int count)
    one.removeMultiple(2, 2)
    other.removeMultiple(3, 3)

  def test_handle_slice_change(self) -> None:
    """What 'handleSliceChange' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::handleSliceChange()
    one.handleSliceChange()
    other.handleSliceChange()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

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

  def test_pie_size_changed(self) -> None:
    """What 'pieSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::pieSizeChanged()
    self.assertEmits(one.pieSizeChanged, (), ())
    self.assertEmits(other.pieSizeChanged, (), ())

  def test_start_angle_changed(self) -> None:
    """What 'startAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::startAngleChanged()
    self.assertEmits(one.startAngleChanged, (), ())
    self.assertEmits(other.startAngleChanged, (), ())

  def test_end_angle_changed(self) -> None:
    """What 'endAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::endAngleChanged()
    self.assertEmits(one.endAngleChanged, (), ())
    self.assertEmits(other.endAngleChanged, (), ())

  def test_horizontal_position_changed(self) -> None:
    """What 'horizontalPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::horizontalPositionChanged()
    self.assertEmits(one.horizontalPositionChanged, (), ())
    self.assertEmits(other.horizontalPositionChanged, (), ())

  def test_vertical_position_changed(self) -> None:
    """What 'verticalPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::verticalPositionChanged()
    self.assertEmits(one.verticalPositionChanged, (), ())
    self.assertEmits(other.verticalPositionChanged, (), ())

  def test_hole_size_changed(self) -> None:
    """What 'holeSizeChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::holeSizeChanged()
    self.assertEmits(one.holeSizeChanged, (), ())
    self.assertEmits(other.holeSizeChanged, (), ())

  def test_angle_span_visible_limit_changed(self) -> None:
    """What 'angleSpanVisibleLimitChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::angleSpanVisibleLimitChanged(qreal limit)
    self.assertEmits(one.angleSpanVisibleLimitChanged, (1.5,), (1.5,))
    self.assertEmits(other.angleSpanVisibleLimitChanged, (0.25,), (0.25,))

  def test_angle_span_label_visibility_changed(self) -> None:
    """What 'angleSpanLabelVisibilityChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::angleSpanLabelVisibilityChanged(LabelVisibility
    #      visibility)
    self.assertEmits(
        one.angleSpanLabelVisibilityChanged,
        (QPieSeries.LabelVisibility.First,),
        (QPieSeries.LabelVisibility.First,))
    self.assertEmits(
        other.angleSpanLabelVisibilityChanged,
        (QPieSeries.LabelVisibility.Odd,),
        (QPieSeries.LabelVisibility.Odd,))

  def test_slice_labels_changed(self) -> None:
    """What 'sliceLabelsChanged' answers."""
    one, other = self.one, self.other
    #  void QPieSeries::sliceLabelsChanged(const QStringList &sliceLabels)
    self.assertEmits(
        one.sliceLabelsChanged,
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),),
        (QStringList(['a', 'bc', 'def', 'gh', 'i', 'jk', 'lmn', 'op']),))
    self.assertEmits(
        other.sliceLabelsChanged,
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),),
        (QStringList(['x', 'gh', 'yz', 'a', 'bb', 'ccc', 'd', 'e']),))
