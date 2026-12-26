"""
TestQBarSeries asks each function of QBarSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList, QObject
from cutienator.QtGraphs import QAbstractSeries, QBarSeries, QBarSet
from cutienator.QtGui import QColor, QGuiApplication

from tests.charon_test import CharonTest


class TestQBarSeries(CharonTest):
  """The functions of QBarSeries."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarSeries()
    self.other = QBarSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QBarSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QBarSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QBarSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBarSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBarSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QBarSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QBarSeries::type() const
    self.assertAnswer(one.type(), QAbstractSeries.SeriesType.Bar)
    self.assertAnswer(other.type(), QAbstractSeries.SeriesType.Bar)

  def test_series_colors(self) -> None:
    """What 'seriesColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> QBarSeries::seriesColors() const
    self.assertAnswer(one.seriesColors(), QList[QColor]([]))
    self.assertAnswer(other.seriesColors(), QList[QColor]([]))

  def test_border_colors(self) -> None:
    """What 'borderColors' answers."""
    one, other = self.one, self.other
    #  QList<QColor> QBarSeries::borderColors() const
    self.assertAnswer(one.borderColors(), QList[QColor]([]))
    self.assertAnswer(other.borderColors(), QList[QColor]([]))

  def test_bars_type(self) -> None:
    """What 'barsType' answers."""
    one, other = self.one, self.other
    #  QBarSeries::BarsType QBarSeries::barsType() const
    self.assertAnswer(one.barsType(), QBarSeries.BarsType.Groups)
    self.assertAnswer(other.barsType(), QBarSeries.BarsType.Groups)

  def test_bar_width(self) -> None:
    """What 'barWidth' answers."""
    one, other = self.one, self.other
    #  qreal QBarSeries::barWidth() const
    self.assertAnswer(one.barWidth(), 0.5)
    self.assertAnswer(other.barWidth(), 0.5)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_find(self) -> None:
    """What 'find' answers."""
    one, other = self.one, self.other
    #  qsizetype QBarSeries::find(QBarSet *set) const
    set = QBarSet()
    self.assertAnswer(one.find(set), -1)
    set2 = QBarSet()
    self.assertAnswer(other.find(set2), -1)

  def test_bar_sets(self) -> None:
    """What 'barSets' answers."""
    one, other = self.one, self.other
    #  QList<QBarSet *> QBarSeries::barSets() const
    self.assertEqual(len(one.barSets()), 0)
    self.assertEqual(len(other.barSets()), 0)

  def test_labels_visible(self) -> None:
    """What 'labelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QBarSeries::labelsVisible() const
    self.assertAnswer(one.labelsVisible(), False)
    self.assertAnswer(other.labelsVisible(), False)

  def test_labels_format(self) -> None:
    """What 'labelsFormat' answers."""
    one, other = self.one, self.other
    #  QString QBarSeries::labelsFormat() const
    self.assertAnswer(one.labelsFormat(), '')
    self.assertAnswer(other.labelsFormat(), '')

  def test_labels_margin(self) -> None:
    """What 'labelsMargin' answers."""
    one, other = self.one, self.other
    #  qreal QBarSeries::labelsMargin() const
    self.assertAnswer(one.labelsMargin(), 0.0)
    self.assertAnswer(other.labelsMargin(), 0.0)

  def test_labels_angle(self) -> None:
    """What 'labelsAngle' answers."""
    one, other = self.one, self.other
    #  qreal QBarSeries::labelsAngle() const
    self.assertAnswer(one.labelsAngle(), 0.0)
    self.assertAnswer(other.labelsAngle(), 0.0)

  def test_labels_position(self) -> None:
    """What 'labelsPosition' answers."""
    one, other = self.one, self.other
    #  QBarSeries::LabelsPosition QBarSeries::labelsPosition() const
    self.assertAnswer(one.labelsPosition(), QBarSeries.LabelsPosition.Center)
    self.assertAnswer(
        other.labelsPosition(), QBarSeries.LabelsPosition.Center)

  def test_labels_precision(self) -> None:
    """What 'labelsPrecision' answers."""
    one, other = self.one, self.other
    #  int QBarSeries::labelsPrecision() const
    self.assertAnswer(one.labelsPrecision(), 6)
    self.assertAnswer(other.labelsPrecision(), 6)

  def test_bar_delegate(self) -> None:
    """What 'barDelegate' answers."""
    one, other = self.one, self.other
    #  QQmlComponent *QBarSeries::barDelegate() const
    self.assertIsNone(one.barDelegate())
    self.assertIsNone(other.barDelegate())

  def test_set_series_colors(self) -> None:
    """What 'setSeriesColors' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setSeriesColors(const QList<QColor> &newSeriesColors)
    one.setSeriesColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.seriesColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setSeriesColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.seriesColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_border_colors(self) -> None:
    """What 'setBorderColors' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setBorderColors(const QList<QColor> &newBorderColors)
    one.setBorderColors(
        QList[QColor](
            [
                QColor(12, 34, 56),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127)]))
    self.assertAnswer(
        one.borderColors(),
        QList[QColor](
            [
                QColor(12, 34, 56, 255),
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255)]))
    other.setBorderColors(
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127),
                QColor(12, 34, 56)]))
    self.assertAnswer(
        other.borderColors(),
        QList[QColor](
            [
                QColor(200, 100, 50, 128),
                QColor(0, 255, 127, 255),
                QColor(12, 34, 56, 255)]))

  def test_set_bars_type(self) -> None:
    """What 'setBarsType' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setBarsType(QBarSeries::BarsType type)
    one.setBarsType(QBarSeries.BarsType.Stacked)
    self.assertAnswer(one.barsType(), QBarSeries.BarsType.Stacked)
    other.setBarsType(QBarSeries.BarsType.StackedPercent)
    self.assertAnswer(other.barsType(), QBarSeries.BarsType.StackedPercent)

  def test_set_bar_width(self) -> None:
    """What 'setBarWidth' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setBarWidth(qreal width)
    one.setBarWidth(1.5)
    self.assertAnswer(one.barWidth(), 1.0)
    other.setBarWidth(0.25)
    self.assertAnswer(other.barWidth(), 0.25)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    self.assertAnswer(one.labelsVisible(), True)
    other.setLabelsVisible(False)
    one.setLabelsVisible()

  def test_set_labels_format(self) -> None:
    """What 'setLabelsFormat' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsFormat(const QString &format)
    one.setLabelsFormat('Hello World')
    self.assertAnswer(one.labelsFormat(), 'Hello World')
    other.setLabelsFormat('abcdefgh')
    self.assertAnswer(other.labelsFormat(), 'abcdefgh')

  def test_set_labels_margin(self) -> None:
    """What 'setLabelsMargin' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsMargin(qreal margin)
    one.setLabelsMargin(1.5)
    self.assertAnswer(one.labelsMargin(), 1.5)
    other.setLabelsMargin(0.25)
    self.assertAnswer(other.labelsMargin(), 0.25)

  def test_set_labels_angle(self) -> None:
    """What 'setLabelsAngle' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsAngle(qreal angle)
    one.setLabelsAngle(1.5)
    self.assertAnswer(one.labelsAngle(), 1.5)
    other.setLabelsAngle(0.25)
    self.assertAnswer(other.labelsAngle(), 0.25)

  def test_set_labels_position(self) -> None:
    """What 'setLabelsPosition' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsPosition(QBarSeries::LabelsPosition
    #      position)
    one.setLabelsPosition(QBarSeries.LabelsPosition.InsideEnd)
    self.assertAnswer(
        one.labelsPosition(), QBarSeries.LabelsPosition.InsideEnd)
    other.setLabelsPosition(QBarSeries.LabelsPosition.OutsideEnd)
    self.assertAnswer(
        other.labelsPosition(), QBarSeries.LabelsPosition.OutsideEnd)

  def test_set_labels_precision(self) -> None:
    """What 'setLabelsPrecision' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setLabelsPrecision(int precision)
    one.setLabelsPrecision(2)
    self.assertAnswer(one.labelsPrecision(), 2)
    other.setLabelsPrecision(3)
    self.assertAnswer(other.labelsPrecision(), 3)

  def test_set_value_changed(self) -> None:
    """What 'setValueChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setValueChanged(qsizetype index, QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.setValueChanged, (2, barset), (2, barset))
    barset2 = QBarSet()
    self.assertEmits(other.setValueChanged, (3, barset2), (3, barset2))

  def test_set_value_added(self) -> None:
    """What 'setValueAdded' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setValueAdded(qsizetype index, qsizetype count,
    #      QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.setValueAdded, (2, 3, barset), (2, 3, barset))
    barset2 = QBarSet()
    self.assertEmits(other.setValueAdded, (3, 5, barset2), (3, 5, barset2))

  def test_set_value_removed(self) -> None:
    """What 'setValueRemoved' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::setValueRemoved(qsizetype index, qsizetype count,
    #      QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.setValueRemoved, (2, 3, barset), (2, 3, barset))
    barset2 = QBarSet()
    self.assertEmits(other.setValueRemoved, (3, 5, barset2), (3, 5, barset2))

  def test_made(self) -> None:
    """What a new QBarSeries answers."""
    #  QBarSeries::QBarSeries(QObject *parent)
    parent = QObject()
    made = QBarSeries(parent)
    parent2 = QObject()
    made = QBarSeries(parent2)
    made = QBarSeries()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QBarSeries::append(QBarSet *set)
    set = QBarSet()
    self.assertAnswer(one.append(set), True)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.barSets()), 1)
    self.assertEqual(len(one.children()), 1)
    set2 = QBarSet()
    self.assertAnswer(other.append(set2), True)
    self.assertAnswer(other.count(), 1)
    self.assertEqual(len(other.barSets()), 1)
    self.assertEqual(len(other.children()), 1)
    set3 = QBarSet()
    self.assertAnswer(one.append(set3), True)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.barSets()), 2)
    self.assertEqual(len(one.children()), 2)
    set4 = QBarSet()
    self.assertAnswer(other.append(set4), True)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.barSets()), 2)
    self.assertEqual(len(other.children()), 2)
    #  bool QBarSeries::append(const QList<QBarSet *> &sets)
    self.assertAnswer(
        one.append(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.barSets()), 4)
    self.assertEqual(len(one.children()), 4)
    self.assertAnswer(
        other.append(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(other.count(), 4)
    self.assertEqual(len(other.barSets()), 4)
    self.assertEqual(len(other.children()), 4)
    self.assertAnswer(
        one.append(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(one.count(), 6)
    self.assertEqual(len(one.barSets()), 6)
    self.assertEqual(len(one.children()), 6)
    self.assertAnswer(
        other.append(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(other.count(), 6)
    self.assertEqual(len(other.barSets()), 6)
    self.assertEqual(len(other.children()), 6)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QBarSeries::take(QBarSet *set)
    set = QBarSet()
    self.assertAnswer(one.take(set), False)
    set2 = QBarSet()
    self.assertAnswer(other.take(set2), False)
    set3 = QBarSet()
    self.assertAnswer(one.take(set3), False)
    set4 = QBarSet()
    self.assertAnswer(other.take(set4), False)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QBarSeries::remove(QBarSet *set)
    set = QBarSet()
    self.assertAnswer(one.remove(set), False)
    set2 = QBarSet()
    self.assertAnswer(other.remove(set2), False)
    set3 = QBarSet()
    self.assertAnswer(one.remove(set3), False)
    set4 = QBarSet()
    self.assertAnswer(other.remove(set4), False)
    #  bool QBarSeries::remove(qsizetype index)
    self.assertAnswer(one.remove(2), False)
    self.assertAnswer(other.remove(3), False)
    self.assertAnswer(one.remove(5), False)
    self.assertAnswer(other.remove(7), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::clear()
    one.clear()
    other.clear()

  def test_replace(self) -> None:
    """What 'replace' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::replace(qsizetype index, QBarSet *set)
    set = QBarSet()
    one.replace(2, set)
    set2 = QBarSet()
    other.replace(3, set2)
    #  bool QBarSeries::replace(QBarSet *oldValue, QBarSet *newValue)
    oldValue = QBarSet()
    newValue = QBarSet()
    self.assertAnswer(one.replace(oldValue, newValue), False)
    oldValue2 = QBarSet()
    newValue2 = QBarSet()
    self.assertAnswer(other.replace(oldValue2, newValue2), False)
    oldValue3 = QBarSet()
    newValue3 = QBarSet()
    self.assertAnswer(one.replace(oldValue3, newValue3), False)
    oldValue4 = QBarSet()
    newValue4 = QBarSet()
    self.assertAnswer(other.replace(oldValue4, newValue4), False)
    #  bool QBarSeries::replace(const QList<QBarSet *> &sets)
    self.assertAnswer(
        one.replace(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.barSets()), 2)
    self.assertAnswer(
        other.replace(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.barSets()), 2)
    self.assertAnswer(
        one.replace(QList[QBarSet]([QBarSet(), QBarSet()])), True)
    self.assertAnswer(
        other.replace(QList[QBarSet]([QBarSet(), QBarSet()])), True)

  def test_at(self) -> None:
    """What 'at' answers."""
    one, other = self.one, self.other
    #  QBarSet *QBarSeries::at(qsizetype index)
    self.assertIsNone(one.at(2))
    self.assertIsNone(other.at(3))

  def test_remove_multiple(self) -> None:
    """What 'removeMultiple' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::removeMultiple(qsizetype index, qsizetype count)
    one.removeMultiple(2, 3)
    other.removeMultiple(3, 5)

  def test_select_all(self) -> None:
    """What 'selectAll' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::selectAll()
    one.selectAll()
    other.selectAll()

  def test_deselect_all(self) -> None:
    """What 'deselectAll' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::deselectAll()
    one.deselectAll()
    other.deselectAll()

  def test_component_complete(self) -> None:
    """What 'componentComplete' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::componentComplete()
    one.componentComplete()
    self.assertAnswer(one.hasLoaded(), True)
    other.componentComplete()
    self.assertAnswer(other.hasLoaded(), True)

  def test_updated_bars(self) -> None:
    """What 'updatedBars' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::updatedBars()
    self.assertEmits(one.updatedBars, (), ())
    self.assertEmits(other.updatedBars, (), ())

  def test_series_colors_changed(self) -> None:
    """What 'seriesColorsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::seriesColorsChanged()
    self.assertEmits(one.seriesColorsChanged, (), ())
    self.assertEmits(other.seriesColorsChanged, (), ())

  def test_border_colors_changed(self) -> None:
    """What 'borderColorsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::borderColorsChanged()
    self.assertEmits(one.borderColorsChanged, (), ())
    self.assertEmits(other.borderColorsChanged, (), ())

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_bar_width_changed(self) -> None:
    """What 'barWidthChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::barWidthChanged()
    self.assertEmits(one.barWidthChanged, (), ())
    self.assertEmits(other.barWidthChanged, (), ())

  def test_labels_visible_changed(self) -> None:
    """What 'labelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsVisibleChanged(bool visible)
    self.assertEmits(one.labelsVisibleChanged, (True,), (True,))
    self.assertEmits(other.labelsVisibleChanged, (False,), (False,))

  def test_labels_format_changed(self) -> None:
    """What 'labelsFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsFormatChanged(const QString &format)
    self.assertEmits(
        one.labelsFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelsFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_labels_position_changed(self) -> None:
    """What 'labelsPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsPositionChanged(QBarSeries::LabelsPosition
    #      position)
    self.assertEmits(
        one.labelsPositionChanged,
        (QBarSeries.LabelsPosition.InsideEnd,),
        (QBarSeries.LabelsPosition.InsideEnd,))
    self.assertEmits(
        other.labelsPositionChanged,
        (QBarSeries.LabelsPosition.OutsideEnd,),
        (QBarSeries.LabelsPosition.OutsideEnd,))

  def test_bars_type_changed(self) -> None:
    """What 'barsTypeChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::barsTypeChanged(QBarSeries::BarsType type)
    self.assertEmits(
        one.barsTypeChanged,
        (QBarSeries.BarsType.Stacked,),
        (QBarSeries.BarsType.Stacked,))
    self.assertEmits(
        other.barsTypeChanged,
        (QBarSeries.BarsType.StackedPercent,),
        (QBarSeries.BarsType.StackedPercent,))

  def test_labels_margin_changed(self) -> None:
    """What 'labelsMarginChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsMarginChanged(qreal margin)
    self.assertEmits(one.labelsMarginChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelsMarginChanged, (0.25,), (0.25,))

  def test_labels_angle_changed(self) -> None:
    """What 'labelsAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsAngleChanged(qreal angle)
    self.assertEmits(one.labelsAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelsAngleChanged, (0.25,), (0.25,))

  def test_labels_precision_changed(self) -> None:
    """What 'labelsPrecisionChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::labelsPrecisionChanged(int precision)
    self.assertEmits(one.labelsPrecisionChanged, (2,), (2,))
    self.assertEmits(other.labelsPrecisionChanged, (3,), (3,))

  def test_bar_delegate_changed(self) -> None:
    """What 'barDelegateChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::barDelegateChanged()
    self.assertEmits(one.barDelegateChanged, (), ())
    self.assertEmits(other.barDelegateChanged, (), ())

  def test_bar_sets_changed(self) -> None:
    """What 'barSetsChanged' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::barSetsChanged()
    self.assertEmits(one.barSetsChanged, (), ())
    self.assertEmits(other.barSetsChanged, (), ())

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::clicked(qsizetype index, QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.clicked, (2, barset), (2, barset))
    barset2 = QBarSet()
    self.assertEmits(other.clicked, (3, barset2), (3, barset2))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::doubleClicked(qsizetype index, QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.doubleClicked, (2, barset), (2, barset))
    barset2 = QBarSet()
    self.assertEmits(other.doubleClicked, (3, barset2), (3, barset2))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::pressed(qsizetype index, QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.pressed, (2, barset), (2, barset))
    barset2 = QBarSet()
    self.assertEmits(other.pressed, (3, barset2), (3, barset2))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QBarSeries::released(qsizetype index, QBarSet *barset)
    barset = QBarSet()
    self.assertEmits(one.released, (2, barset), (2, barset))
    barset2 = QBarSet()
    self.assertEmits(other.released, (3, barset2), (3, barset2))

class TestQBarSeriesOfQt(TestQBarSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
