"""
TestQStackedBarSeries asks each function of QStackedBarSeries what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCharts import QAbstractSeries, QStackedBarSeries
from cutienator.QtCore import QObject
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQStackedBarSeries(CharonTest):
  """The functions of QStackedBarSeries."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QStackedBarSeries()
    self.other = QStackedBarSeries()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QStackedBarSeries::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QStackedBarSeries.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QStackedBarSeries.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QStackedBarSeries.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QStackedBarSeries.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QStackedBarSeries::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  QAbstractSeries::SeriesType QStackedBarSeries::type() const
    self.assertAnswer(
        one.type(), QAbstractSeries.SeriesType.SeriesTypeStackedBar)
    self.assertAnswer(
        other.type(), QAbstractSeries.SeriesType.SeriesTypeStackedBar)

  def test_made(self) -> None:
    """What a new QStackedBarSeries answers."""
    #  QStackedBarSeries::QStackedBarSeries(QObject *parent)
    parent = QObject()
    made = QStackedBarSeries(parent)
    parent2 = QObject()
    made = QStackedBarSeries(parent2)
    made = QStackedBarSeries()

class TestQStackedBarSeriesOfQt(TestQStackedBarSeries):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
