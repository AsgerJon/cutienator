"""
TestQCategoryAxis asks each function of QCategoryAxis what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractAxis, QCategoryAxis
from cutienator.QtCore import QObject, QStringList
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCategoryAxis(CharonTest):
  """The functions of QCategoryAxis."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCategoryAxis()
    self.other = QCategoryAxis()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QCategoryAxis::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QCategoryAxis.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QCategoryAxis.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QCategoryAxis.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QCategoryAxis.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QCategoryAxis::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  AxisType QCategoryAxis::type() const
    self.assertAnswer(one.type(), QAbstractAxis.AxisType.AxisTypeCategory)
    self.assertAnswer(other.type(), QAbstractAxis.AxisType.AxisTypeCategory)

  def test_end_value(self) -> None:
    """What 'endValue' answers."""
    one, other = self.one, self.other
    #  qreal QCategoryAxis::endValue(const QString &categoryLabel) const
    self.assertAnswer(one.endValue('Hello World'), 0.0)
    self.assertAnswer(other.endValue('abcdefgh'), 0.0)

  def test_count(self) -> None:
    """What 'count' answers."""
    one, other = self.one, self.other
    #  int QCategoryAxis::count() const
    self.assertAnswer(one.count(), 0)
    self.assertAnswer(other.count(), 0)

  def test_labels_position(self) -> None:
    """What 'labelsPosition' answers."""
    one, other = self.one, self.other
    #  QCategoryAxis::AxisLabelsPosition QCategoryAxis::labelsPosition()
    #      const
    self.assertAnswer(
        one.labelsPosition(),
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionCenter)
    self.assertAnswer(
        other.labelsPosition(),
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionCenter)

  def test_set_start_value(self) -> None:
    """What 'setStartValue' answers."""
    one, other = self.one, self.other
    #  void QCategoryAxis::setStartValue(qreal min)
    one.setStartValue(1.5)
    other.setStartValue(0.25)

  def test_set_labels_position(self) -> None:
    """What 'setLabelsPosition' answers."""
    one, other = self.one, self.other
    #  void
    #      QCategoryAxis::setLabelsPosition(QCategoryAxis::AxisLabelsPosition
    #      position)
    one.setLabelsPosition(
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue)
    self.assertAnswer(
        one.labelsPosition(),
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue)
    other.setLabelsPosition(
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue)
    self.assertAnswer(
        other.labelsPosition(),
        QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue)

  def test_made(self) -> None:
    """What a new QCategoryAxis answers."""
    #  QCategoryAxis::QCategoryAxis(QObject *parent)
    parent = QObject()
    made = QCategoryAxis(parent)
    parent2 = QObject()
    made = QCategoryAxis(parent2)
    made = QCategoryAxis()

  def test_append(self) -> None:
    """What 'append' answers."""
    one, other = self.one, self.other
    #  void QCategoryAxis::append(const QString &label, qreal
    #      categoryEndValue)
    one.append('Hello World', 1.5)
    self.assertAnswer(one.count(), 1)
    other.append('abcdefgh', 0.25)
    self.assertAnswer(other.count(), 1)

  def test_replace_label(self) -> None:
    """What 'replaceLabel' answers."""
    one, other = self.one, self.other
    #  void QCategoryAxis::replaceLabel(const QString &oldLabel, const
    #      QString &newLabel)
    one.replaceLabel('Hello World', 'abcdefgh')
    other.replaceLabel('abcdefgh', 'x=1; y=2')

  def test_categories_labels(self) -> None:
    """What 'categoriesLabels' answers."""
    one, other = self.one, self.other
    #  QStringList QCategoryAxis::categoriesLabels()
    self.assertAnswer(one.categoriesLabels(), QStringList([]))
    self.assertAnswer(other.categoriesLabels(), QStringList([]))

  def test_categories_changed(self) -> None:
    """What 'categoriesChanged' answers."""
    one, other = self.one, self.other
    #  void QCategoryAxis::categoriesChanged()
    self.assertEmits(one.categoriesChanged, (), ())
    self.assertEmits(other.categoriesChanged, (), ())

  def test_labels_position_changed(self) -> None:
    """What 'labelsPositionChanged' answers."""
    one, other = self.one, self.other
    #  void
    #      QCategoryAxis::labelsPositionChanged(QCategoryAxis::AxisLabelsPosi
    #      tion position)
    self.assertEmits(
        one.labelsPositionChanged,
        (QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue,),
        (QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue,))
    self.assertEmits(
        other.labelsPositionChanged,
        (QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue,),
        (QCategoryAxis.AxisLabelsPosition.AxisLabelsPositionOnValue,))

class TestQCategoryAxisOfQt(TestQCategoryAxis):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
