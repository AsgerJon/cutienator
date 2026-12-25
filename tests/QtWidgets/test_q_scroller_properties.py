"""
TestQScrollerProperties asks each function of QScrollerProperties what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QVariant
from cutienator.QtWidgets import QApplication, QScrollerProperties

from tests.charon_test import CharonTest


class TestQScrollerProperties(CharonTest):
  """The functions of QScrollerProperties."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QScrollerProperties()
    self.other = QScrollerProperties()

  def test_scroll_metric(self) -> None:
    """What 'scrollMetric' answers."""
    one, other = self.one, self.other
    #  QVariant QScrollerProperties::scrollMetric(ScrollMetric metric) const
    self.assertAnswer(
        one.scrollMetric(QScrollerProperties.ScrollMetric.DragStartDistance),
        QVariant(0.005))
    self.assertAnswer(
        other.scrollMetric(
            QScrollerProperties.ScrollMetric.ScrollMetricCount),
        QVariant())

  def test_set_scroll_metric(self) -> None:
    """What 'setScrollMetric' answers."""
    one, other = self.one, self.other
    #  void QScrollerProperties::setScrollMetric(ScrollMetric metric, const
    #      QVariant &value)
    one.setScrollMetric(
        QScrollerProperties.ScrollMetric.DragStartDistance, QVariant(5))
    other.setScrollMetric(
        QScrollerProperties.ScrollMetric.ScrollMetricCount, QVariant('12'))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QScrollerProperties::operator==(const QScrollerProperties &sp)
    #      const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QScrollerProperties(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool QScrollerProperties::operator!=(const QScrollerProperties &sp)
    #      const
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QScrollerProperties(), False)

  def test_made(self) -> None:
    """What a new QScrollerProperties answers."""
    one, other = self.one, self.other
    #  QScrollerProperties::QScrollerProperties()
    made = QScrollerProperties()
    #  QScrollerProperties::QScrollerProperties(const QScrollerProperties
    #      &sp)
    made = QScrollerProperties(other)
    made = QScrollerProperties(one)
