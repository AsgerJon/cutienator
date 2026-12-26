"""
TestQHorizontalStackedBarSeries asks each function of
QHorizontalStackedBarSeries what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QHorizontalStackedBarSeries
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQHorizontalStackedBarSeries(CharonTest):
  """The functions of QHorizontalStackedBarSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QHorizontalStackedBarSeries()
    self.other = QHorizontalStackedBarSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QHorizontalStackedBarSeries::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QHorizontalStackedBarSeries.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QHorizontalStackedBarSeries.tr('abcdefgh', 'x=1; y=2', 3),
        'abcdefgh')
    self.assertAnswer(
        QHorizontalStackedBarSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QHorizontalStackedBarSeries.tr('Hello World', 'abcdefgh'),
        'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QHorizontalStackedBarSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QHorizontalStackedBarSeries::type() const
    self.assertAnswer(
        one.type(),
        QAbstractSeries.SeriesType.SeriesTypeHorizontalStackedBar)
    self.assertAnswer(
        other.type(),
        QAbstractSeries.SeriesType.SeriesTypeHorizontalStackedBar)

  def test_made(self) -> None:
    """What a new QHorizontalStackedBarSeries answers."""
    #  QHorizontalStackedBarSeries::QHorizontalStackedBarSeries(QObject
    #      *parent)
    parent = QObject()
    made = QHorizontalStackedBarSeries(parent)
    parent2 = QObject()
    made = QHorizontalStackedBarSeries(parent2)
    made = QHorizontalStackedBarSeries()

class TestQHorizontalStackedBarSeriesOfQt(TestQHorizontalStackedBarSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
