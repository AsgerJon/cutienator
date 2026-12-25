"""
TestQAbstractBarSeries asks each function of QAbstractBarSeries what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractBarSeries, QBarSeries, QBarSet
from cutienator.QtCore import QList
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQAbstractBarSeries(CharonTest):
  """The functions of QAbstractBarSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBarSeries()
    self.other = QBarSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAbstractBarSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAbstractBarSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAbstractBarSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAbstractBarSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractBarSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAbstractBarSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_bar_width(self) -> None:
    """What 'barWidth' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractBarSeries::barWidth() const
    self.assertAnswer(one.barWidth(), 0.5)
    self.assertAnswer(other.barWidth(), 0.5)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QAbstractBarSeries::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_bar_sets(self) -> None:
    """What 'barSets' answers."""
    one, other = self.one, self.other
    #  QList<QBarSet *> QAbstractBarSeries::barSets() const
    self.assertEqual(len(one.barSets()), 0)
    self.assertEqual(len(other.barSets()), 0)

  def test_is_labels_visible(self) -> None:
    """What 'isLabelsVisible' answers."""
    one, other = self.one, self.other
    #  bool QAbstractBarSeries::isLabelsVisible() const
    self.assertAnswer(one.isLabelsVisible(), False)
    self.assertAnswer(other.isLabelsVisible(), False)

  def test_labels_format(self) -> None:
    """What 'labelsFormat' answers."""
    one, other = self.one, self.other
    #  QString QAbstractBarSeries::labelsFormat() const
    self.assertAnswer(one.labelsFormat(), '')
    self.assertAnswer(other.labelsFormat(), '')

  def test_labels_angle(self) -> None:
    """What 'labelsAngle' answers."""
    one, other = self.one, self.other
    #  qreal QAbstractBarSeries::labelsAngle() const
    self.assertAnswer(one.labelsAngle(), 0.0)
    self.assertAnswer(other.labelsAngle(), 0.0)

  def test_labels_position(self) -> None:
    """What 'labelsPosition' answers."""
    one, other = self.one, self.other
    #  QAbstractBarSeries::LabelsPosition
    #      QAbstractBarSeries::labelsPosition() const
    self.assertAnswer(
        one.labelsPosition(), QAbstractBarSeries.LabelsPosition.LabelsCenter)
    self.assertAnswer(
        other.labelsPosition(),
        QAbstractBarSeries.LabelsPosition.LabelsCenter)

  def test_labels_precision(self) -> None:
    """What 'labelsPrecision' answers."""
    one, other = self.one, self.other
    #  int QAbstractBarSeries::labelsPrecision() const
    self.assertAnswer(one.labelsPrecision(), 6)
    self.assertAnswer(other.labelsPrecision(), 6)

  def test_set_bar_width(self) -> None:
    """What 'setBarWidth' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setBarWidth(qreal width)
    one.setBarWidth(1.5)
    self.assertAnswer(one.barWidth(), 1.5)
    other.setBarWidth(0.25)
    self.assertAnswer(other.barWidth(), 0.25)

  def test_set_labels_visible(self) -> None:
    """What 'setLabelsVisible' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setLabelsVisible(bool visible)
    one.setLabelsVisible(True)
    self.assertAnswer(one.isLabelsVisible(), True)
    other.setLabelsVisible(False)
    one.setLabelsVisible()

  def test_set_labels_format(self) -> None:
    """What 'setLabelsFormat' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setLabelsFormat(const QString &format)
    one.setLabelsFormat('Hello World')
    self.assertAnswer(one.labelsFormat(), 'Hello World')
    other.setLabelsFormat('abcdefgh')
    self.assertAnswer(other.labelsFormat(), 'abcdefgh')

  def test_set_labels_angle(self) -> None:
    """What 'setLabelsAngle' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setLabelsAngle(qreal angle)
    one.setLabelsAngle(1.5)
    self.assertAnswer(one.labelsAngle(), 1.5)
    other.setLabelsAngle(0.25)
    self.assertAnswer(other.labelsAngle(), 0.25)

  def test_set_labels_position(self) -> None:
    """What 'setLabelsPosition' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setLabelsPosition(QAbstractBarSeries::LabelsP
    #      osition position)
    one.setLabelsPosition(QAbstractBarSeries.LabelsPosition.LabelsInsideEnd)
    self.assertAnswer(
        one.labelsPosition(),
        QAbstractBarSeries.LabelsPosition.LabelsInsideEnd)
    other.setLabelsPosition(
        QAbstractBarSeries.LabelsPosition.LabelsOutsideEnd)
    self.assertAnswer(
        other.labelsPosition(),
        QAbstractBarSeries.LabelsPosition.LabelsOutsideEnd)

  def test_set_labels_precision(self) -> None:
    """What 'setLabelsPrecision' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::setLabelsPrecision(int precision)
    one.setLabelsPrecision(2)
    self.assertAnswer(one.labelsPrecision(), 2)
    other.setLabelsPrecision(3)
    self.assertAnswer(other.labelsPrecision(), 3)

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  bool QAbstractBarSeries::append(QBarSet *set)
    set = QBarSet('Hello World')
    self.assertAnswer(one.append(set), True)
    self.assertAnswer(one.count(), 1)
    self.assertEqual(len(one.barSets()), 1)
    self.assertEqual(len(one.children()), 1)
    set2 = QBarSet('abcdefgh')
    self.assertAnswer(other.append(set2), True)
    self.assertAnswer(other.count(), 1)
    self.assertEqual(len(other.barSets()), 1)
    self.assertEqual(len(other.children()), 1)
    set3 = QBarSet('Hello World')
    self.assertAnswer(one.append(set3), True)
    self.assertAnswer(one.count(), 2)
    self.assertEqual(len(one.barSets()), 2)
    self.assertEqual(len(one.children()), 2)
    set4 = QBarSet('abcdefgh')
    self.assertAnswer(other.append(set4), True)
    self.assertAnswer(other.count(), 2)
    self.assertEqual(len(other.barSets()), 2)
    self.assertEqual(len(other.children()), 2)
    #  bool QAbstractBarSeries::append(const QList<QBarSet *> &sets)
    self.assertAnswer(
        one.append(
            QList[QBarSet]([QBarSet('Hello World'), QBarSet('abcdefgh')])),
        True)
    self.assertAnswer(one.count(), 4)
    self.assertEqual(len(one.barSets()), 4)
    self.assertEqual(len(one.children()), 4)
    self.assertAnswer(
        other.append(
            QList[QBarSet]([QBarSet('abcdefgh'), QBarSet('Hello World')])),
        True)
    self.assertAnswer(other.count(), 4)
    self.assertEqual(len(other.barSets()), 4)
    self.assertEqual(len(other.children()), 4)
    self.assertAnswer(
        one.append(
            QList[QBarSet]([QBarSet('Hello World'), QBarSet('abcdefgh')])),
        True)
    self.assertAnswer(one.count(), 6)
    self.assertEqual(len(one.barSets()), 6)
    self.assertEqual(len(one.children()), 6)
    self.assertAnswer(
        other.append(
            QList[QBarSet]([QBarSet('abcdefgh'), QBarSet('Hello World')])),
        True)
    self.assertAnswer(other.count(), 6)
    self.assertEqual(len(other.barSets()), 6)
    self.assertEqual(len(other.children()), 6)

  def test_remove(self) -> None:
    """What 'remove' answers."""
    one, other = self.one, self.other
    #  bool QAbstractBarSeries::remove(QBarSet *set)
    set = QBarSet('Hello World')
    self.assertAnswer(one.remove(set), False)
    set2 = QBarSet('abcdefgh')
    self.assertAnswer(other.remove(set2), False)
    set3 = QBarSet('Hello World')
    self.assertAnswer(one.remove(set3), False)
    set4 = QBarSet('abcdefgh')
    self.assertAnswer(other.remove(set4), False)

  def test_take(self) -> None:
    """What 'take' answers."""
    one, other = self.one, self.other
    #  bool QAbstractBarSeries::take(QBarSet *set)
    set = QBarSet('Hello World')
    self.assertAnswer(one.take(set), False)
    set2 = QBarSet('abcdefgh')
    self.assertAnswer(other.take(set2), False)
    set3 = QBarSet('Hello World')
    self.assertAnswer(one.take(set3), False)
    set4 = QBarSet('abcdefgh')
    self.assertAnswer(other.take(set4), False)

  def test_clear(self) -> None:
    """What 'clear' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::clear()
    one.clear()
    other.clear()

  def test_clicked(self) -> None:
    """What 'clicked' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::clicked(int index, QBarSet *barset)
    barset = QBarSet('Hello World')
    self.assertEmits(one.clicked, (2, barset), (2, barset))
    barset2 = QBarSet('abcdefgh')
    self.assertEmits(other.clicked, (3, barset2), (3, barset2))

  def test_hovered(self) -> None:
    """What 'hovered' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::hovered(bool status, int index, QBarSet
    #      *barset)
    barset = QBarSet('Hello World')
    self.assertEmits(one.hovered, (True, 2, barset), (True, 2, barset))
    barset2 = QBarSet('abcdefgh')
    self.assertEmits(other.hovered, (False, 3, barset2), (False, 3, barset2))

  def test_pressed(self) -> None:
    """What 'pressed' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::pressed(int index, QBarSet *barset)
    barset = QBarSet('Hello World')
    self.assertEmits(one.pressed, (2, barset), (2, barset))
    barset2 = QBarSet('abcdefgh')
    self.assertEmits(other.pressed, (3, barset2), (3, barset2))

  def test_released(self) -> None:
    """What 'released' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::released(int index, QBarSet *barset)
    barset = QBarSet('Hello World')
    self.assertEmits(one.released, (2, barset), (2, barset))
    barset2 = QBarSet('abcdefgh')
    self.assertEmits(other.released, (3, barset2), (3, barset2))

  def test_double_clicked(self) -> None:
    """What 'doubleClicked' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::doubleClicked(int index, QBarSet *barset)
    barset = QBarSet('Hello World')
    self.assertEmits(one.doubleClicked, (2, barset), (2, barset))
    barset2 = QBarSet('abcdefgh')
    self.assertEmits(other.doubleClicked, (3, barset2), (3, barset2))

  def test_count_changed(self) -> None:
    """What 'countChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::countChanged()
    self.assertEmits(one.countChanged, (), ())
    self.assertEmits(other.countChanged, (), ())

  def test_labels_visible_changed(self) -> None:
    """What 'labelsVisibleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::labelsVisibleChanged()
    self.assertEmits(one.labelsVisibleChanged, (), ())
    self.assertEmits(other.labelsVisibleChanged, (), ())

  def test_labels_format_changed(self) -> None:
    """What 'labelsFormatChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::labelsFormatChanged(const QString &format)
    self.assertEmits(
        one.labelsFormatChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.labelsFormatChanged, ('abcdefgh',), ('abcdefgh',))

  def test_labels_position_changed(self) -> None:
    """What 'labelsPositionChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::labelsPositionChanged(QAbstractBarSeries::Lab
    #      elsPosition position)
    self.assertEmits(
        one.labelsPositionChanged,
        (QAbstractBarSeries.LabelsPosition.LabelsInsideEnd,),
        (QAbstractBarSeries.LabelsPosition.LabelsInsideEnd,))
    self.assertEmits(
        other.labelsPositionChanged,
        (QAbstractBarSeries.LabelsPosition.LabelsOutsideEnd,),
        (QAbstractBarSeries.LabelsPosition.LabelsOutsideEnd,))

  def test_labels_angle_changed(self) -> None:
    """What 'labelsAngleChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::labelsAngleChanged(qreal angle)
    self.assertEmits(one.labelsAngleChanged, (1.5,), (1.5,))
    self.assertEmits(other.labelsAngleChanged, (0.25,), (0.25,))

  def test_labels_precision_changed(self) -> None:
    """What 'labelsPrecisionChanged' answers."""
    one, other = self.one, self.other
    #  void QAbstractBarSeries::labelsPrecisionChanged(int precision)
    self.assertEmits(one.labelsPrecisionChanged, (2,), (2,))
    self.assertEmits(other.labelsPrecisionChanged, (3,), (3,))
